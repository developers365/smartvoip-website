# SITS SmartVoIP website

Published with GitHub Pages at https://smartvoip.pk.

## Change the site

1. Help pages: `tools/help.md`. Products and features: `tools/build.py`. Home page: `tools/home.html`. Styles: `assets/site.css`.
2. Run `pip install markdown` once, then `python3 tools/build.py`.
3. Commit and push. GitHub publishes it within a few minutes.

Don't edit the generated `index.html` files: the next build overwrites them.

SmartVoIP-PBX opens `/help/<page>/` from its help links, so keep the page names in `help.md`.

`assets/rubik.woff2` is the Rubik font, see `assets/rubik-LICENSE.txt`.
