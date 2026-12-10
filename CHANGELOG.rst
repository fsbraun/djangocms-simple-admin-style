=========
Changelog
=========

Version 6.2.0 (unreleased)
==========================

* Lay the admin out as an application shell, after Django Unfold, in CSS
  alone. On desktop, with the navigation sidebar enabled, the sidebar runs
  the full height of the page under the site name, and the breadcrumbs and
  user tools share one top bar, which stays in view while the page scrolls. Sidebar entries are rounded items instead of
  table rows, with the "Add" link shown as an icon on hover or focus.
  Breadcrumbs use chevrons and emphasise the current page. Popups, the
  django CMS modal and sideframe, and screens below 1025px keep Django's
  layout.

* Draw the changelist search, date drill-down, results and paginator as one
  card, with the paginator staying in view at the bottom of the window. The
  actions row is hidden until a row is selected and then floats above the
  paginator. The search result count is shown as a badge.

* Open a long navigation sidebar scrolled to the current model. Browsers
  that support ``scroll-initial-target`` do this in CSS; the others use a
  small script, ``nav-sidebar.js``, loaded on pages that have the sidebar.

* Give the admin index the same shell: a new ``admin/index.html`` restores
  the navigation sidebar and a "Home" breadcrumb, which Django leaves out
  there. Apps on the index and app index are cards with a tinted heading,
  "Add" and "Change" are shown as icons, and "Recent actions" and the
  changelist filter are bordered cards. The recent-actions column no longer
  touches the edge of the window.

* Experimental: draw django CMS's page tree as a tree view, like the structure
  board: compact, unboxed rows, a chevron on pages with children, and lines
  connecting each page to its parent. The styles live in their own file,
  ``djangocms-simple-admin-pagetree.css``, which ``admin/base.html`` links on
  the page tree only.

* Show the language tabs of django-parler and of django CMS's page settings
  like the tabs of djangocms-frontend: separate pill buttons, the current
  language filled with ``--dca-secondary``. Languages without a translation
  are dimmed. In parler, the whole tab is clickable.
  Parler's changelist language column shows one badge per language, dashed for
  languages without a translation.

* Fieldset and inline headings are tinted, rounded bars instead of solid
  primary-coloured ones. A collapsible fieldset shows a chevron at the end
  of its bar in place of the browser's disclosure marker.

* Experimental: restyle django CMS's structure board to match the admin.
  A toolbar without items, ``StructureBoardStyleToolbar``, adds a separate
  stylesheet, ``djangocms-simple-admin-structure.css``, to pages that show
  the django CMS toolbar. The board is drawn as a traditional tree view:
  placeholders are root nodes, plugins with children open and close with a
  chevron, and lines connect each node to its parent. Row buttons appear on
  hover, focus or selection.

* The header is a light bar by default. It is coloured by the new
  ``--dca-header-bg`` and ``--dca-on-header`` variables; set them to
  ``var(--dca-dark)`` and ``var(--dca-on-dark)`` for the previous dark bar.

* Drop the box shadow django-filer adds around the content area of its
  directory listing.

* Keep the theme's colour palette on pages that also load django CMS's
  ``cms.admin.css`` (plugin forms with filer fields, the advanced page
  settings, some admin pages). Its palette used to win there, so the dark
  mode background was ``#2A2C2E`` on those pages and black everywhere else.
  The palette is now declared on ``:root:root:root``; project styles that
  override ``--dca-*`` variables on a plain ``:root`` need the same selector.

* Reserve room for the "+" and arrow icons of the object-tools "Add" and
  "View on site" buttons, which used to sit on top of the label. In
  right-to-left languages the icon moves to the inline end as well.

* In the django CMS 4 compatibility style, base ``--dca-secondary`` on
  ``--dca-gray-lightest`` instead of ``--dca-gray-lighter`` in dark mode. The
  changelist filter, selected rows, and button hover backgrounds were a
  conspicuously light grey there. Light mode is unchanged.

* Keep split date/time inputs side by side in CMS modal iframes below 1024px,
  wrapping as needed on small screens. Apply close-link button sizing to submit
  rows outside forms while preserving read-only and delete-confirmation styles.

* Detect legacy django CMS themes 3 and 4 from the source of ``base.html``
  without rendering frontend tags that require page or toolbar state. Ignore
  HTML and Django template comments, and restrict detection to Django template
  backends; other backends can select a theme with ``CMS_LEGACY_STYLE``.

* Develop the Django 6.2 series on ``main`` and test against Django's
  ``main`` branch. Keep only the Django 6.2 stylesheet and remove Django
  version checks.

* Require Python 3.12 or newer, as Django 6.2 does.

* Override ``admin/base.html`` instead of ``admin/base_site.html``, which is
  now free for projects to override. A project whose own ``base_site.html``
  extends ``admin/base.html`` keeps the theme.

* Load the stylesheet after Django's ``responsive.css`` (it used to load
  before), and include ``admin/inc/extrastyle.html`` after the stylesheet
  rather than before it, so project CSS no longer has to out-specify the theme.
  On tablets and phones the theme's button sizes, submit-row spacing, small
  text size, and natural-width date/time inputs now apply as on desktop;
  Django's stacked phone layouts are kept.

* Add semantic colour aliases (``--dca-bg``, ``--dca-text``, ``--dca-muted``,
  ``--dca-surface``, ``--dca-border``, ``--dca-on-primary``, ``--dca-on-dark``,
  ``--dca-on-danger``). The existing palette variables are unchanged.

