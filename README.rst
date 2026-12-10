=============================
Django CMS Simple Admin Style
=============================

|PyPiVersion| |DjVersion| |CmsVersion| |Tests|

A lightweight theme that makes Django's admin feel at home in django CMS.
It aligns colours, spacing, forms, buttons, and icons with the django CMS
interface while deliberately preserving Django's familiar admin structure and
behaviour.

``djangocms-simple-admin-style`` is included by the `official django CMS
project template <https://docs.django-cms.org/en/latest/tutorials/00-installing-django-cms.html>`_.

See the difference
==================

The comparisons below show the same django CMS admin dashboard with Django's
native styling and with Django CMS Simple Admin Style.

Light mode
----------

.. list-table::
   :widths: 50 50
   :header-rows: 1

   * - Django admin
     - Django CMS Simple Admin Style
   * - |DjangoLight|
     - |StyleLight|

Dark mode
---------

.. list-table::
   :widths: 50 50
   :header-rows: 1

   * - Django admin
     - Django CMS Simple Admin Style
   * - |DjangoDark|
     - |StyleDark|

Why use it?
===========

* **Consistent:** the Django admin and django CMS editing interface share one
  visual language, including light and dark colour schemes.
* **Conservative:** small, targeted overrides leave Django's admin styling and
  behaviour intact.
* **Compatible:** this release series provides a stylesheet for Django 6.2.
* **Compact:** one readable stylesheet, served as written with no build step,
  about 12 kB gzipped.
* **Accessible:** a visible keyboard focus ring on every control, and a print
  layout that leaves out navigation and form controls.
* **Tested:** CI renders real admin pages and checks that CSS rules still match
  across supported Django versions.

Alternative: Django Unfold
==========================

This package intentionally stays close to Django's native admin. Projects that
prefer the more comprehensive `Django Unfold <https://unfoldadmin.com/>`_ theme
can instead use MetaForX's `Django Unfold Extra
<https://github.com/metaforx/django-unfold-extra>`_. That unofficial extension
integrates Unfold with django CMS, including the page tree, plugin forms,
versioning, and light/dark theme synchronisation.

Installation
============

Install the package::

    python -m pip install djangocms-simple-admin-style

Then add it to ``INSTALLED_APPS`` immediately before
``django.contrib.admin``::

    INSTALLED_APPS = [
        # ...
        "djangocms_simple_admin_style",
        "django.contrib.admin",
        # ...
    ]

Projects created with the official django CMS project template already include
the package.

Versioning
==========

Package versions follow ``x.y.z``: ``x.y`` matches Django's major and minor
version, and ``z`` is this package's independent patch version. For example,
use the ``5.2.z`` series with Django 5.2 and the ``6.0.z`` series with Django
6.0. The package patch number does not need to match Django's patch number.

Each series starts at patch version ``0`` and is maintained on its
``release/x.y.x`` branch: ``release/5.2.x``, ``release/6.0.x``, and
``release/6.1.x``. The ``main`` branch develops the future ``6.2.z`` series
against Django's ``main`` branch. This policy replaces the previous ``2.x`` numbering.

Configuration
=============

Colour scheme
-------------

The theme follows django CMS' ``CMS_COLOR_SCHEME`` setting. For example::

    CMS_COLOR_SCHEME = "auto"  # "light", "dark", or "auto"

See the `django CMS colour-scheme documentation
<https://docs.django-cms.org/en/latest/explanation/colorscheme.html>`_ for
details.

Update notifications
--------------------

Superusers see a notification on the admin index when a newer applicable
django CMS release is available. The check requests current release metadata
from PyPI; it does not send project or user data.

``CMS_ENABLE_UPDATE_CHECK``
    Defaults to ``True``. Set it to ``False`` to disable the check.

``CMS_UPDATE_CHECK_TYPE``
    Defaults to ``"patch"`` and accepts ``"patch"`` or ``"minor"``.
    ``"patch"`` stays within the installed ``x.y`` series; ``"minor"`` stays
    within the installed major series.

Legacy django CMS styling
-------------------------

The package automatically uses the legacy visual language with django CMS
versions earlier than 5.1, or when the project's ``base.html`` contains
``<html data-cms-theme="3">`` or ``<html data-cms-theme="4">``.

