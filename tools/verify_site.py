#!/usr/bin/env python3
"""Static QA gate for the SealQ B2B site.

Usage: python3 tools/verify_site.py [site_root]

Uses only the Python standard library so it also runs in plain CI/build images.
Checks: metadata, single H1, JSON-LD parsing, internal links/assets, sitemap
coverage, Cloudflare-obfuscation leftovers and the IndexNow key file.
"""
from __future__ import annotations

import json
import re
import sys
import urllib.parse
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent / "site").resolve()
BASE_HOST = "go.freshlocksealer.com"
SITE_ORIGIN = "https://" + BASE_HOST
# Pages that are intentionally excluded from the sitemap.
NOINDEX_OK = {"404.html", "privacy.html", "terms.html"}
SKIP_FILES = {"404.html", "privacy.html", "terms.html"}
EXPECTED_MIN = {"index.html", "wholesale/index.html", "blog/index.html", "sitemap.xml",
                "robots.txt", "llms.txt", "e482acbb55a0d7d3.txt"}

errors: list[str] = []
warnings: list[str] = []


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title = ""
        self._in_title = False
        self.meta: dict[str, str] = {}
        self.links: list[str] = []
        self.assets: list[str] = []
        self.h1 = 0
        self.h2 = 0
        self.imgs: list[dict[str, str]] = []
        self.ld_json: list[str] = []
        self._in_ld = False
        self._ld_buf: list[str] = []
        self.canonical = ""
        self.html_lang = ""

    def handle_starttag(self, tag, attrs):
        a = {k.lower(): (v or "") for k, v in attrs}
        if tag == "html":
            self.html_lang = a.get("lang", "")
        elif tag == "title":
            self._in_title = True
        elif tag == "meta":
            key = a.get("name") or a.get("property") or a.get("http-equiv")
            if key:
                self.meta[key.lower()] = a.get("content", "")
        elif tag == "link":
            rel = a.get("rel", "").lower()
            if rel == "canonical":
                self.canonical = a.get("href", "")
            if a.get("href"):
                if rel in ("stylesheet", "icon", "preload", "alternate"):
                    self.assets.append(a["href"])
        elif tag == "h1":
            self.h1 += 1
        elif tag == "h2":
            self.h2 += 1
        elif tag == "img":
            self.imgs.append(a)
            if a.get("src"):
                self.assets.append(a["src"])
        elif tag == "script":
            if a.get("src"):
                self.assets.append(a["src"])
            if a.get("type", "").lower() == "application/ld+json":
                self._in_ld = True
                self._ld_buf = []
        elif tag in ("a", "area"):
            if a.get("href"):
                self.links.append(a["href"])
        elif tag in ("video", "source", "audio"):
            for k in ("src", "poster"):
                if a.get(k):
                    self.assets.append(a[k])

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False
        elif tag == "script" and self._in_ld:
            self._in_ld = False
            self.ld_json.append("".join(self._ld_buf))

    def handle_data(self, data):
        if self._in_title:
            self.title += data
        if self._in_ld:
            self._ld_buf.append(data)


def local_url_paths(url: str):
    """Return local path candidates for a same-origin URL, or [] if external."""
    url = url.strip()
    if not url or url.startswith(("#", "mailto:", "tel:", "javascript:", "data:")):
        return []
    if url.startswith("//"):
        url = "https:" + url
    if url.startswith("http"):
        p = urllib.parse.urlparse(url)
        if p.netloc != BASE_HOST:
            return []
        path = p.path or "/"
    else:
        path = url.split("#")[0].split("?")[0]
        path = urllib.parse.unquote(path)
    return [path]


def resolve_target(path: str):
    """Resolve a clean URL path to file(s) that Vercel could serve."""
    p = path.strip("/")
    if p == "":
        cands = ["index.html"]
    elif "." in p.rsplit("/", 1)[-1]:
        cands = [p, p + ".html"]
    else:
        cands = [p, p + ".html", p + "/index.html"]
    return [ROOT / c for c in cands]


def check_asset_path(path: str, where: str):
    if path.startswith("/api/"):
        return  # serverless function lives outside site/, not a static file
    cands = resolve_target(path)
    if not any(c.is_file() for c in cands):
        errors.append(f"{where}: missing target {path}")


