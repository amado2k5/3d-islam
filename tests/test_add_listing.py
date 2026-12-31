#!/usr/bin/env python3
"""Offline tests for tools/add_listing.py (no network; runs on a temporary copy of the catalogue)."""
import json, shutil, sys, tempfile
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import add_listing as al

fails = []
def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg)
    if not cond: fails.append(msg)

ok = {
    "crealitycloud": "https://www.crealitycloud.com/model-detail/masjid-al-haram-abc123",
    "makerworld": "https://makerworld.com/en/models/1234567",
    "printables": "https://www.printables.com/model/1234567-masjid-al-haram",
    "cults3d": "https://cults3d.com/en/3d-model/architecture/masjid-al-haram",
    "thingiverse": "https://www.thingiverse.com/thing:1234567",
    "thangs": "https://thangs.com/designer/islam-museum/3d-model/masjid-al-haram-1234567",
    "myminifactory": "https://www.myminifactory.com/object/3d-print-masjid-al-haram-123456",
}
for s, u in ok.items():
    check(al.validate(s, u) is None, f"accepts a real-shaped {s} listing")
bad = [
    ("printables", "http://www.printables.com/model/1234567"),          # not https
    ("printables", "https://www.printables.com/search/models?q=mosque"),  # search page
    ("printables", "https://www.printables.com/@islammuseum"),           # profile
    ("cults3d", "https://www.printables.com/model/1234567"),             # wrong store
    ("thingiverse", "https://www.thingiverse.com/"),                     # home page
    ("makerworld", "https://makerworld.com.evil.io/en/models/1"),        # look-alike host
    ("thangs", "https://thangs.com/designer/x/3d-model/example-model"),  # placeholder
    ("etsy", "https://www.etsy.com/listing/1"),                          # unsupported store
]
for s, u in bad:
    check(al.validate(s, u) is not None, f"rejects {s}: {u}")

site_js = (ROOT / "site" / "app.js").read_text()
for s in al.STORES:
    check(f'"{s}"' in site_js, f"site/app.js renders store key '{s}'")
check(len(al.STORES) == 7, "exactly the 7 supported marketplaces")

with tempfile.TemporaryDirectory() as d:
    cat = Path(d) / "models.json"; shutil.copy(ROOT / "site" / "data" / "models.json", cat)
    check(al.main(["masjid-al-haram", "printables", ok["printables"], "--catalog", str(cat)]) == 0, "writes a valid listing")
    m = next(x for x in json.loads(cat.read_text()) if x["id"] == "masjid-al-haram")
    check(m["listings"].get("printables") == ok["printables"], "listing stored on the right model")
    check(al.main(["no-such-model", "printables", ok["printables"], "--catalog", str(cat)]) == 1, "rejects unknown model id")
    check(al.main(["masjid-al-haram", "cults3d", bad[0][1], "--catalog", str(cat)]) == 1, "rejects bad URL")
    check(al.main(["masjid-al-haram", "printables", "--remove", "--catalog", str(cat)]) == 0, "removes a listing")
    m = next(x for x in json.loads(cat.read_text()) if x["id"] == "masjid-al-haram")
    check("printables" not in m["listings"], "listing removed")
print(f"{len(fails)} failure(s)")
sys.exit(1 if fails else 0)
