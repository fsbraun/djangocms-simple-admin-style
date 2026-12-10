"""A django CMS toolbar that adds nothing but a stylesheet.

django CMS collects the ``Media`` of every registered toolbar and renders it
next to its own ``cms.base.css`` on pages that show the toolbar. That is the
one supported way to get a stylesheet onto the frontend editing interface, so
this toolbar has no items: it exists to restyle the structure board to match
the admin.

django CMS discovers this module by its name; nothing imports it when django
CMS is not installed.
"""

from cms.toolbar_base import CMSToolbar
from cms.toolbar_pool import toolbar_pool


@toolbar_pool.register
class StructureBoardStyleToolbar(CMSToolbar):
    class Media:
        css = {"all": ("djangocms_simple_admin_style/css/djangocms-simple-admin-structure.css",)}
