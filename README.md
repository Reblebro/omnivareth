# Omnivareth | Project Beacon

Public website for Omnivareth. The site is published on GitHub Pages from `main` → `/docs`.

**Live site** [omnivareth](https://reblebro.github.io/omnivareth/)

- `content/` holds the public identity, project directory and development announcements.
- `static/` holds styles and web image derivatives.
- `scripts/build.py` generates the HTML, sitemap and public asset tree in `docs/`.
- `handbook/` contains the owner’s maintenance and deployment instructions.

Use Python 3.9 or newer and run `python3 scripts/build.py` to regenerate the static website. Review the resulting diff and commit the source and generated pages together. See [How to update](handbook/HOW-TO-UPDATE.md) for editing, preview and rollback.
