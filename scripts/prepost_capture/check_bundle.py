#!/usr/bin/env python3
"""Bundle checks for pre/post capture answer-sheet bundles (P3 spec, capture schema 1, "Bundle checks").

  /usr/bin/python3 -I scripts/prepost_capture/check_bundle.py data/pre_post_assessments/<unit_id>/capture/<paper_id> \
      [--booklet <approved booklet.docx> --guide <approved Teacher Guide.docx>]

Checks every <stage>/<form_version>/ bundle under the paper folder, then the PRE/POST pairing:
  files + SHA256SUMS; schema (Draft 2020-12, verbatim from the spec) for key.json and layout.json; shared identity;
  contiguous page indices and page_count; geometry (inside page and 10 mm safe margin, QR and crop sizes, 3 mm clear
  zone round each registration square, no overlap among measured regions, bubble spacing >= 7 mm across and 6 mm down,
  choice groups on page 1 in y 132..268, W2 crop on page 2 at [25,137,160,120]); key (unique ids, option order and
  membership, distractor codes from the Teacher Guide, allowed marks and maxima, component sums, item sum = key
  max_points = Teacher Guide total); layout/key binding (one group per choice item in key order, one region per
  component, each item once); the PDF itself rendered at 300 dpi (registration squares, every bubble outline found at
  its stored centre with a 4 mm diameter, written-region and identity-crop outlines, empty second-QR zone, form QR
  decoded on every page with quiet zone and module size); PDF page text (stage, tuple, page number, instruction,
  item and option labels beside their bubbles and outside the circles); fixtures (both QR types decoded on every page,
  pages paired by booklet code, bubbles read back and compared with expected-results.json, synthetic IDs carry a
  valid Damm check digit (assessment_id.py)); pair ids across stages.
Exit 0 = no FAIL.
"""
import glob, hashlib, json, math, os, re, subprocess, sys, tempfile
from html import unescape

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import qr, sources
from assessment_id import is_valid_assessment_id
from PIL import Image
import jsonschema

DPI = 300
PXMM = DPI / 25.4
PT2MM = 25.4 / 72
TOL = 0.35  # mm, position tolerance between layout.json and the rendered PDF
INSTR = "Write your four-digit assessment ID. Fill one bubble in each column, including any leading zero."
SUPPORTED = [["A", "B", "C", "D"], ["A", "B", "C"], ["T", "F"], ["AGREE", "DISAGREE"], ["ALWAYS", "SOMETIMES", "NEVER"]]
PRINTED = {"T": "True", "F": "False", "ALWAYS": "Always", "SOMETIMES": "Sometimes", "NEVER": "Never", "AGREE": "Agree", "DISAGREE": "Disagree"}


class Report:
    def __init__(self):
        self.rows = []

    def check(self, ok, scope, what, detail=""):
        self.rows.append(("PASS" if ok else "FAIL", scope, what, detail))
        return ok

    def info(self, scope, what, detail=""):
        self.rows.append(("INFO", scope, what, detail))

    def print(self):
        for st, sc, w, d in self.rows:
            if st != "PASS" or "-v" in sys.argv:
                print(f"{st:4} [{sc}] {w}" + (f": {d}" if d else ""))
        n = {s: sum(r[0] == s for r in self.rows) for s in ("PASS", "FAIL", "INFO")}
        print(f"\nRESULT: {n['FAIL']} FAIL, {n['PASS']} PASS, {n['INFO']} INFO")
        return n["FAIL"]


# ------------------------------------------------------------------ geometry helpers
def inter(a, b):
    return a[0] < b[0] + b[2] and b[0] < a[0] + a[2] and a[1] < b[1] + b[3] and b[1] < a[1] + a[3]


def inside(r, x0, y0, x1, y1):
    return r[0] >= x0 and r[1] >= y0 and r[0] + r[2] <= x1 and r[1] + r[3] <= y1


def render(pdf, tmp, tag):
    subprocess.run(["pdftoppm", "-r", str(DPI), "-gray", "-png", pdf, os.path.join(tmp, tag)], check=True)
    files = sorted(glob.glob(os.path.join(tmp, tag + "-*.png")), key=lambda p: int(re.findall(r"-(\d+)\.png$", p)[0]))
    return [Image.open(f).convert("L") for f in files]


