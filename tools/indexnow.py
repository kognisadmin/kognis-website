"""Tell IndexNow search engines (Bing, Yandex, Seznam, Naver and others) that
the pages in sitemap.xml are new or changed. Google does not use IndexNow:
for Google, submit sitemap.xml in Search Console.

Run it only after the site is live:  python3 tools/indexnow.py src"""
import json
import pathlib
import re
import sys
import urllib.request

src = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "src")
urls = re.findall(r"<loc>(.*?)</loc>", (src / "sitemap.xml").read_text())
key = next(p.stem for p in src.glob("*.txt") if re.fullmatch(r"[0-9a-f]{32}", p.stem))
body = json.dumps({"host": "getkognis.com", "key": key, "urlList": urls}).encode()
req = urllib.request.Request("https://api.indexnow.org/indexnow", body, {"Content-Type": "application/json; charset=utf-8"})
with urllib.request.urlopen(req, timeout=30) as r:
    print(r.status, "for", len(urls), "pages")
