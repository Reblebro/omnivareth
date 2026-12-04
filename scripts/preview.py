#!/usr/bin/env python3
"""Serve generated pages on loopback at their configured URL prefix."""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit
import json


ROOT = Path(__file__).resolve().parent.parent
site = json.loads((ROOT / "content/site.json").read_text(encoding="utf-8"))
prefix = urlsplit(site["base_url"]).path.rstrip("/")


class PreviewHandler(SimpleHTTPRequestHandler):
    def translate_path(self, url):
        route = urlsplit(url).path
        if prefix and route.startswith(prefix + "/"):
            route = route[len(prefix):]
        return super().translate_path(route)


handler = partial(PreviewHandler, directory=ROOT / "docs")
with ThreadingHTTPServer(("127.0.0.1", 8000), handler) as server:
    print(f"Preview at http://127.0.0.1:8000{prefix}/", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