def words(pdf):
    out = subprocess.run(["pdftotext", "-bbox", pdf, "-"], check=True, capture_output=True, text=True).stdout
    pages = []
    for pg in re.findall(r"<page [^>]*>(.*?)</page>", out, re.S):
        ws = []
        for x0, y0, x1, y1, t in re.findall(r'xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">([^<]*)<', pg):
            ws.append(dict(t=unescape(t), x0=float(x0) * PT2MM, y0=float(y0) * PT2MM, x1=float(x1) * PT2MM, y1=float(y1) * PT2MM))
        pages.append(ws)
    return pages


def page_text(ws):
    return " ".join(w["t"] for w in ws)


def px(img, x, y):
    return img.getpixel((int(round(x * PXMM)), int(round(y * PXMM))))


def dark_frac(img, rect):
    x, y, w, h = rect
    box = tuple(int(round(v * PXMM)) for v in (x, y, x + w, y + h))
    hist = img.crop(box).histogram()
    tot = sum(hist)
    return sum(hist[:128]) / tot if tot else 0


def centroid_dark(img, rect):
    x, y, w, h = rect
    x0, y0, x1, y1 = (int(round(v * PXMM)) for v in (x, y, x + w, y + h))
    reg = img.crop((x0, y0, x1, y1)); p = reg.load()
    sx = sy = n = 0
    for j in range(reg.size[1]):
        for i in range(reg.size[0]):
            if p[i, j] < 128:
                sx += i; sy += j; n += 1
    if not n:
        return None
    return ((x0 + sx / n) / PXMM, (y0 + sy / n) / PXMM)


def ring(img, cx, cy):
    """For a bubble outline: fraction of 72 rays that cross a dark pixel at r 1.6..2.4 mm, the measured
    horizontal and vertical outer diameters, and the outline centre."""
    hits = 0
    for k in range(72):
        a = 2 * math.pi * k / 72
        if any(px(img, cx + r * math.cos(a), cy + r * math.sin(a)) < 128 for r in [1.6 + 0.05 * i for i in range(17)]):
            hits += 1
    def edge(dx, dy):
        far = None
        for i in range(0, 60):
            r = 1.0 + 0.025 * i
            if px(img, cx + dx * r, cy + dy * r) < 128:
                far = r
        return far
    l, r_, t, b = edge(-1, 0), edge(1, 0), edge(0, -1), edge(0, 1)
    if None in (l, r_, t, b):
        return hits / 72, None, None
    return hits / 72, (l + r_, t + b), (cx + (r_ - l) / 2, cy + (b - t) / 2)


def fill_level(img, cx, cy, r=1.2):
    vals = []
    for i in range(-6, 7):
        for j in range(-6, 7):
            if (i * i + j * j) * (r / 6) ** 2 <= r * r:
                vals.append(px(img, cx + i * r / 6, cy + j * r / 6))
    return 1 - sum(vals) / len(vals) / 255


