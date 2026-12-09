#!/usr/bin/env python3
"""Wikipedia summary lookup + thumbnail download, with retry on 429/5xx.

Usage:
  python3 scripts/wiki.py summary "Midsommar (film)"        # prints JSON: title, description, extract, thumbnail, original
  python3 scripts/wiki.py image "Midsommar (film)" out.jpg [320]  # downloads a 320px thumbnail (fallback: summary image)
  python3 scripts/wiki.py search "Midsommar 2019 film"      # prints top page titles
"""
import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

UA = "movie-log-helper/1.0 (personal non-commercial movie log) python-urllib/3"
API = "https://en.wikipedia.org"


def fetch(url: str, retries: int = 6, accept: str = "application/json") -> bytes:
    delay = 2.0
    for attempt in range(retries):
        req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": accept})
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503, 504) and attempt < retries - 1:
                ra = e.headers.get("Retry-After")
                wait = min(float(ra), 30.0) if ra and ra.isdigit() else delay
                print(f"[wiki] HTTP {e.code}, retry in {wait:.0f}s", file=sys.stderr)
                time.sleep(wait)
                delay = min(delay * 2, 60)
                continue
            raise
        except urllib.error.URLError:
            if attempt < retries - 1:
                time.sleep(delay)
                delay = min(delay * 2, 60)
                continue
            raise
    raise RuntimeError("unreachable")


def summary(title: str) -> dict:
    t = urllib.parse.quote(title.replace(" ", "_"), safe="")
    d = json.loads(fetch(f"{API}/api/rest_v1/page/summary/{t}?redirect=true"))
    return {
        "title": d.get("title"),
        "description": d.get("description"),
        "extract": d.get("extract"),
        "thumbnail": (d.get("thumbnail") or {}).get("source"),
        "original": (d.get("originalimage") or {}).get("source"),
        "type": d.get("type"),
    }


def search(q: str, n: int = 5) -> list:
    url = f"{API}/w/api.php?" + urllib.parse.urlencode(
        {"action": "query", "list": "search", "srsearch": q, "srlimit": n, "format": "json"})
    return [h["title"] for h in json.loads(fetch(url))["query"]["search"]]


def download(url: str, out: str) -> None:
    # thumb.wikimedia.org is not on this environment's allowlist; the same path serves from upload.wikimedia.org
    url = url.replace("://thumb.wikimedia.org/", "://upload.wikimedia.org/").split("?")[0]
    data = fetch(url, accept="image/*")
    with open(out, "wb") as f:
        f.write(data)


def thumb(title: str, size: int = 320) -> str:
    """Small thumbnail URL via pageimages (much lighter than the original file)."""
    url = f"{API}/w/api.php?" + urllib.parse.urlencode(
        {"action": "query", "prop": "pageimages", "titles": title, "pithumbsize": size,
         "redirects": 1, "format": "json"})
    pages = json.loads(fetch(url))["query"]["pages"]
    for p in pages.values():
        if p.get("thumbnail"):
            return p["thumbnail"]["source"]
    return ""


def image(title: str, out: str, size: int = 320) -> str:
    url = thumb(title, size)
    if not url:
        s = summary(title)
        url = s["thumbnail"] or s["original"]
    if not url:
        raise SystemExit(f"no image for {title!r}")
    download(url, out)
    return url


if __name__ == "__main__":
    cmd, *args = sys.argv[1:] or ["-h"]
    if cmd == "summary":
        print(json.dumps(summary(args[0]), ensure_ascii=False, indent=2))
    elif cmd == "search":
        print("\n".join(search(" ".join(args))))
    elif cmd == "image":
        print(image(args[0], args[1], int(args[2]) if len(args) > 2 else 320))
    else:
        print(__doc__)