def main():
    if not ROOT.is_dir():
        print(f"ERROR: site root not found: {ROOT}")
        return 2
    for needed in sorted(EXPECTED_MIN):
        if not (ROOT / needed).is_file():
            errors.append(f"missing required file: {needed}")

    html_files = sorted(p for p in ROOT.rglob("*.html") if p.is_file())
    page_data: dict[str, Page] = {}
    for p in html_files:
        rel = p.relative_to(ROOT).as_posix()
        raw = p.read_text("utf-8", errors="replace")
        pg = Page()
        pg.feed(raw)
        pg.close()
        page_data[rel] = pg
        if "cdn-cgi/l/email-protection" in raw or "data-cfemail" in raw:
            errors.append(f"{rel}: Cloudflare email-obfuscation leftovers")
        if "static.cloudflareinsights.com" in raw:
            errors.append(f"{rel}: Cloudflare beacon leftovers")
        if not pg.title.strip():
            errors.append(f"{rel}: missing <title>")
        if not pg.meta.get("description"):
            errors.append(f"{rel}: missing meta description")
        if not pg.canonical and rel not in ("404.html",):
            errors.append(f"{rel}: missing canonical")
        if rel not in SKIP_FILES:
            if pg.h1 != 1:
                errors.append(f"{rel}: expected exactly 1 H1, got {pg.h1}")
            if not pg.html_lang:
                errors.append(f"{rel}: missing html lang")
        for i, ld in enumerate(pg.ld_json):
            try:
                json.loads(ld)
            except Exception as exc:  # noqa: BLE001
                errors.append(f"{rel}: JSON-LD #{i + 1} invalid: {exc}")
        for img in pg.imgs:
            if "alt" not in img:
                errors.append(f"{rel}: <img src={img.get('src')}> missing alt")
            for k in ("width", "height"):
                if k not in img:
                    warnings.append(f"{rel}: <img src={img.get('src')}> missing {k}")
        for href in pg.links:
            for path in local_url_paths(href):
                check_asset_path(path, rel + " link")
        for src in pg.assets:
            for path in local_url_paths(src):
                check_asset_path(path, rel + " asset")
                break

    # Sitemap: must be valid XML, canonical and cover every indexable page.
    sm_path = ROOT / "sitemap.xml"
    if sm_path.is_file():
        try:
            root = ET.parse(sm_path).getroot()
            ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
            locs = []
            for u in root.findall("s:url", ns):
                loc = (u.findtext("s:loc", namespaces=ns) or "").strip()
                locs.append(loc)
                p = urllib.parse.urlparse(loc)
                if p.netloc != BASE_HOST or p.scheme != "https":
                    errors.append(f"sitemap: non-canonical origin {loc}")
                    continue
                if not any(c.is_file() for c in resolve_target(p.path)):
                    errors.append(f"sitemap: URL has no file: {loc}")
            for loc in locs:
                if len([x for x in locs if x == loc]) > 1:
                    errors.append(f"sitemap: duplicate {loc}")
            indexable = []
            for p in html_files:
                rel = p.relative_to(ROOT).as_posix()
                if rel in SKIP_FILES:
                    continue
                path = "/" + rel
                if path.endswith("/index.html"):
                    path = path[: -len("/index.html")] or "/"
                elif path.endswith(".html"):
                    path = path[:-5]
                indexable.append(SITE_ORIGIN + path)
            missing = sorted(set(indexable) - set(locs))
            extra = sorted(set(locs) - set(indexable))
            for x in missing:
                errors.append(f"sitemap: missing indexable page {x}")
            for x in extra:
                warnings.append(f"sitemap: listed page not found in HTML set {x}")
        except ET.ParseError as exc:
            errors.append(f"sitemap.xml invalid XML: {exc}")

    robots = ROOT / "robots.txt"
    if robots.is_file() and "Sitemap: " + SITE_ORIGIN + "/sitemap.xml" not in robots.read_text("utf-8", "replace"):
        errors.append("robots.txt: missing Sitemap line")

    key_file = ROOT / "e482acbb55a0d7d3.txt"
    if key_file.is_file() and key_file.read_text("utf-8", "replace").strip() != "e482acbb55a0d7d3":
        errors.append("IndexNow key file content mismatch")

    print(f"Checked {len(html_files)} HTML pages under {ROOT}")
    for w in warnings:
        print("WARN:", w)
    for e in errors:
        print("ERROR:", e)
    print(f"RESULT: {len(errors)} error(s), {len(warnings)} warning(s)")
    return 0 if not errors else 1


if __name__ == "__main__":
    sys.exit(main())