# ------------------------------------------------------------------ the checks
def check_bundle(bdir, R, schema, guide, booklet, tmp):
    sc = os.path.relpath(bdir, os.path.dirname(os.path.dirname(os.path.dirname(bdir))))
    files = ["answer-sheet.pdf", "answer-sheet.docx", "key.json", "layout.json", "SHA256SUMS"]
    for f in files:
        R.check(os.path.isfile(os.path.join(bdir, f)), sc, f"deliverable {f} present")
    sums = {}
    for line in open(os.path.join(bdir, "SHA256SUMS")):
        m = re.match(r"^([0-9a-f]{64})  (\S+)$", line.rstrip("\n"))
        R.check(bool(m), sc, "SHA256SUMS line in sha256sum format", line.strip())
        if m:
            sums[m.group(2)] = m.group(1)
    R.check(sorted(sums) == sorted(files[:4]), sc, "SHA256SUMS lists exactly the four deliverables", str(sorted(sums)))
    for f, h in sums.items():
        with open(os.path.join(bdir, f), "rb") as fh:
            R.check(hashlib.sha256(fh.read()).hexdigest() == h, sc, f"hash matches for {f}")

    key = json.load(open(os.path.join(bdir, "key.json"), encoding="utf-8"))
    lay = json.load(open(os.path.join(bdir, "layout.json"), encoding="utf-8"))
    for name, doc, sub in (("key.json", key, "key"), ("layout.json", lay, "layout")):
        errs = sorted(jsonschema.Draft202012Validator(schema).iter_errors(doc), key=str)
        R.check(not errs, sc, f"{name} valid against the spec schema", "; ".join(e.message[:160] for e in errs[:3]))
        sub_schema = dict(schema); sub_schema.pop("oneOf"); sub_schema["$ref"] = f"#/$defs/{sub}"
        errs = list(jsonschema.Draft202012Validator(sub_schema).iter_errors(doc))
        R.check(not errs, sc, f"{name} valid as the '{sub}' root subtype", "; ".join(e.message[:160] for e in errs[:3]))
    for k in ("schema_version", "unit_id", "paper_id", "stage", "form_version"):
        R.check(key[k] == lay[k], sc, f"key/layout share {k}", f"{key[k]} / {lay[k]}")
    parts = bdir.rstrip("/").split(os.sep)
    R.check(parts[-1] == str(key["form_version"]) and parts[-2] == key["stage"] and parts[-3] == key["paper_id"]
            and parts[-4] == "capture" and parts[-5] == key["unit_id"], sc, "folder is <unit_id>/capture/<paper_id>/<stage>/<form_version>")

    # ---- key
    items = key["items"]
    ids = [it["item_id"] for it in items]
    R.check(len(ids) == len(set(ids)), sc, "item ids unique")
    codes_ok = set(guide["codes"])
    for it in items:
        s = f"{sc}:{it['item_id']}"
        if it["kind"] == "single_choice":
            R.check(it["option_ids"] in SUPPORTED, s, "option order is a supported set", str(it["option_ids"]))
            R.check(it["correct_option_id"] in it["option_ids"], s, "correct option is a member")
            mo = [m["option_id"] for m in it["misconceptions"]]
            R.check(all(o in it["option_ids"] and o != it["correct_option_id"] for o in mo) and len(mo) == len(set(mo)),
                    s, "distractor mappings: wrong options only, once each")
            R.check(all(m["code"] in codes_ok for m in it["misconceptions"]), s, "distractor codes are Teacher Guide codes")
            R.check(it["blank_points"] == 0 and it["multiple_points"] == 0 and it["max_points"] == 1, s,
                    "1 point; blank and multiple score 0 (Teacher Guide: one point per line circled correctly)")
        else:
            cids = [c["component_id"] for c in it["components"]]
            R.check(len(cids) == len(set(cids)), s, "component ids unique in item")
            for c in it["components"]:
                R.check(0 in c["allowed_points"] and c["max_points"] == max(c["allowed_points"]), s,
                        f"component {c['component_id']}: allowed marks include 0 and the stated maximum")
            R.check(sum(c["max_points"] for c in it["components"]) == it["max_points"], s, "components sum to the item maximum")
    R.check(sum(it["max_points"] for it in items) == key["max_points"] == guide["total_points"], sc,
            "item maxima sum = key max_points = Teacher Guide total", f"{sum(it['max_points'] for it in items)} / {key['max_points']} / {guide['total_points']}")
    # against the approved Teacher Guide answer key and booklet labels
    bk_codes = [b["code"] for b in booklet["items"]]
    for it in items:
        s = f"{sc}:{it['item_id']}"
        parent = it["parent_item_id"] or it["item_id"]
        R.check(parent in bk_codes and it["printed_label"].split()[0] == parent, s, "printed label is the booklet item label", it["printed_label"])
        lets = re.findall(r"(?:^|[\s(,])([a-d])\)", guide["outcomes"][parent]["outcome"])
        objs = [it["primary_objective_id"]] + it["secondary_objective_ids"]
        R.check(sorted(o[-1] for o in objs) == sorted(lets) and len(objs) == len(set(objs)), s,
                "objectives are the Teacher Guide outcome letters for the item", f"{objs} vs {lets}")
        g = guide["key"].get(parent)
        if it["kind"] == "single_choice" and g:
            if it["option_ids"] == ["A", "B", "C", "D"]:
                ok = g["correct"].split()[0] == it["correct_option_id"]
                wrong = dict(p.split(": ") for p in g["wrong"].split("   "))
                ok2 = {m["option_id"]: m["code"] for m in it["misconceptions"]} == wrong
            elif it["option_ids"] == ["T", "F"]:
                sub = it["item_id"].split("-")[1]
                ok = dict(zip(*[iter(g["correct"].split())] * 2))[sub] == it["correct_option_id"]
                ok2 = dict(p.split(": ") for p in g["wrong"].split("   "))[sub] == it["misconceptions"][0]["code"]
            else:
                ok = g["correct"].upper() == it["correct_option_id"]
                w, c = g["wrong"].split(": ")
                ok2 = sorted(m["option_id"] for m in it["misconceptions"]) == sorted(x.upper() for x in w.split(" or ")) \
                    and {m["code"] for m in it["misconceptions"]} == {c}
            R.check(ok, s, "correct option matches the Teacher Guide answer key")
            R.check(ok2, s, "distractor codes match the Teacher Guide answer key")
        if it["kind"] == "teacher_rubric":
            R.check([c["descriptor"] for c in it["components"]] == guide["w2_rubric"] and it["max_points"] == guide["w2_points"], s,
                    "rubric components are the Teacher Guide W2 rubric lines, in order")
    for b in booklet["items"]:
        n_scored = len(b["sublines"]) or 1
        R.check(sum((it["parent_item_id"] or it["item_id"]) == b["code"] for it in items) == n_scored, sc,
                f"booklet item {b['code']} has {n_scored} scored part(s) in the key")
    pair = [it["pair_item_id"] for it in items if it["pair_item_id"]]
    R.check(len(pair) == len(set(pair)), sc, "each non-null pair_item_id once in this stage")
    csid = key["comparison_scale_id"]
    if csid is None:
        R.info(sc, "comparison_scale_id", "null (until comparability is approved)")
    else:
        exp_id = f"cs-{key['unit_id'].rsplit('-', 1)[-1]}-{ {'essential': 'ess', 'core': 'core'}.get(key['paper_id'], key['paper_id']) }" \
                 f"-f{key['form_version']}-k{key['key_revision']}"
        R.check(csid == exp_id, sc, "comparison_scale_id follows the scheme cs-<unit hex>-<paper key>-f<form>-k<key revision>",
                f"{csid} (expected {exp_id})")

    # ---- layout geometry and binding
    R.check([p["page_index"] for p in lay["pages"]] == list(range(1, lay["page_count"] + 1)), sc,
            "page indices contiguous from 1 and equal to page_count", str(lay["page_count"]))
    R.check(lay["page_count"] == 2, sc, "prototype has two pages")
    by = {it["item_id"]: it for it in items}
    seen_items = []
    bub_r = lay["bubble_diameter_mm"] / 2
    for p in lay["pages"]:
        ps = f"{sc}:p{p['page_index']}"
        measured = []
        for c in p["registration_centres_mm"]:
            measured.append(("registration+3mm", [c[0] - 5.5, c[1] - 5.5, 11, 11]))
        measured.append(("form QR", p["form_qr_mm"]))
        measured.append(("booklet QR", p["booklet_qr_mm"]))
        bq = p["booklet_qr_mm"]
        measured.append(("booklet code text", [bq[0] - 5, bq[1] + bq[3], bq[2] + 10, 6]))
        for k, r in p["identity_crops"].items():
            measured.append((k, r))
        for x in p["id_grid"]["column_x_mm"]:
            for y in p["id_grid"]["digit_y_mm"]:
                measured.append(("id bubble", [x - bub_r, y - bub_r, 2 * bub_r, 2 * bub_r]))
        cents = []
        for g in p["choice_groups"]:
            it = by.get(g["item_id"])
            R.check(it is not None and it["kind"] == "single_choice", ps, f"choice group {g['item_id']} is a choice item in the key")
            if it:
                R.check([b["option_id"] for b in g["bubbles"]] == it["option_ids"], ps, f"{g['item_id']}: one bubble per option, in key order")
            seen_items.append(g["item_id"])
            for b in g["bubbles"]:
                x, y = b["centre_mm"]
                measured.append((f"bubble {g['item_id']}.{b['option_id']}", [x - bub_r, y - bub_r, 2 * bub_r, 2 * bub_r]))
                cents.append((x, y, g["item_id"]))
                R.check(132 <= y - bub_r and y + bub_r <= 268 and p["page_index"] == 1, ps,
                        f"{g['item_id']}.{b['option_id']} inside the page-1 choice band y 132..268")
        all_c = cents + [(x, y, "ID") for x in p["id_grid"]["column_x_mm"] for y in p["id_grid"]["digit_y_mm"]]
        bad = [(a, b) for i, a in enumerate(all_c) for b in all_c[i + 1:]
               if abs(a[1] - b[1]) < 6 and abs(a[0] - b[0]) < 7]
        R.check(not bad, ps, "bubble centres >= 7 mm apart across a row and >= 6 mm between rows", str(bad[:3]))
        for wr in p["written_regions"]:
            it = by.get(wr["item_id"])
            R.check(it is not None and it["kind"] == "teacher_rubric", ps, f"written region {wr['item_id']} is a rubric item")
            if it:
                R.check(sorted(wr["component_ids"]) == sorted(c["component_id"] for c in it["components"]), ps,
                        f"{wr['item_id']}: the crop lists every component once")
            R.check(wr["rect_mm"] == [25, 137, 160, 120] and p["page_index"] == 2, ps, "W2 crop on page 2 at [25,137,160,120]")
            seen_items.append(wr["item_id"])
            measured.append((f"written {wr['item_id']}", wr["rect_mm"]))
        for nm, r in measured:
            R.check(inside(r, 10 if not nm.startswith("registration") else 9.5, 10 if not nm.startswith("registration") else 9.5,
                           200.5 if nm.startswith("registration") else 200, 287.5 if nm.startswith("registration") else 287),
                    ps, f"{nm} inside the page and the 10 mm safe margin", str(r))
        ov = [(a[0], b[0]) for i, a in enumerate(measured) for b in measured[i + 1:] if inter(a[1], b[1])]
        R.check(not ov, ps, "no overlap among measured regions (registration clear zones, QRs, crops, bubbles)", str(ov[:4]))
        fq, bq = p["form_qr_mm"], p["booklet_qr_mm"]
        R.check(fq[2] == fq[3] == 28 and bq[2] == bq[3] == 30, ps, "QR rectangles have the specified size")
    R.check(sorted(seen_items) == sorted(ids) and len(seen_items) == len(set(seen_items)), sc,
            "every scored item appears exactly once across pages")

    # ---- the PDF itself
    pdf = os.path.join(bdir, "answer-sheet.pdf")
    imgs = render(pdf, tmp, "sheet_" + key["stage"])
    wps = words(pdf)
    R.check(len(imgs) == lay["page_count"] == len(wps), sc, "PDF page count = page_count", str(len(imgs)))
    R.check(all(abs(im.size[0] / PXMM - 210) < 0.5 and abs(im.size[1] / PXMM - 297) < 0.5 for im in imgs), sc, "PDF pages are A4 210 x 297 mm")
    worst = 0.0
    for p, img, ws in zip(lay["pages"], imgs, wps):
        ps = f"{sc}:pdf p{p['page_index']}"
        pi, st = p["page_index"], key["stage"]
        for c in p["registration_centres_mm"]:
            sq = [c[0] - 2.5, c[1] - 2.5, 5, 5]
            inner = [c[0] - 2.1, c[1] - 2.1, 4.2, 4.2]
            cen = centroid_dark(img, [c[0] - 3, c[1] - 3, 6, 6])
            d = math.dist(cen, c) if cen else 99
            worst = max(worst, d)
            clear = [[c[0] - 5.5, c[1] - 5.5, 11, 2.7], [c[0] - 5.5, c[1] + 2.8, 11, 2.7], [c[0] - 5.5, c[1] - 2.8, 2.7, 5.6], [c[0] + 2.8, c[1] - 2.8, 2.7, 5.6]]
            R.check(dark_frac(img, inner) > 0.98 and d < TOL and all(dark_frac(img, r) < 0.001 for r in clear), ps,
                    f"registration square at {c}: solid, centred, 3 mm clear", f"offset {d:.2f} mm")
            # size: dark run across the centre
            row = [px(img, c[0] - 4 + i / PXMM, c[1]) < 128 for i in range(int(8 * PXMM))]
            R.check(abs(sum(row) / PXMM - 5) < 0.3, ps, f"registration square at {c} is 5 mm", f"{sum(row)/PXMM:.2f} mm")
        # form QR
        fq = p["form_qr_mm"]
        box = tuple(int(round(v * PXMM)) for v in (fq[0], fq[1], fq[0] + fq[2], fq[1] + fq[3]))
        want = f"ARES1|{key['unit_id']}|{key['paper_id']}|{st}|{key['form_version']}|{pi}|{lay['page_count']}"
        try:
            d = qr.decode_region(img, box)
            R.check(d["text"] == want, ps, "form QR decodes to the page's template tuple", d["text"])
            q = d["quiet_px"]
            mods = min(q.values()) / d["module_px"]
            # built with exactly 4 modules; anti-aliased edges at 300 dpi read up to ~0.25 module short
            R.check(mods >= 3.75, ps, "form QR quiet zone 4 modules inside the rectangle (measured, -0.25 module rendering tolerance)", f"{mods:.2f} modules")
            R.check(d["module_px"] / PXMM >= 0.5, ps, "form QR module >= 0.5 mm", f"{d['module_px']/PXMM:.2f} mm, version {d['version']}, EC {d['ec']}")
        except qr.QRDecodeError as e:
            R.check(False, ps, "form QR decodes", str(e))
        # second-QR zone and the code line under it are empty in the base PDF
        bq = p["booklet_qr_mm"]
        R.check(dark_frac(img, bq) == 0 and dark_frac(img, [bq[0] - 5, bq[1] + bq[3], bq[2] + 10, 6]) == 0, ps,
                "second-QR zone and the space under it are empty")
        # bubbles
        bubs = [(x, y, "ID") for x in p["id_grid"]["column_x_mm"] for y in p["id_grid"]["digit_y_mm"]]
        bubs += [(b["centre_mm"][0], b["centre_mm"][1], g["item_id"] + "." + b["option_id"]) for g in p["choice_groups"] for b in g["bubbles"]]
        bad = []
        for x, y, nm in bubs:
            frac, diam, cen = ring(img, x, y)
            if diam is None or frac < 0.97 or abs(diam[0] - 4) > 0.35 or abs(diam[1] - 4) > 0.35 or fill_level(img, x, y) > 0.05:
                bad.append((nm, x, y, frac, diam))
                continue
            worst = max(worst, math.dist(cen, (x, y)))
            if math.dist(cen, (x, y)) > TOL:
                bad.append((nm, x, y, "off", cen))
        R.check(not bad, ps, f"all {len(bubs)} bubbles drawn as empty 4 mm circles at their stored centres", str(bad[:3]))
        # crops drawn where stored
        for nm, r in list(p["identity_crops"].items()) + [(f"written {w['item_id']}", w["rect_mm"]) for w in p["written_regions"]]:
            x, y, w, h = r
            edges = [(x, y + h / 2), (x + w, y + h / 2), (x + w / 2, y), (x + w / 2, y + h)]
            ok = all(min(px(img, ex + dx / 20, ey + dy / 20) for dx in range(-6, 7) for dy in range(-6, 7)) < 160 for ex, ey in edges)
            R.check(ok, ps, f"{nm} box outline printed at {r}")
        # text
        txt = page_text(ws)
        big = [w for w in ws if w["t"] == st and w["y1"] - w["y0"] >= 6]
        R.check(bool(big), ps, f"stage {st} printed in large letters", f"{len(big)} found")
        R.check(f"{key['unit_id']} / {key['paper_id']} / {st} / v{key['form_version']} / {pi} of {lay['page_count']}" in txt, ps, "tuple printed in the header")
        R.check(f"Page {pi} of {lay['page_count']}" in txt and "Indices" in txt and "Essential Mathematics" in txt, ps, "unit/paper label and page number printed")
        R.check(INSTR in txt and "Name" in txt and "Class" in txt, ps, "ID instruction and Name/Class labels printed")
        meas = [[x - 2.2, y - 2.2, 4.4, 4.4] for x, y, _ in bubs]
        meas += [[c[0] - 5.5, c[1] - 5.5, 11, 11] for c in p["registration_centres_mm"]] + [p["form_qr_mm"], p["booklet_qr_mm"]]
        meas += [w["rect_mm"] for w in p["written_regions"]]
        intr = [w["t"] for w in ws if any(inter([w["x0"], w["y0"], w["x1"] - w["x0"], w["y1"] - w["y0"]], m) for m in meas)]
        R.check(not intr, ps, "no printed text inside a bubble, QR zone, registration clear zone or written region", str(intr[:5]))
        for g in p["choice_groups"]:
            it = by[g["item_id"]]
            y = g["bubbles"][0]["centre_mm"][1]
            rw = [w for w in ws if abs((w["y0"] + w["y1"]) / 2 - y) < 2.5]
            label_words = it["printed_label"].split()
            left = [w["t"] for w in sorted(rw, key=lambda w: w["x0"]) if w["x1"] < g["bubbles"][0]["centre_mm"][0] - 2]
            R.check(left[:len(label_words)] == label_words, ps, f"{g['item_id']}: printed label '{it['printed_label']}' at the row start", str(left[:3]))
            for b in g["bubbles"]:
                lab = PRINTED.get(b["option_id"], b["option_id"])
                near = [w for w in rw if w["t"] == lab and 0 < b["centre_mm"][0] - 2 - w["x1"] < 3]
                R.check(len(near) == 1, ps, f"{g['item_id']}.{b['option_id']}: label '{lab}' just left of its circle, outside it")
        for wr in p["written_regions"]:
            above = [w["t"] for w in ws if w["y1"] <= wr["rect_mm"][1] and w["y0"] > wr["rect_mm"][1] - 18]
            R.check(above[:1] == [by[wr["item_id"]]["printed_label"]], ps, f"{wr['item_id']} label printed above its box")
            wl = [l for l in booklet["paras"] if l.startswith("W2  ")][0]
            R.check(" ".join(wl.split()) in " ".join(above), ps, "W2 wording copied from the booklet")
    R.info(sc, "largest offset between layout.json and the rendered PDF", f"{worst:.3f} mm (tolerance {TOL} mm)")
    return key, lay


