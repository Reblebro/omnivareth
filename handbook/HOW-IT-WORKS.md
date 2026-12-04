# How it works

The same HTML and CSS support desktop, mobile and keyboard visitors. Each of the seven projects has a permanent detail page. Technology lists the projects and their documented public status. Research describes directions under investigation, and Development records approved updates. Contact opens the visitor's email client when they choose the business email link.

The build translates the content and publishing configuration into a static output directory. It prepares canonical tags, social sharing tags and the sitemap for the configured site address. Each normal page can be loaded directly with a browser or followed from another page.

From the repository root, build a local copy and serve it over loopback.

```sh
python3 scripts/build.py
python3 -m http.server 8000 --bind 127.0.0.1 --directory docs
```

Open the local website at [127.0.0.1:8000](http://127.0.0.1:8000/). Use Control+C to stop the preview server.

After GitHub Pages is enabled for the publishing branch and folder, GitHub serves the committed output and records deployments. The local preview is useful for checking work before a push. The hosted website depends on GitHub Pages for availability.
