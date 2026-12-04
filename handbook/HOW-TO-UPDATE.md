# How to update the website

Work from a clone of the dedicated website repository. Start with the latest `main` and edit the source that owns the relevant information.

| Change | Edit |
| --- | --- |
| Organization identity, business contact, verified account links or publishing base | `content/site.json` |
| Project descriptions, public status and verified releases | `content/projects.json` |
| An owner-approved development announcement | `content/updates.json` |
| Styling, type sizes, spacing or local imagery | `static/assets/` |
| Shared layout or page structure | `scripts/build.py` |

For a project, preserve its existing route when possible so bookmarks and search results continue to work. Verify repository and release links in a signed-out browser. For an announcement, add an entry using the existing fields and date format. Review the exact public wording and remove protected implementation details or references to internal records before staging it. For a visual change, preview at narrow and wide widths and preserve the approved logo artwork.

Build and preview from the repository root.

```sh
python3 scripts/build.py
python3 scripts/preview.py
```

Review the source and generated output, especially new links, headings and mobile layout. Stage the edited source and the regenerated files together. Use a pull request or a reviewed commit on `main`. Each update to `main` triggers publishing after Pages is enabled for `main` and `/docs`. Check the deployment result in the repository Actions tab and open the affected pages on the HTTPS site.

The build checks sitemap routes, canonical URLs, page metadata, internal links and the Google ownership file. The source copy under `static/` must match the checksum in `content/site.json`. After Pages publishes, run `python3 scripts/validate.py --live --external` to compare the served site with `docs/` and check public links.

## Restore the prior version

Identify the affected commit in the repository history. Revert the commit through a pull request or use `git revert <commit>` on a clean branch. Review the revert and merge it into `main`. This creates a recorded rollback and publishes the earlier content. Check the hosted page after Pages reports success.

## Move to another host

Set the public base URL in `content/site.json` to the new HTTPS address. Rebuild and serve the generated `docs/` directory at that address. Confirm links, metadata, robots.txt and the sitemap before redirecting traffic and submitting the new sitemap.