* Add a keyboard focus ring (``--dca-focus-ring``) and stop removing the focus
  outline from the page form's language tabs.

* Add print styles that hide navigation, filters, and form controls.

* fix: ``filter_vertical`` selectors fill the row, so the arrows between the
  two boxes are centred under Django 6.2.

* fix: The search, view, and hide icons were black and so invisible in dark
  mode; they are now a mid grey that reads on both backgrounds.

* fix: The delete-confirmation button text was black in dark mode; it is now
  white like the other delete buttons.

* Ship the stylesheet unminified as ``djangocms-simple-admin.css`` and remove
  the minification step; ``djangocms-simple-admin.min.css`` is gone.

* Drop django CMS 3.11, 4.0, and 4.1; the series supports django CMS 5.0 and
  5.1.

* Adopt ``x.y.z`` versioning: ``x.y`` matches Django's major and minor version
  and ``z`` is this package's independent patch version, starting at ``0``.
  Maintain the Django 5.2, 6.0, and 6.1 series on ``release/5.2.x``,
  ``release/6.0.x``, and ``release/6.1.x``, respectively.

Version 2.1.1 (2026-09-01)
==========================

* fix: The admin style auto-detection rendered ``base.html`` against a synthetic
  request with the host ``testserver``, which projects reject once ``DEBUG`` is
  off. A ``base.html`` using ``request.build_absolute_uri`` (the django CMS
  frontend base templates do, for the canonical link) then raised
  ``DisallowedHost`` out of ``{% admin_theme_class %}`` and broke every admin
  page. ``{% admin_theme_class %}`` now takes the template context and detects
  against a copy of the real admin request, which carries a valid host, the
  logged-in user and the session.
* fix: ``.inline-changelink`` was missing its leading dot, so the icon
  adjustment never applied to inline change links.
* fix: Remove a stray ``print()`` that wrote the django CMS version to stdout on
  every superuser admin index page load.
* Add a test suite: template tag unit tests plus a selector coverage test that
  renders real admin pages and fails when a stylesheet rule stops matching
  anything. Runs against Django 4.2 through 6.1 and Django main in CI.
* Add stylelint and a CI check that the committed minified CSS matches
  ``private/``.

Version 2.1.0 (2026-08-30)
==========================

* feat: Add a lean stylesheet for the redesigned Django 6.1+ admin forms
  (inputs stacked beneath labels, #34643). ``base_site.html`` now selects the
  stylesheet by Django version; the previous stylesheet is kept as
  ``djangocms-simple-admin-legacy.min.css`` for Django 6.0 and earlier.
* feat: Full-width inputs and full-width labels above each field, building on
  the native Django 6.1 layout instead of overriding it.
* feat: Show the split date and time pickers side by side on wide screens and
  tint the calendar/clock icons with the CMS colour.
* feat: Render field help text below the field instead of above it.
* fix: Centre checkboxes with their labels and tint checkboxes/radios with the
  theme colour via ``accent-color``.
* fix: Consistent button spacing in the submit row and on the delete
  confirmation page.

Version 2.0.2 (2026-04-12)
==========================

* fix: Label width inconsistent for composite widgets by @fsbraun in https://github.com/fsbraun/djangocms-simple-admin-style/pull/20
* fix: Password reset button line height by @fsbraun in https://github.com/fsbraun/djangocms-simple-admin-style/pull/21

Version 2.0.1 (2026-02-11)
==========================

* Adjustments for Django 6.0

Version 2.0.0 (2025-11-14)
==========================

* More modern redesign
* Support of new django CMS design language (django CMS 5.1+)
* Configurable update notification

Version 1.1.5
=============

* fix: Color versioning menu for third party models
* fix: Related object icon size
* fix: Summary caret margin styling

Version 1.1.4
=============

* fix: Parler language tabs
* fix: Page content language tabs

Version 1.1.3
=============

* fix: Multicolumn flexbox issues
* feat: Show h1 headings, hide h2
* feat: Consistently position object tools

Version 1.1.2
=============

* fix: No border on fieldset titles
* fix: Action buttons, site title size#
* fix: Object tools
* fix: Checkbox label alignment
* fix: Show title in delete confirmations in the sidebar

Version 1.1.0
=============

* Add support for Django 5.1 fieldsets
* Update on admin header styling


Version 1.0.5
=============

* Fix multicolumn flexbox issues
* Fix responsive bug for changelists with filters
* Better font sizes for filters

Version 1.0.2
=============

* Better contrast in dark mode in alignment with django CMS 4

Version 1.0.0
=============
* Refactor CSS using nesting
* Optimize text and icon sizes
* Improve compatibility for with Django 5 admin
* Fix select2 styling for 4 admin action buttons

Version 0.4.9
=============

* Improve styling of non-submit admin buttons
* Improve styling of form errors


Version 0.4.8
=============

Bugfix:

* More complete adaptation to Django dark mode
* Allow for admin pages with object tools in modal


Version 0.4.6
=============

Feature

* Start of the changelog

Bugfix:

* Fix color issue on admin start page

Version 0.4.4
=============

Bugfix:

* Remove responsive artefacts

Version 0.4.3
=============

Bugfixes:

* Leave space in sidebar object tools for sidebar navigation buttons
* Hide title in plugin change form in modal view

Version 0.4.1
=============

Bugfixes:

* Second cancel link removed on delete confirmation
* Better width of select boxes
