#!/usr/bin/env python3
"""Validate legacy redirects and the preserved company address."""
from pathlib import Path
from xml.etree import ElementTree as ET
import re
ROOT = Path(__file__).resolve().parent.parent / "docs"
HOST = "https://reblebro.github.io/"
routes = ["technology/", "technology/naroth/", "technology/voramnia/", "technology/aether/", "technology/nexio/", "technology/parallax/", "technology/moros/", "technology/scale/", "technology/veykreth/", "research/", "development/", "collaboration/", "contact/", "subscribe/", "sitemap/"]
for route, target in [(r, r) for r in routes] + [("about/", "omnivareth/#founder")]:
    body = (ROOT / route / "index.html").read_text(encoding="utf-8")
    assert 'name="robots" content="noindex,follow"' in body, route
    assert f'rel="canonical" href="{HOST + target.split("#")[0]}"' in body, route
    assert f'content="0; url={HOST + target}"' in body, route
    assert "location.search" in body and "location.hash" in body, route
about = (ROOT / "index.html").read_text(encoding="utf-8")
assert f'rel="canonical" href="{HOST}omnivareth/"' in about
assert 'id="founder"' in about
assert not re.search(r"/omnivareth/(?:technology|research|development|collaboration|contact|subscribe|sitemap|assets)/", about)
feed = ET.parse(ROOT / "feed.xml").getroot().find("channel")
assert feed.findtext("link") == HOST + "development/"
ns = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
urls = [n.text for n in ET.parse(ROOT / "sitemap.xml").getroot().findall(ns+"url/"+ns+"loc")]
assert set(urls) == {HOST, HOST+"omnivareth/", *[HOST+r for r in routes]}
print(f"Validated {len(routes)+1} compatibility redirects and About, RSS and sitemap.")