Detection inspects the template source without rendering frontend tags. Only
literal markers in ``base.html`` are detected; inherited or dynamically generated
markers require ``CMS_LEGACY_STYLE``. HTML comments and Django template comments
(``{# ... #}`` and ``{% comment %}...{% endcomment %}``) are ignored. Markers inside
conditional template branches (``{% if %}``) are detected whether or not the branch
renders, so set ``CMS_LEGACY_STYLE`` explicitly if ``base.html`` switches themes
conditionally.

Auto-detection searches only Django template backends, in their configured order;
other backends such as Jinja2 require ``CMS_LEGACY_STYLE``. The template must
compile successfully, but is never rendered. Missing templates
select the current style quietly; inspection errors are logged once and use the
current style. Detection results, including failures, are cached per process.

Set ``CMS_LEGACY_STYLE`` to override detection:

* ``True`` forces the legacy django CMS 4 style.
* ``False`` forces the current style and skips auto-detection.
* If unset, the style is detected automatically.

Custom styling
--------------

The package overrides ``admin/base.html`` and leaves ``admin/base_site.html``
alone, so you can override ``base_site.html`` in your project to brand the
admin as Django documents.

To add project-specific CSS, create ``templates/admin/inc/extrastyle.html`` in
your project and put ``<link>`` or ``<style>`` elements in it. It is included
directly after this package's stylesheet, so your rules win at equal
specificity. A project that has its own ``admin/base.html`` can fill the
``admin_style_extra`` block instead.

The colour palette (the ``--dca-*`` variables) is declared on
``:root:root:root``, so that django CMS's own ``cms.admin.css`` cannot replace
it on the pages that load it. Use the same selector to change the palette::

    <style>
      :root:root:root {
        --dca-dark: #5b2a86;
      }
    </style>

Colours are CSS custom properties. Override the palette (``--dca-primary``,
``--dca-secondary``, ``--dca-dark``, ``--dca-light``, ...) to recolour the
theme, and use the semantic aliases in your own rules: ``--dca-bg``,
``--dca-text``, ``--dca-muted``, ``--dca-surface``, ``--dca-border``,
``--dca-on-primary``, ``--dca-on-dark``, and ``--dca-on-danger``. The keyboard
focus ring uses ``--dca-focus-ring``.

The header is a light bar. ``--dca-header-bg`` and ``--dca-on-header`` colour
it; this restores a dark one::

    <style>
      :root, body {
        --dca-header-bg: var(--dca-dark);
        --dca-on-header: var(--dca-on-dark);
      }
    </style>

Contributing
============

Bug reports and pull requests are welcome. See the `contribution guide
<https://github.com/fsbraun/djangocms-simple-admin-style/blob/main/CONTRIBUTING.rst>`_
for the development setup, CSS workflow, and test-suite guide. Release details
are recorded in the `changelog
<https://github.com/fsbraun/djangocms-simple-admin-style/blob/main/CHANGELOG.rst>`_.

Licensing
=========

The package is distributed under the BSD 3-Clause License. Bundled Bootstrap
Icons are distributed under the MIT License; see the `license file
<https://github.com/fsbraun/djangocms-simple-admin-style/blob/main/LICENSE>`_
for details.


.. |PyPiVersion| image:: https://img.shields.io/pypi/v/djangocms-simple-admin-style.svg?style=flat-square
    :target: https://pypi.org/project/djangocms-simple-admin-style/
    :alt: Latest PyPI version

.. |DjVersion| image:: https://img.shields.io/pypi/frameworkversions/django/djangocms-simple-admin-style.svg?style=flat-square
    :target: https://pypi.org/project/djangocms-simple-admin-style/
    :alt: Supported Django versions

.. |CmsVersion| image:: https://img.shields.io/pypi/frameworkversions/django-cms/djangocms-simple-admin-style.svg?style=flat-square
    :target: https://pypi.org/project/djangocms-simple-admin-style/
    :alt: Supported django CMS versions

.. |Tests| image:: https://github.com/fsbraun/djangocms-simple-admin-style/actions/workflows/tests.yml/badge.svg?branch=main
    :target: https://github.com/fsbraun/djangocms-simple-admin-style/actions/workflows/tests.yml
    :alt: Test status

.. |DjangoLight| image:: https://raw.githubusercontent.com/fsbraun/djangocms-simple-admin-style/main/private/django-light.jpg
    :alt: django CMS dashboard with native Django admin styling in light mode
    :width: 100%

.. |StyleLight| image:: https://raw.githubusercontent.com/fsbraun/djangocms-simple-admin-style/main/private/style-light.jpg
    :alt: django CMS dashboard with Django CMS Simple Admin Style in light mode
    :width: 100%

.. |DjangoDark| image:: https://raw.githubusercontent.com/fsbraun/djangocms-simple-admin-style/main/private/django-dark.jpg
    :alt: django CMS dashboard with native Django admin styling in dark mode
    :width: 100%

.. |StyleDark| image:: https://raw.githubusercontent.com/fsbraun/djangocms-simple-admin-style/main/private/style-dark.jpg
    :alt: django CMS dashboard with Django CMS Simple Admin Style in dark mode
    :width: 100%
