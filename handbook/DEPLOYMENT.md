# Deployment

## Publishing model

GitHub Pages can publish the dedicated public website repository on GitHub Free. The designated source is branch `main`, folder `/docs`. GitHub Pages serves the generated files under that folder and runs a deployment when the publishing branch receives a website update. Keep the versioned source and generated files together in the same commit. The site continues serving independently of the development computer.

[Configure GitHub Pages publishing](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)

## Publish a revision

1. Edit the site source and run `python3 scripts/build.py` from the repository root.
2. Preview the generated pages and check links. Commit the source and the regenerated `docs/` output, then push to `main`.
3. Open the repository’s Actions tab and check the Pages deployment run for the commit. Open the site using the HTTPS link in Settings → Pages.
4. Open the changed page in a new browser tab and verify the revised text or other public change. For a deployment audit, record the commit SHA, successful run URL, deployment time, and observed live page.

For a new repository, set Settings → Pages → Build and deployment → Source to **Deploy from a branch**. Select **main** and **/docs**, then save. GitHub provides HTTPS for the default `github.io` address. Select **Enforce HTTPS** when the setting is available.

[GitHub Pages and HTTPS](https://docs.github.com/en/pages/getting-started-with-github-pages/securing-your-github-pages-site-with-https)

## Move to omnivareth.github.io

At the initial check, GitHub’s public user and organization endpoints both returned 404 for Omnivareth. GitHub confirms whether the name can be claimed during organization signup.

1. Sign in as the account that should own Omnivareth. Open [GitHub’s organization plan selection](https://github.com/organizations/plan), select **Free**, and complete the organization signup with the name **Omnivareth**. The same form is available through your GitHub profile picture → Settings → Organizations → New organization.
2. Under the new organization, create an empty **public** repository named exactly `omnivareth.github.io`. Keep it dedicated to the website.
3. From a clone of the website repository, create a local branch for the migration. In `content/site.json`, set `base_url` to `https://omnivareth.github.io/` and `repository` to `https://github.com/Omnivareth/omnivareth.github.io`. Update the live site URL in `README.md`. Run `python3 scripts/build.py` and verify the regenerated `docs/` pages, sitemap, robots guidance, and social URLs. Commit the change.
4. Push the migration commit to `main` of the new repository. For example, after committing on the migration branch, run these commands once, with GitHub authentication for the new organization.

   ```sh
   git remote add omnivareth https://github.com/Omnivareth/omnivareth.github.io.git
   git push omnivareth HEAD:main
   ```

5. In the new repository, configure Pages to deploy from `main` and `/docs`. Confirm the HTTPS homepage, every navigation link, the sitemap, and a subsequent test revision. Verify the new Search Console property and submit its sitemap.
6. Once the new site and second deployment are confirmed, update references to point to the new URL. If keeping a transition page at the old address, publish a brief notice with a direct link to the new site and remove superseded sitemap entries and duplicate content. Retain the old repository history for recovery.

[Create a GitHub organization](https://docs.github.com/en/organizations/collaborating-with-groups-in-organizations/creating-a-new-organization-from-scratch) · [Create a GitHub Pages site](https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site)

## Rollback and independent hosting

Use `git log --oneline` to locate the change to undo, then use `git revert COMMIT_SHA` and push the revert to `main`. Check the resulting Pages run and live release. A revert preserves the event in history and avoids rewriting the branch.

For a move to independently operated hosting, update the canonical base in `content/site.json`, regenerate `docs/`, and copy its contents to the new static server’s document root or matching URL prefix. Configure directory indexes, a 404 page, and HTTPS on that server. Verify the sitemap, public routes, and redirects after switching hostnames.
