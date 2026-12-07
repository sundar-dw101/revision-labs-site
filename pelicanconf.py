# Pelican settings for revisionlabs3d.ca (local development).
# Production overrides live in publishconf.py.
import datetime

COPYRIGHT_YEAR = datetime.date.today().year

AUTHOR = "Revision Labs 3D"
SITENAME = "Revision Labs 3D"
SITE_TAGLINE = "Small fixes for everyday annoyances"
SITE_DESCRIPTION = (
    "Revision Labs 3D makes practical products that solve specific, "
    "everyday problems. Available on Etsy."
)
SITEURL = ""

PATH = "content"
TIMEZONE = "America/Toronto"
DEFAULT_LANG = "en"
DEFAULT_DATE_FORMAT = "%B %-d, %Y"

THEME = "theme"

# --- Links used across the site -------------------------------------------
ETSY_SHOP_URL = "https://revisionlabs3d.etsy.com"
# Fill these in when ready; the templates hide anything left as None.
CONTACT_EMAIL = None          # e.g. "hello@revisionlabs3d.ca"
INSTAGRAM_URL = "https://www.instagram.com/revisionlabs3d/"          # e.g. "https://www.instagram.com/revisionlabs3d/"
LOGO = "images/logo.png"                   # e.g. "images/logo.png" (copy it from the old repo)
DEFAULT_OG_IMAGE = None       # e.g. "images/og-default.jpg" (1200x630 works best)

MENUITEMS = (
    ("Products", "/#products"),
    ("Lab Notes", "/notes/"),
    ("About", "/about/"),
)
DISPLAY_PAGES_ON_MENU = False
DISPLAY_CATEGORIES_ON_MENU = False

# --- Content locations -----------------------------------------------------
ARTICLE_PATHS = ["notes"]
PAGE_PATHS = ["pages"]
STATIC_PATHS = ["images", "extra"]
EXTRA_PATH_METADATA = {
    "extra/_redirects": {"path": "_redirects"},
    "extra/robots.txt": {"path": "robots.txt"},
    "extra/favicon.svg": {"path": "favicon.svg"},
}

# --- URLs ------------------------------------------------------------------
# Homepage = Pelican's index template. Lab Notes list = content/pages/notes.md.
ARTICLE_URL = "notes/{slug}/"
ARTICLE_SAVE_AS = "notes/{slug}/index.html"
PAGE_URL = "{slug}/"
PAGE_SAVE_AS = "{slug}/index.html"

DIRECT_TEMPLATES = ["index"]
DEFAULT_PAGINATION = False

# Not used on this site: switch off tag/category/author/archive pages.
TAG_SAVE_AS = ""
TAGS_SAVE_AS = ""
CATEGORY_SAVE_AS = ""
CATEGORIES_SAVE_AS = ""
AUTHOR_SAVE_AS = ""
AUTHORS_SAVE_AS = ""
ARCHIVES_SAVE_AS = ""
YEAR_ARCHIVE_SAVE_AS = ""
MONTH_ARCHIVE_SAVE_AS = ""
DAY_ARCHIVE_SAVE_AS = ""

# No feeds while developing.
FEED_ALL_ATOM = None
CATEGORY_FEED_ATOM = None
TRANSLATION_FEED_ATOM = None
AUTHOR_FEED_ATOM = None
AUTHOR_FEED_RSS = None

# --- Sitemap (pelican-sitemap plugin) --------------------------------------
SITEMAP = {
    "format": "xml",
    "priorities": {"articles": 0.6, "indexes": 1.0, "pages": 0.8},
    "changefreqs": {"articles": "monthly", "indexes": "weekly", "pages": "monthly"},
    "exclude": ["^404", "^drafts/"],
}

# --- Open links to other sites in a new tab ---------------------------------
# Templates use: {{ page.content | new_tab }}. Links within revisionlabs3d.ca
# (and relative links like /about/) stay in the same tab.
import re

_EXTERNAL_LINK = re.compile(
    r'<a\s(?![^>]*\btarget=)([^>]*\bhref="https?://(?!(?:www\.)?revisionlabs3d\.ca)[^"]*"[^>]*)>'
)


def new_tab(html):
    return _EXTERNAL_LINK.sub(r'<a \1 target="_blank" rel="noopener">', html or "")


JINJA_FILTERS = {"new_tab": new_tab}

RELATIVE_URLS = True
