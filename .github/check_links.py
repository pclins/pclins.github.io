"""Check the static site from the repository root using only the standard library."""
import re
import time
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import unquote, urljoin, urlsplit
from urllib.request import Request, urlopen

HOME = "https://" + Path("CNAME").read_text().strip() + "/"
links = set()
anchors = set()


class Site(HTMLParser):
    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            if key in ("href", "src") and value is not None:
                links.add(urljoin(HOME, value))
            if key == "id":
                anchors.add(value)


Site().feed(Path("index.html").read_text())
for loc in ET.parse("sitemap.xml").iterfind(".//{*}loc"):
    links.add(loc.text.strip())
for line in Path("robots.txt").read_text().splitlines():
    if line.lower().startswith("sitemap:"):
        links.add(line.split(":", 1)[1].strip())
themes = re.search(r"weeklyThemes\s*=\s*\[([^]]+)\]", Path("js/theme.js").read_text())
for theme in re.findall(r"""['"]([\w-]+)['"]""", themes[1]):
    links.add(urljoin(HOME, f"css/{theme}.css"))


def check_remote(url):
    for attempt in range(2):
        try:
            with urlopen(Request(url, headers={"User-Agent": "PauloLins-LinkChecker/1.0"}), timeout=15):
                return True
        except OSError as error:
            if isinstance(error, HTTPError) and error.code in (401, 403, 429):
                print(f"::warning::Manual check needed for {url} ({error})")
                return True
            if attempt:
                print(f"::error::{url} ({error})")
                return False
            time.sleep(2)


files = {str(p) for p in Path(".").rglob("*") if p.is_file()}
failed = 0
for url in sorted(links):
    parts = urlsplit(url)
    if parts.scheme not in ("http", "https"):
        continue
    if parts.hostname == urlsplit(HOME).hostname:
        path = unquote(parts.path.lstrip("/")) or "index.html"
        if path not in files or (path == "index.html" and parts.fragment and unquote(parts.fragment) not in anchors):
            print(f"::error::Missing local target {url}")
            failed += 1
    elif not check_remote(url):
        failed += 1
print(f"Found {failed} broken links.")
raise SystemExit(bool(failed))
