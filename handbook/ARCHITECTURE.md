# Architecture

Beacon is a static informational website. A Python 3 build script renders the public content into semantic HTML. GitHub Pages serves the generated output over HTTPS.

| Path | Purpose |
| --- | --- |
| `content/site.json` | Site identity and publishing configuration |
| `content/projects.json` | Project descriptions, maturity and verified public links |
| `content/updates.json` | Owner-approved public development announcements |
| `scripts/build.py` | Static site generation using the Python standard library |
| `static/assets/` | CSS and locally served visual assets |
| `docs/` | Generated website and crawl assets served by GitHub Pages |

The site uses standard HTML navigation and a shared stylesheet. The build places the visible content, social metadata and structured data in each applicable HTML file, so visitors and crawlers can read it on the first response. The sitemap and robots file use the same publishing base as the canonical links.

The dedicated website repository holds the public source and generated output. Keep private project repositories and records outside it. Preview and inspection artifacts belong in the inspection archive.

The production artifact is the `docs/` directory. Serve an equivalent directory from any static HTTPS host. After a domain change, set the new HTTPS origin in the site configuration, rebuild, and verify crawl and sharing URLs on the new host. Preserve published routes or configure redirects at the new host.
