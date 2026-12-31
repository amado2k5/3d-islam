#!/usr/bin/env python3
"""Harvest openly licensed reference photos from Wikimedia Commons for every catalogue item.
Usage: python3 tools/harvest_commons.py [ids...]   -> research/references/auto/<id>.json + research/references/SUMMARY.md
Finds the best-matching Commons category, walks it (and one level of subcategories) and keeps
files >= 1600 px with licenses that allow commercial reuse. It is polite (UA, delay, retry on 429/maxlag).
"""
import json, os, re, sys, time, urllib.parse, urllib.request
UA = "3d-islam-research/1.0 (https://github.com/amado2k5/3d-islam; reference photo research)"
API = "https://commons.wikimedia.org/w/api.php"
OUT = "research/references/auto"
OK = re.compile(r"^(CC0|Public domain|No restrictions|PD.*|CC BY(-SA)? \d.*|CC BY \d.*|KOGL Type 1|Attribution|Licence Ouverte.*|GFDL.*)$", re.I)
def api(**p):
    p.update(format="json", maxlag="5")
    url = API + "?" + urllib.parse.urlencode(p)
    for attempt in range(6):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=40) as r:
                j = json.loads(r.read().decode())
            if "error" in j and j["error"].get("code") == "maxlag": time.sleep(5 * (attempt + 1)); continue
            time.sleep(1.2); return j
        except Exception as e:
            time.sleep(4 * (attempt + 1))
    return {}
def find_category(terms):
    for t in terms:
        j = api(action="query", list="search", srsearch=t, srnamespace=14, srlimit=5)
        hits = [h["title"] for h in j.get("query", {}).get("search", [])]
        hits = [h for h in hits if not re.search(r"(in art|maps|people|interior|night|videos|audio|fire|riots|clashes|raids|protests)", h, re.I)]
        if hits: return hits[0]
    return None
def files_in(cat, depth=1):
    out = {}; cats = [cat]
    if depth:
        j = api(action="query", list="categorymembers", cmtitle=cat, cmtype="subcat", cmlimit=50)
        subs = [c["title"] for c in j.get("query", {}).get("categorymembers", [])]
        subs = [s for s in subs if re.search(r"(exterior|aerial|bird|minaret|dome|facade|façade|views|courtyard|gate|20\d\d|general)", s, re.I)]
        cats += subs[:8]
    for c in cats:
        j = api(action="query", generator="categorymembers", gcmtitle=c, gcmtype="file", gcmlimit=200,
                prop="imageinfo", iiprop="url|size|extmetadata", iiextmetadatafilter="LicenseShortName|Artist|DateTimeOriginal|ImageDescription")
        for p in j.get("query", {}).get("pages", {}).values():
            ii = (p.get("imageinfo") or [None])[0]
            if not ii or ii["width"] < 1600 or not re.search(r"\.(jpe?g|png|tiff?)$", p["title"], re.I): continue
            m = ii.get("extmetadata") or {}; m = m if isinstance(m, dict) else {}; lic = m.get("LicenseShortName", {}).get("value", "")
            clean = lambda s: re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", s or "")).strip()
            out[p["title"]] = {"file": p["title"][5:], "category": c, "page": ii["descriptionurl"], "original_url": ii["url"],
                "size_px": [ii["width"], ii["height"]], "license": lic, "commercial_ok": bool(OK.match(lic)) and "NC" not in lic and "ND" not in lic,
                "share_alike": "SA" in lic, "author": clean(m.get("Artist", {}).get("value"))[:100],
                "date": clean(m.get("DateTimeOriginal", {}).get("value"))[:25], "description": clean(m.get("ImageDescription", {}).get("value"))[:160]}
    return out
def year(d):
    y = re.findall(r"(1[89]\d\d|20\d\d)", d or ""); return int(y[0]) if y else 0
def score(f):
    s = year(f["date"]) / 100.0
    s += 3 if not f["share_alike"] else 0
    s += 2 if re.search(r"(aerial|bird|exterior|minaret|dome|facade|view|general)", f["file"] + f["category"] + f["description"], re.I) else 0
    s -= 3 if re.search(r"(interior|inside|ceiling|carpet|people|pilgrim|selfie|night)", f["file"] + f["description"], re.I) else 0
    s += min(f["size_px"][0] * f["size_px"][1] / 12e6, 1.5)
    return s
def main():
    items = json.load(open("research/mosques.json")) + json.load(open("research/batch2-zeena-arabesque-trays-inventions-requested.json"))
    want = set(sys.argv[1:])
    os.makedirs(OUT, exist_ok=True)
    for it in items:
        if want and it["id"] not in want: continue
        if not want and os.path.exists(f"{OUT}/{it['id']}.json"): continue
        name = re.sub(r"\(.*?\)", "", it["name"]).strip()
        terms = [name, it["name"]] + (it.get("reference_images", {}).get("search_terms") or [])
        if it.get("location"): terms.insert(1, name + " " + it["location"].split(",")[0])
        cat = find_category(terms)
        files = files_in(cat) if cat else {}
        ranked = sorted([f for f in files.values() if f["commercial_ok"]], key=score, reverse=True)
        rec = {"id": it["id"], "name": it["name"], "commons_category": cat, "candidates_total": len(files),
               "commercial_ok_total": len(ranked), "top": ranked[:15],
               "gaps": ([] if ranked else ["no commercially reusable >=1600px photos found automatically"]) +
                       ([] if any(not f["share_alike"] for f in ranked[:15]) else ["only share-alike licensed photos in top results"]) +
                       ([] if any(year(f["date"]) >= 2018 for f in ranked[:15]) else ["no photos dated 2018 or later in top results"])}
        json.dump(rec, open(f"{OUT}/{it['id']}.json", "w"), indent=1, ensure_ascii=False)
        print(it["id"], cat, len(files), len(ranked), flush=True)
    # summary
    rows = []
    for it in items:
        p = f"{OUT}/{it['id']}.json"
        if not os.path.exists(p): rows.append(f"| {it['name']} | not harvested | | | |"); continue
        r = json.load(open(p)); t = r["top"][0] if r["top"] else None
        rows.append(f"| {it['name']} | {r['commons_category'] or '-'} | {r['commercial_ok_total']} | " +
                    (f"[{t['file'][:50]}]({t['page']}) · {t['license']} · {t['date'][:10]}" if t else "-") + f" | {'; '.join(r['gaps']) or '-'} |")
    open("research/references/SUMMARY.md", "w").write("# Reference photo harvest (Wikimedia Commons)\n\nGenerated by tools/harvest_commons.py. 'Usable' counts files of at least 1600 px whose license allows commercial reuse (CC0/PD/CC BY/CC BY-SA/KOGL-1; share-alike flagged in the JSON). These are candidates and still need a human pick of views (front, sides, rear, aerial).\n\n| Item | Commons category | Usable | Top candidate | Gaps |\n|---|---|---|---|---|\n" + "\n".join(rows) + "\n")
main()