def check_fixtures(bdir, key, lay, R, tmp):
    sc = os.path.relpath(bdir, os.path.dirname(os.path.dirname(os.path.dirname(bdir)))) + ":fixtures"
    fx = os.path.join(bdir, "fixtures")
    for f in ("blank-set.pdf", "marked-set.pdf", "expected-results.json", "expected-results.csv", "booklet-codes.json"):
        R.check(os.path.isfile(os.path.join(fx, f)), sc, f"{f} present")
    exp = json.load(open(os.path.join(fx, "expected-results.json"), encoding="utf-8"))
    reg = json.load(open(os.path.join(fx, "booklet-codes.json")))
    R.check(exp["synthetic"] is True, sc, "expected results marked synthetic")
    notes = " ".join(f["note"] for f in exp["fixtures"]).lower()
    states = {e["state"] for f in exp["fixtures"] for e in f["choice_responses"].values()}
    R.check(any(f["identity"]["written_id"].startswith("0") for f in exp["fixtures"]) and {"blank", "multiple"} <= states
            and any(f["form_stage"] != f["sitting_stage"] for f in exp["fixtures"]), sc,
            "fixtures include leading-zero, blank, multiple and wrong-stage examples", notes[:200])
    for f in exp["fixtures"]:
        sid = f["identity"]["written_id"]
        R.check(is_valid_assessment_id(sid) and f["identity"]["id_bubbles"] == list(sid), sc,
                f"{f['fixture_id']} synthetic ID {sid} has a valid Damm check digit and matches its ID bubbles")
        R.check(f["identity"]["name"].startswith("Synthetic"), sc, f"{f['fixture_id']} name is synthetic")
    by = {it["item_id"]: it for it in key["items"]}
    pages_by_idx = {p["page_index"]: p for p in lay["pages"]}
    for setname in ("blank-set.pdf", "marked-set.pdf"):
        imgs = render(os.path.join(fx, setname), tmp, "fx_" + key["stage"] + setname[:5])
        R.check(len(imgs) % 2 == 0, sc, f"{setname}: whole two-page booklets", str(len(imgs)))
        codes_seen = []
        for k, img in enumerate(imgs, 1):
            p = pages_by_idx[2 - k % 2]
            fq, bq = p["form_qr_mm"], p["booklet_qr_mm"]
            try:
                f_txt = qr.decode_region(img, tuple(int(round(v * PXMM)) for v in (fq[0], fq[1], fq[0] + fq[2], fq[1] + fq[3])))["text"]
                b_txt = qr.decode_region(img, tuple(int(round(v * PXMM)) for v in (bq[0], bq[1], bq[0] + bq[2], bq[1] + bq[3])))["text"]
            except qr.QRDecodeError as e:
                R.check(False, sc, f"{setname} page {k}: both QR codes decode", str(e)); continue
            m = re.fullmatch(r"ARESB1\|([0-9A-F]{24})", b_txt)
            R.check(bool(m), sc, f"{setname} page {k}: booklet QR is ARESB1|<24 uppercase hex>", b_txt)
            codes_seen.append((k, f_txt, m.group(1) if m else None))
        for i in range(0, len(codes_seen) - 1, 2):
            a, b = codes_seen[i], codes_seen[i + 1]
            fa, fb = a[1].split("|"), b[1].split("|")
            R.check(a[2] == b[2] and fa[3] == fb[3] and {fa[5], fb[5]} == {"1", "2"}, sc,
                    f"{setname} pages {a[0]}+{b[0]}: same booklet code and stage, two distinct page indices")
        allc = [c for _, _, c in codes_seen]
        R.check(len(set(allc)) * 2 == len(allc), sc, f"{setname}: booklet codes unique per booklet")
        R.check(set(allc) <= {r["booklet_code"] for r in reg["codes"]}, sc, f"{setname}: every booklet code is in the issuance record")
        if setname == "blank-set.pdf":
            blank_marks = [k for k, img in enumerate(imgs, 1) for x in pages_by_idx[2 - k % 2]["id_grid"]["column_x_mm"]
                           for y in pages_by_idx[2 - k % 2]["id_grid"]["digit_y_mm"] if fill_level(img, x, y) > 0.05]
            R.check(not blank_marks, sc, "blank set has no filled bubbles")
            continue
        # read the marked set back and compare with the expected results
        for f in exp["fixtures"]:
            fs = f"{sc}:{f['fixture_id']}"
            for pg in f["pages"]:
                k = pg["pdf_page"]
                got = next(c for c in codes_seen if c[0] == k)
                R.check(got[1] == pg["form_qr"] and "ARESB1|" + got[2] == pg["booklet_qr"], fs, f"page {k}: decoded QRs match the expected sheet")
                img = imgs[k - 1]
                p = pages_by_idx[pg["page_index"]]
                digits = []
                for x in p["id_grid"]["column_x_mm"]:
                    filled = [r for r, y in enumerate(p["id_grid"]["digit_y_mm"]) if fill_level(img, x, y) > 0.5]
                    digits.append("".join(map(str, filled)))
                R.check(digits == f["identity"]["id_bubbles"], fs, f"page {k}: ID bubbles read back as expected", "".join(digits))
                if pg["page_index"] == 1:
                    diffs = []
                    for g in p["choice_groups"]:
                        sel = [b["option_id"] for b in g["bubbles"] if fill_level(img, *b["centre_mm"]) > 0.5]
                        e = f["choice_responses"][g["item_id"]]
                        state = "blank" if not sel else "multiple" if len(sel) > 1 else "selected"
                        if sel != e["selected"] or state != e["state"]:
                            diffs.append((g["item_id"], sel, e["selected"]))
                        if state == "selected":
                            pts = by[g["item_id"]]["max_points"] if sel[0] == by[g["item_id"]]["correct_option_id"] else 0
                            if pts != e["auto_points"]:
                                diffs.append((g["item_id"], "points", pts, e["auto_points"]))
                    R.check(not diffs, fs, "choice bubbles read back and scored as expected", str(diffs[:3]))
            if f["form_stage"] == f["sitting_stage"]:
                tot = sum(e["points_after_policy"] for e in f["choice_responses"].values()) + sum(f["w2_component_scores"].values())
                R.check(tot == f["total_points_after_review"], fs, "expected total = choice points after policy + W2 components", str(tot))
            else:
                R.check(f["total_points_after_review"] is None and "QUARANTINE" in f["disposition"], fs, "wrong-stage booklet is quarantined, not scored")


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("-")]
    paper_dir = os.path.abspath(args[0])
    root = os.path.abspath(os.path.join(HERE, "..", ".."))
    opt = dict(zip(sys.argv[1::1], sys.argv[2::1]))
    src = os.path.join(root, "data/pre_post_assessments/Essential_Mathematics_Indices_v3")
    bk_path = opt.get("--booklet", os.path.join(src, "Essential_Mathematics_Indices_PrePost_Essential_QuestionBooklet_v3.docx"))
    tg_path = opt.get("--guide", os.path.join(src, "Essential_Mathematics_Indices_PrePost_TeacherGuide_v3.docx"))
    schema = json.load(open(os.path.join(HERE, "capture_schema_v1.json")))
    schema.pop("$comment", None)
    guide, booklet = sources.teacher_guide(tg_path), sources.booklet(bk_path)
    R = Report()
    keys = {}
    with tempfile.TemporaryDirectory(prefix="capture_check_") as tmp:
        for bdir in sorted(glob.glob(os.path.join(paper_dir, "*", "*"))):
            if not os.path.isdir(bdir):
                continue
            key, lay = check_bundle(bdir, R, schema, guide, booklet, tmp)
            keys[(key["stage"], key["form_version"])] = key
            check_fixtures(bdir, key, lay, R, tmp)
    # pairing across stages (same form_version)
    for (st, fv), k in keys.items():
        if st != "PRE" or ("POST", fv) not in keys:
            continue
        k2 = keys[("POST", fv)]
        a = {it["pair_item_id"]: it for it in k["items"] if it["pair_item_id"]}
        b = {it["pair_item_id"]: it for it in k2["items"] if it["pair_item_id"]}
        R.check(set(a) == set(b), "pairing", f"v{fv}: every pair_item_id appears once in PRE and once in POST")
        strip = lambda it: {x: y for x, y in it.items() if x not in ()}
        same = [p for p in a if p in b and strip(a[p]) == strip(b[p])]
        R.check(len(same) == len(a), "pairing", f"v{fv}: paired items have identical scoring (kind, options, key, points, rubric)", f"{len(same)}/{len(a)}")
        R.check(k["max_points"] == k2["max_points"] and k["comparison_scale_id"] == k2["comparison_scale_id"], "pairing",
                f"v{fv}: same paper maximum and comparison scale in both stages")
    sys.exit(1 if R.print() else 0)


if __name__ == "__main__":
    main()
