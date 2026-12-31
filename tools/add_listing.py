#!/usr/bin/env python3
"""Insert (or remove) a verified marketplace listing URL in site/data/models.json.

  python3 tools/add_listing.py masjid-al-haram printables https://www.printables.com/model/123456-masjid-al-haram --check
  python3 tools/add_listing.py masjid-al-haram printables --remove

Rules (no fake links):
- the model id must already exist in the catalogue and the store must be one of the 7 the site supports;
- the URL must be https on that store's own domain and match the store's listing-page pattern
  (search pages, profiles, home pages, login pages and placeholders are rejected);
- --check also fetches the page: it must answer HTTP 200 and must not redirect off the listing pattern
  (for example to a login or 404 page). Use it once the listing is public.
Exit code: 0 = written, 1 = rejected (nothing written).
"""
import argparse, json, re, subprocess, sys
from pathlib import Path
from urllib.parse import urlparse

CATALOG = Path(__file__).resolve().parent.parent / "site" / "data" / "models.json"
STORES = {  # key used by site/app.js -> (allowed hosts, listing path pattern)
    "crealitycloud": ({"crealitycloud.com", "www.crealitycloud.com"}, r"^/(?:[a-z]{2}(?:-[a-z]{2})?/)?model-detail/[\w%-]+"),
    "makerworld": ({"makerworld.com", "www.makerworld.com"}, r"^/(?:[a-z]{2}(?:-[a-z]{2})?/)?models/\d+"),
    "printables": ({"www.printables.com", "printables.com"}, r"^/(?:[a-z]{2}/)?model/\d+"),
    "cults3d": ({"cults3d.com", "www.cults3d.com"}, r"^/(?:[a-z]{2}/)?(?:3d-model|modele-3d|modelo-3d|3d-modell)/[\w-]+/[\w%-]+"),
    "thingiverse": ({"www.thingiverse.com", "thingiverse.com"}, r"^/thing:\d+"),
    "thangs": ({"thangs.com", "www.thangs.com"}, r"^/designer/[^/]+/3d-model/[\w%-]+"),
    "myminifactory": ({"www.myminifactory.com", "myminifactory.com"}, r"^/(?:[a-z]{2}/)?object/3d-print-[\w%-]+"),
}
PLACEHOLDER = re.compile(r"example|placeholder|todo|xxx|lorem|your-?model|/0+(?:\D|$)", re.I)

def validate(store, url):
    if store not in STORES:
        return f"unknown store '{store}'; use one of: {', '.join(STORES)}"
    u = urlparse(url)
    hosts, pattern = STORES[store]
    if u.scheme != "https":
        return "URL must start with https://"
    if u.hostname not in hosts:
        return f"host {u.hostname!r} is not {store} ({', '.join(sorted(hosts))})"
    if not re.match(pattern, u.path):
        return f"path {u.path!r} is not a {store} listing page (expected {pattern})"
    if PLACEHOLDER.search(url):
        return "URL looks like a placeholder"
    return None

def check_online(store, url):
    r = subprocess.run(["curl", "-sL", "-o", "/dev/null", "-w", "%{http_code} %{url_effective}", "--max-time", "25",
                        "-A", "Mozilla/5.0 (islam.museum listing check)", url], capture_output=True, text=True)
    if r.returncode != 0:
        return f"could not fetch the URL (curl exit {r.returncode})"
    code, final = r.stdout.split(" ", 1)
    if code != "200":
        return f"listing page answered HTTP {code}"
    err = validate(store, final)
    return f"redirected off the listing page to {final} ({err})" if err else None

def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("id"); ap.add_argument("store"); ap.add_argument("url", nargs="?")
    ap.add_argument("--remove", action="store_true"); ap.add_argument("--check", action="store_true")
    ap.add_argument("--catalog", default=str(CATALOG))
    a = ap.parse_args(argv)
    data = json.loads(Path(a.catalog).read_text(encoding="utf-8"))
    model = next((m for m in data if m.get("id") == a.id), None)
    if model is None:
        print(f"REJECTED: no model with id '{a.id}' in the catalogue"); return 1
    if a.store not in STORES:
        print(f"REJECTED: unknown store '{a.store}'; use one of: {', '.join(STORES)}"); return 1
    listings = model.setdefault("listings", {})
    if a.remove:
        listings.pop(a.store, None)
    else:
        if not a.url:
            print("REJECTED: give a URL or --remove"); return 1
        err = validate(a.store, a.url) or (check_online(a.store, a.url) if a.check else None)
        if err:
            print(f"REJECTED: {err}"); return 1
        listings[a.store] = a.url
    Path(a.catalog).write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"OK: {a.id}.listings = {json.dumps(listings)}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
