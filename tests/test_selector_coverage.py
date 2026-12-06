"""Check that stylesheet rules match real Django main admin pages."""

from pathlib import Path

import soupsieve
from bs4 import BeautifulSoup
from django.test import TestCase

from tests.cssflat import flatten, for_matching
from tests.pages import create_fixtures, login_superuser, render_all

REPO_ROOT = Path(__file__).resolve().parent.parent
CSS_DIR = REPO_ROOT / "djangocms_simple_admin_style" / "static" / "djangocms_simple_admin_style" / "css"
ALL_STYLESHEETS = sorted(CSS_DIR.glob("*.css"))


STYLESHEET = CSS_DIR / "djangocms-simple-admin.css"

# Markup that a server-rendered, plain-Django admin can never contain: either a
# script builds it in the browser, or another package ships it. Verified against
# the rendered HTML rather than assumed -- e.g. the admin emits
# `<select class="selectfilter">` and SelectFilter2.js builds the `.selector`
# DOM around it, so no `.selector` rule can ever match here.
# A visual-regression suite driving a real browser would cover these; this test
# cannot, and says so rather than pretending.
NOT_SERVER_RENDERED = {
    # Built by the admin's own JavaScript.
    ".selector": "SelectFilter2.js builds it from <select class='selectfilter'>",
    ".main.shifted": "nav sidebar toggle state, set by JS",
    ":has(.action-select:checked)": (
        "a ticked changelist row; the admin renders every row unticked, and "
        "the matcher drops :checked, which would leave a selector meaning "
        "'a changelist with (or without) row checkboxes' instead"
    ),
    ".datetimeshortcuts": (
        "DateTimeShortcuts.js builds the today/now links and the calendar and "
        "clock icons; the admin renders only the bare date/time inputs"
    ),
    # Injected by django CMS (toolbar, sideframe, modal, page tree).
    ".cms-admin": "django CMS admin wrapper",
    ".cms-pagetree-dropdown-menu": "django CMS page tree",
    ".cms-pagetree-root": "django CMS page tree",
    ".cms-update-notification": "rendered by our own update-notification.js",
    ".cms-btn": "django CMS toolbar buttons",
    ".cms-action-btn": "django CMS toolbar buttons",
    ".cms-empty-action": "django CMS page tree",
    ".cms-4": "theme class applied for django CMS < 5.1",
    ".jstree-anchor": "django CMS page tree (jstree)",
    ".insertlinkButton": "django CMS text plugin",
    "#page_form_lang_tabs": "django CMS page form",
    ".parler-language-tabs": "django-parler",
    ".language-buttons": "django-parler's changelist language column",
    ".select2-container": "django-select2 / django-autocomplete-light",
    ".filebrowser": "body class of django-filer's directory listing",
    ".accent": "object-tools variant added by django CMS",
    # Set by a host project's <html>, or by the admin's theme toggle JS.
    "data-cms-theme": "set on <html> by the host project",
    "data-theme": "set by the admin colour theme toggle",
    # Server-rendered, but only for right-to-left languages; the sample pages
    # are rendered in English.
    '[dir="rtl"]': "set on <html> for right-to-left languages",
}

# Existing obsolete rules, kept visible until their rendering is corrected.
KNOWN_STALE = {}


def _excused(selector):
    return any(token in selector for token in NOT_SERVER_RENDERED)


class SelectorCoverageTests(TestCase):
    maxDiff = None

    @classmethod
    def setUpTestData(cls):
        cls.widget = create_fixtures()

    def setUp(self):
        user = login_superuser(self.client)
        self.pages = render_all(self.client, self.widget, user)
        self.soups = {name: BeautifulSoup(html, "html.parser") for name, html in self.pages.items()}

    def _rule_groups(self):
        groups = {}
        for rule in flatten(STYLESHEET.read_text()):
            groups.setdefault(rule.group, []).append(rule)
        return groups

    def test_stylesheet_has_no_dead_rules(self):
        dead = []
        for _, members in sorted(self._rule_groups().items()):
            selectors = ", ".join(r.selector for r in members)
            if selectors in KNOWN_STALE or any(_excused(r.selector) for r in members):
                continue
            live = False
            for rule in members:
                selector = for_matching(rule.selector)
                if not selector:
                    live = True
                    break
                if any(soupsieve.select_one(selector, soup) is not None for soup in self.soups.values()):
                    live = True
                    break
            if not live:
                dead.append(f"{STYLESHEET.name}:{members[0].line}  {selectors}")

        self.assertEqual(
            dead,
            [],
            "These rules no longer match any admin markup. Either the admin "
            "changed and the rule needs updating, or the rule is obsolete and "
            "should be deleted:\n  " + "\n  ".join(dead),
        )

    def test_known_stale_rules_still_exist(self):
        """Keeps KNOWN_STALE honest: a rule that was deleted must leave the list."""
        present = {", ".join(r.selector for r in members) for members in self._rule_groups().values()}
        self.assertEqual(
            sorted(set(KNOWN_STALE) - present),
            [],
            "These KNOWN_STALE entries no longer exist in the stylesheet; delete them.",
        )

    def test_exclusion_tokens_are_used(self):
        """Keeps NOT_SERVER_RENDERED honest: an unused token is dead weight."""
        css = "\n".join(sheet.read_text() for sheet in ALL_STYLESHEETS)
        self.assertEqual(
            sorted(token for token in NOT_SERVER_RENDERED if token not in css),
            [],
            "These NOT_SERVER_RENDERED tokens appear in no stylesheet; delete them.",
        )

    def test_sample_pages_carry_both_selector_layouts(self):
        """The selector is built in the browser, so its rules are excused above.

        What can be checked here is that the fixture still asks for it, in both
        layouts: SelectFilter2.js turns `selectfilter` into `.selector` and
        `selectfilterstacked` into `.selector.stacked`. Without the stacked one
        nothing renders the layout the `.selector.stacked` rules are for.
        """
        soup = self.soups["change"]
        self.assertIsNotNone(soup.select_one("select.selectfilter"))
        self.assertIsNotNone(soup.select_one("select.selectfilterstacked"))

    def test_sidebar_script_loads_with_the_sidebar(self):
        """nav-sidebar.js is the fallback for the CSS scroll-initial-target rule."""
        script = 'script[src$="js/nav-sidebar.js"][defer]'
        for name, soup in self.soups.items():
            if soup.select_one("#nav-sidebar") is not None:
                self.assertIsNotNone(soup.select_one(script), name)
        self.assertIsNotNone(self.soups["changelist"].select_one("#nav-sidebar"))
        # Like Django's own nav_sidebar.js, it is left out of popups. (The login
        # page loads both without a sidebar; each checks before doing anything.)
        self.assertIsNone(self.soups["popup"].select_one(script))

    def test_sample_pages_render(self):
        """Guards the fixture itself: an empty page set would make coverage vacuous."""
        self.assertGreaterEqual(len(self.pages), 17)
        for name, html in self.pages.items():
            self.assertIn("djangocms-simple-admin", html, f"{name} is missing our stylesheet")
