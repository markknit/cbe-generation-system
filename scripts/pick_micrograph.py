#!/usr/bin/env python3
"""Add one fetched micrograph to the deck library: pick_micrograph.py micro_<id> RAW_INDEX_KEY "alt text"
Writes data/micrographs/final/<id>.jpg (max 1280 px) and an entry in used.json (credit line from the index)."""
import json, os, sys
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
M = os.path.join(ROOT, "data", "micrographs")
mid, key, alt = sys.argv[1:4]
assert mid.startswith("micro_")
idx = json.load(open(os.path.join(M, "index.json")))[key]
lic = idx["licence"]
assert lic.startswith("CC0") or lic.lower().startswith("public") or lic.startswith("CC BY") and "SA" not in lic and "ND" not in lic and "NC" not in lic, lic
im = Image.open(os.path.join(M, idx["file"])).convert("RGB"); im.thumbnail((1280, 1280))
im.save(os.path.join(M, "final", mid + ".jpg"), quality=90)
used = json.load(open(os.path.join(M, "used.json")))
cc0 = lic.startswith("CC0") or lic.lower().startswith("public")
credit = f"{idx['author']}, {lic}, Wikimedia Commons" if not cc0 else f"{idx['author']}, {lic}"
used[mid] = {"w": im.width, "h": im.height, "alt": alt, "source": key, "licence": lic, "author": idx["author"], "page": idx["page"], "credit": credit}
json.dump(used, open(os.path.join(M, "used.json"), "w"), indent=1)
print(mid, im.size, credit)
