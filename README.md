# revisionlabs3d.ca

Pelican source for revisionlabs3d.ca. The site exists to send people to the Etsy shop, so every product page leads with the problem it solves and ends with a link to its Etsy listing.

## Layout

```
content/
  pages/products/   one Markdown file per product (Template: product)
  pages/about.md
  pages/notes.md    the Lab Notes list page (/notes/)
  pages/404.md
  notes/            Lab Notes posts (/notes/<slug>/)
  images/           product photos and logo
  extra/            _redirects and robots.txt, copied to the site root
theme/              templates and CSS
pelicanconf.py      local settings
publishconf.py      production settings (used by Cloudflare Pages)
```

## Build locally

```
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
pelican content -r -l          # http://localhost:8000, rebuilds on save
```

## Cloudflare Pages settings

- Build command: `pip install -r requirements.txt && pelican content -s publishconf.py`
- Build output directory: `output`
- Environment variable: `PYTHON_VERSION` = `3.12` (or match what authorrao.com uses)

Push the rebuild to a new branch first. Cloudflare Pages builds a preview URL for each branch, so you can check it before merging into the production branch.

## Adding a product

Copy an existing file in `content/pages/products/` and change the metadata:

| Field | What it's for |
|---|---|
| `Title` | Product name; also the browser title and search result title |
| `Slug`, `URL`, `Save_as` | Keep all three in step: `products/<slug>/` |
| `Order` | Position on the homepage (1 = first) |
| `Problem` | One sentence: the problem, in the buyer's words |
| `Description` | Meta description for search and link previews (~150 characters) |
| `Etsy` | Direct listing URL |
| `Image` | e.g. `images/products/<slug>.jpg`; also used as the link-preview image |

## Adding product photos

1. Save the photo in `content/images/products/`, named after the product's slug, e.g. `toyota-matrix-phone-mount.jpg`.
2. Add an `Image:` line to the metadata block at the top of the product file, before the first blank line:
   `Image: images/products/toyota-matrix-phone-mount.jpg`
3. That one photo is used on the homepage card (cropped to 4:3), at the top of the product page, and as the preview image when the link is shared.

Extra photos go in the page body with Markdown:
`![The mount in the dash]({static}/images/products/toyota-matrix-phone-mount-2.jpg)`

Aim for JPGs about 1600 px wide and under ~300 KB. Keep the subject near the centre so the 4:3 card crop doesn't cut it off.

## Adding a Lab Note

Create `content/notes/YYYY-MM-DD-<slug>.md` with `Title`, `Date`, `Slug`, `Description`, and optionally `Product: <product slug>` to show a link to that product at the end of the note. Add `Status: draft` to keep it off the live site until it's ready.

## Before the first deploy

- [ ] Replace the `Etsy:` shop URL in each product file with the direct listing URL
- [ ] Add product photos and the `Image:` lines (see the TODO comments in each product file)
- [ ] Fill in the TODO comments in the product files and the Lab Note
- [ ] Copy the logo from the old repo to `content/images/logo.png` and set `LOGO` in `pelicanconf.py`
- [ ] Set `CONTACT_EMAIL` and `INSTAGRAM_URL` in `pelicanconf.py` if you want them in the footer
- [ ] Add the old note's URL to `content/extra/_redirects`
- [ ] After going live: submit `https://revisionlabs3d.ca/sitemap.xml` in Google Search Console
