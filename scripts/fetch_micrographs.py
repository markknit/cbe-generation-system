#!/usr/bin/env python3
"""fetch_micrographs.py - build the local micrograph library (rural schools have no microscopes).
Searches Wikimedia Commons, keeps only CC0 / public domain / CC BY (decided 2026-11-27, Mark), downloads a 1280 px copy and records
title, licence, author, source page in data/micrographs/index.json. Pictures are reviewed by a person before use (contact sheet).
  python3 scripts/fetch_micrographs.py "search term" [...] [--max 6]"""
import json, os, re, sys, time, urllib.parse, urllib.request
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIR = os.path.join(ROOT, "data", "micrographs"); IDX = os.path.join(DIR, "index.json")
UA = {"User-Agent": "cbe-deck-research/1.0 (education project)"}
def get(u, tries=6):
    for i in range(tries):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60).read()
        except Exception as e:
            time.sleep(8 * (i + 1))
    raise RuntimeError("fetch failed " + u)
def main():
    a = [x for x in sys.argv[1:] if not x.startswith("--")]; mx = int(sys.argv[sys.argv.index("--max") + 1]) if "--max" in sys.argv else 6
    if "--max" in sys.argv: a = [x for x in a if x != str(mx)]
    idx = json.load(open(IDX)) if os.path.exists(IDX) else {}
    os.makedirs(os.path.join(DIR, "raw"), exist_ok=True)
    for term in a:
        q = {"action": "query", "format": "json", "prop": "imageinfo", "iiprop": "url|extmetadata|size", "iiurlwidth": 1280}
        if term.startswith("Category:"): q.update({"generator": "categorymembers", "gcmtitle": term, "gcmnamespace": 6, "gcmlimit": 40})  # a Commons category
        else: q.update({"generator": "search", "gsrsearch": term, "gsrnamespace": 6, "gsrlimit": 25})
        u = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(q)
        r = json.loads(get(u)); n = 0
        for p in sorted((r.get("query", {}).get("pages") or {}).values(), key=lambda p: p.get("index", 0)):
            ii = p["imageinfo"][0]; m = ii["extmetadata"]; lic = (m.get("LicenseShortName", {}).get("value") or "")
            if not re.match(r"(CC0|Public domain|CC BY( |-)?\d)", lic) or "SA" in lic or not re.search(r"\.(jpe?g|png)$", p["title"], re.I) or ii["width"] < 800: continue
            key = re.sub(r"[^A-Za-z0-9]+", "_", p["title"][5:-4])[:70]
            if key in idx: continue
            fn = os.path.join(DIR, "raw", key + ".jpg")
            open(fn, "wb").write(get(ii["thumburl"])); time.sleep(2)
            idx[key] = {"title": p["title"], "licence": lic, "author": re.sub(r"<[^>]+>", "", m.get("Artist", {}).get("value", "") or "").strip()[:120], "page": ii["descriptionurl"], "query": term, "file": "raw/" + key + ".jpg", "use": ""}
            n += 1
            if n >= mx: break
        print(f"{term}: {n} new"); json.dump(idx, open(IDX, "w"), indent=1, ensure_ascii=False); time.sleep(6)
main()
