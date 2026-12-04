# Search discoverability

## Crawl and sharing requirements

Review the generated `docs/` output before deployment. Public pages should have a distinct title and description, a canonical HTTPS URL, and Open Graph and sharing metadata. The sitemap should list the canonical public pages and each destination should respond over HTTPS. Organization and founder information should agree between the visible content and the structured data. Link only to project repositories and releases that resolve publicly.

Google and other crawlers can determine the organization, founder, and project purpose from static HTML. Search engines choose whether and when to index pages. The sitemap and Search Console ownership verification support discovery and diagnosis.

A GitHub Pages project site can live under a repository path. Crawler rules apply at the host root `/robots.txt`. A robots file under the project path is served as a site artifact, while direct sitemap submission is the reliable way to give Google its URL in this layout. At the preferred organization-hosted root, the generated robots file is served at the host root.

[Robots.txt location and scope](https://developers.google.com/search/docs/crawling-indexing/robots/robots_txt)

## Verify in Google Search Console

1. Sign in to the Google account that should control the property. Open [Google Search Console](https://search.google.com/search-console/welcome).
2. Add a **URL prefix** property using the exact live HTTPS address with its trailing slash. Use `https://reblebro.github.io/omnivareth/` for the personal-account deployment if that is the active address. Use `https://omnivareth.github.io/` after the organization launch. Create separate properties when both addresses need inspection.
3. Select **HTML file** verification. Download the file Google provides and preserve its filename and contents. Add it to the published root so Google’s verification URL returns the file unchanged. If the build replaces generated output, add a persistent source copy and a build copy step for this file before filing the verification request.
4. Commit and push to `main`. Wait for the Pages deployment and open the exact verification URL from Search Console. Confirm that it serves the expected file with HTTP 200, then select **Verify**. Keep the verification file published for continuing ownership checks.
5. In Search Console, open **Sitemaps** and submit the deployed sitemap URL. For example, use `https://omnivareth.github.io/sitemap.xml` after the organization launch.
6. Use **URL Inspection** on the homepage and a project page. Run a live test to confirm Google can fetch each page and review the declared canonical. Indexing and ranking results are determined by Google and may take time.

[Verify site ownership](https://support.google.com/webmasters/answer/9008080) · [Submit a sitemap](https://support.google.com/webmasters/answer/7451001)
