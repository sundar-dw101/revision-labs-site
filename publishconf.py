# Production settings. Cloudflare Pages runs: pelican content -s publishconf.py
import os
import sys

sys.path.append(os.curdir)
from pelicanconf import *  # noqa: E402,F401,F403

SITEURL = "https://revisionlabs3d.ca"

# Preview builds (any branch except master) link to their own preview URL,
# so the preview can be checked before merging.
if os.environ.get("CF_PAGES") and os.environ.get("CF_PAGES_BRANCH") != "master":
    SITEURL = os.environ.get("CF_PAGES_URL", SITEURL)

RELATIVE_URLS = False

FEED_DOMAIN = SITEURL
FEED_ALL_ATOM = "feeds/all.atom.xml"

DELETE_OUTPUT_DIRECTORY = True