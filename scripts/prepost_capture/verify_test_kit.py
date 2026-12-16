#!/usr/bin/env python3
"""Independent check of P3's test kit (data/p3_test_kit_2026-12). SYNTHETIC TEST DATA only.

Does not import build_test_kit.py. It recomputes everything from the bundle's key.json and the files on disk:
  1. roster: every learner ID passes the Damm check (assessment_id.py = P3's reference table); the bad-check-digit
     test ID fails it; the not-on-roster test ID passes it but is on no roster row; IDs unique.
  2. scores: each booklet's item points, choice points, W2 points, total and percent from key.json and the resolved
     responses; accepted results per learner/sitting from the identity and stage rules; pairs; class sums and means.
  3. PDFs: every sheet renders at A4; both QR codes decode on every page and match the expected page list in file
     order; ID bubbles read back; every choice group reads back as its expected machine state (firm / faint / partial
     / blank / double measured by bubble darkness); W2 text on page 2 matches the sample; "SYNTHETIC TEST DATA" on
     every page; print batches have the right page counts.
  4. booklet codes unique and not reused from the bundle fixtures; bundle key.json SHA-256 as recorded.
Exit 1 on any FAIL.
  /usr/bin/python3 -I scripts/prepost_capture/verify_test_kit.py
"""
import glob, hashlib, json, os, re, subprocess, sys, tempfile, shutil, csv
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import qr
from assessment_id import is_valid_assessment_id
from PIL import Image

ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
KIT = os.path.join(ROOT, "data", "p3_test_kit_2026-12")
DPI = 300
PXMM = DPI / 25.4
FAILS, PASSES = [], 0


def check(ok, what, detail=""):
    global PASSES
    if ok:
        PASSES += 1
    else:
        FAILS.append(f"{what} {detail}")
        print("FAIL", what, detail)


def rnd(fr, dp):
    return float(round(fr, dp))


def darkness(img, cx, cy, r=1.6):
    """Mean darkness (0 white .. 1 black) of the disc of radius r mm inside a bubble (its outline is at r ~2 mm)."""
    p = img.load(); vals = []
    n = 12
    for i in range(-n, n + 1):
        for j in range(-n, n + 1):
            dx, dy = i * r / n, j * r / n
            if dx * dx + dy * dy <= r * r:
                vals.append(p[int(round((cx + dx) * PXMM)), int(round((cy + dy) * PXMM))])
    return 1 - sum(vals) / len(vals) / 255


def band(v):
    return "empty" if v < 0.10 else "firm" if v > 0.60 else "light"


def main():
    exp = json.load(open(os.path.join(KIT, "expected_results.json"), encoding="utf-8"))
    ros = json.load(open(os.path.join(KIT, "roster.json"), encoding="utf-8"))
    total_max = exp["max_points"]
    check(exp.get("synthetic") is True and ros.get("synthetic") is True, "expected_results and roster flagged synthetic")

    # ---------------- 1. roster
    ids = [l["assessment_id"] for l in ros["learners"]]
    check(len(ros["learners"]) == 16 and len(set(ids)) == 16, "16 learners, unique IDs")
    for l in ros["learners"]:
        check(is_valid_assessment_id(l["assessment_id"]), "roster ID Damm check", l["assessment_id"])
        check(l["display_name"].startswith("Synthetic "), "roster name obviously synthetic", l["display_name"])
    for arm, cid in (("presentation", "SYN-10P"), ("control", "SYN-10C")):
        check(sum(1 for l in ros["learners"] if l["arm"] == arm and l["class_id"] == cid) == 8, f"8 learners in {cid}")
    roles = sorted(s["role"] for s in ros["staff"])
    check(roles == ["admin", "coach", "coach"], "2 coaches + 1 admin", str(roles))
    check(sorted(c for s in ros["staff"] if s["role"] == "coach" for c in s["classes"]) == ["SYN-10C", "SYN-10P"], "one coach per class")
    inv = {v["kind"]: v["test_id"] for v in ros["invalid_test_ids"]}
    check(not is_valid_assessment_id(inv["bad_check_digit"]), "bad-check-digit test ID fails the Damm check", inv["bad_check_digit"])
    check(is_valid_assessment_id(inv["not_on_roster"]) and inv["not_on_roster"] not in ids, "not-on-roster test ID: valid check, not on roster",
          inv["not_on_roster"])
    with open(os.path.join(KIT, "roster.csv"), encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    check(all(r["synthetic"] == "SYNTHETIC" for r in rows), "every roster.csv row marked SYNTHETIC")
    check(sorted(r["assessment_id"] for r in rows if r["record_type"] == "learner") == sorted(ids), "roster.csv = roster.json learners")

    # ---------------- 2. scores
    keys = {}
    for st in ("PRE", "POST"):
        kp = os.path.join(ROOT, exp["bundle"]["path"], st, "1", "key.json")
        check(hashlib.sha256(open(kp, "rb").read()).hexdigest() == exp["bundle"]["key_sha256"][st], f"{st} key.json SHA-256 as recorded")
        keys[st] = json.load(open(kp, encoding="utf-8"))
        check(keys[st]["key_revision"] == exp["key_revision"], f"{st} key_revision", str(keys[st]["key_revision"]))
        check(keys[st]["comparison_scale_id"] == exp.get("comparison_scale_id"), f"{st} comparison_scale_id as recorded",
              str(keys[st]["comparison_scale_id"]))
    lk2id = {l["learner_key"]: l["assessment_id"] for l in ros["learners"]}
    accepted = {}
    for b in exp["booklets"]:
        tag = f"{b['sitting_stage']} {b['truth_learner_key']} {b['case']}"
        key = keys[b["sitting_stage"]]
        items = {it["item_id"]: it for it in key["items"]}
        cp = 0
        for iid, it in items.items():
            if it["kind"] != "single_choice":
                continue
            r = b["resolved"][iid]
            if r["state"] == "blank":
                p = it["blank_points"]
            elif r["state"] == "multiple":
                p = it["multiple_points"]; check(len(r["selected"]) >= 2, tag + " multiple has 2+ marks", iid)
            else:
                check(len(r["selected"]) == 1 and r["selected"][0] in it["option_ids"], tag + " one valid option", iid)
                p = it["max_points"] if r["selected"][0] == it["correct_option_id"] else 0
            check(p == r["points"], tag + " item points", iid)
            cp += p
        comps = next(it for it in key["items"] if it["kind"] == "teacher_rubric")["components"]
        w2 = 0
        for c in comps:
            v = b["w2_component_scores"][c["component_id"]]
            check(v in c["allowed_points"], tag + " W2 component allowed", c["component_id"])
            w2 += v
        check(cp == b["choice_points"] and w2 == b["w2_points"], tag + " choice/W2 points", f"{cp}/{w2}")
        # acceptance rules, independently
        idw = b["identity"]["id_written"]
        wrong_stage = b["form_stage"] != b["sitting_stage"]
        not_on_roster = is_valid_assessment_id(idw) and idw not in ids
        quarantine = wrong_stage or not_on_roster
        if quarantine:
            check(b["total"] is None and b["assigned_learner_key"] is None, tag + " quarantined: no total")
        else:
            who = b["truth_learner_key"]
            if is_valid_assessment_id(idw):
                check(lk2id[who] == idw, tag + " valid ID belongs to the learner")
            else:
                check(any(e["code"] == "ID_CHECK_DIGIT_INVALID" for e in b["exceptions"]), tag + " bad ID raises its exception")
            t = cp + w2
            check(b["total"] == t and b["assigned_learner_key"] == who, tag + " total", f"{b['total']} vs {t}")
            check(b["percent"] == rnd(Fraction(t * 100, total_max), 2), tag + " percent")
            check((who, b["sitting_stage"]) not in accepted, tag + " one accepted result per learner and sitting")
            accepted[(who, b["sitting_stage"])] = t
        check(wrong_stage == any(e["code"] == "WRONG_STAGE" for e in b["exceptions"]), tag + " WRONG_STAGE flagged iff stages differ")
    for r in exp["results"]:
        a = accepted.get((r["learner_key"], r["sitting_stage"]))
        check((r["status"] == "accepted") == (a is not None) and r["total"] == a, f"result {r['learner_key']} {r['sitting_stage']}")
    sums = {}
    for p in exp["pairs"]:
        pre, post = accepted.get((p["learner_key"], "PRE")), accepted.get((p["learner_key"], "POST"))
        if pre is not None and post is not None:
            check(p["paired"] and p["change_points"] == post - pre and p["change_pct_points"] == rnd(Fraction((post - pre) * 100, total_max), 2),
                  f"pair {p['learner_key']}")
            s = sums.setdefault(p["arm"], [0, 0, 0])
            s[0] += 1; s[1] += pre; s[2] += post
        else:
            check(not p["paired"] and p["change_points"] is None, f"unpaired {p['learner_key']}")
    for arm, (n, spre, spost) in sums.items():
        c = exp["classes"][arm]
        check((c["n_paired"], c["sum_pre_paired"], c["sum_post_paired"], c["sum_change_points"]) == (n, spre, spost, spost - spre),
              f"class {arm} sums", str((n, spre, spost)))
        check(c["mean_change_points"] == rnd(Fraction(spost - spre, n), 4) and
              c["mean_change_pct_points"] == rnd(Fraction((spost - spre) * 100, n * total_max), 4) and
              c["mean_pre_paired"] == rnd(Fraction(spre, n), 4) and c["mean_post_paired"] == rnd(Fraction(spost, n), 4),
              f"class {arm} means")
    pm = Fraction(sums["presentation"][2] - sums["presentation"][1], sums["presentation"][0]) - \
        Fraction(sums["control"][2] - sums["control"][1], sums["control"][0])
    check(exp["classes"]["presentation_minus_control_mean_change_points"] == rnd(pm, 4), "presentation - control mean change")

    # ---------------- 4. booklet codes
    codes = [b["booklet_code"] for b in exp["booklets"]]
    bundle_codes = set()
    for st in ("PRE", "POST"):
        bundle_codes |= {r["booklet_code"] for r in json.load(open(os.path.join(ROOT, exp["bundle"]["path"], st, "1", "fixtures",
                                                                                    "booklet-codes.json")))["codes"]}
    check(len(set(codes)) == len(codes) and not (set(codes) & bundle_codes) and all(re.fullmatch(r"[0-9A-F]{24}", c) for c in codes),
          "booklet codes: 24 hex, unique, not reused from the bundle")
    iss = json.load(open(os.path.join(KIT, "booklet-codes.json")))["codes"]
    check(sorted(r["booklet_code"] for r in iss) == sorted(codes), "issuance record = booklets")

    # ---------------- 3. PDFs
    tmp = tempfile.mkdtemp(prefix="kitv_")
    layout = {st: json.load(open(os.path.join(ROOT, exp["bundle"]["path"], st, "1", "layout.json"))) for st in ("PRE", "POST")}
    from html import unescape
    measured = {"firm": [], "light": [], "empty": []}
    files_seen = set()
    try:
        for b in exp["booklets"]:
            tag = f"{b['sitting_stage']} {b['truth_learner_key']} {b['case']}"
            lay = layout[b["form_stage"]]
            pg_by = {p["page_index"]: p for p in lay["pages"]}
            for f in b["files"]:
                path = os.path.join(KIT, f["file"]); files_seen.add(f["file"])
                info = subprocess.run(["pdfinfo", path], capture_output=True, text=True, check=True).stdout
                npg = int(re.search(r"Pages:\s+(\d+)", info).group(1))
                check(npg == len(f["pages"]), tag + " page count", f"{f['file']} {npg}")
                wh = re.search(r"Page size:\s+([\d.]+) x ([\d.]+) pts", info)
                check(abs(float(wh.group(1)) - 595.28) < 0.5 and abs(float(wh.group(2)) - 841.89) < 0.5, tag + " A4 page size", f["file"])
                text = subprocess.run(["pdftotext", "-layout", path, "-"], capture_output=True, text=True, check=True).stdout.split("\f")
                stem = os.path.join(tmp, re.sub(r"\W", "_", f["file"]))
                subprocess.run(["pdftoppm", "-r", str(DPI), "-gray", "-png", path, stem], check=True)
                imgs = sorted(glob.glob(stem + "-*.png"), key=lambda p: int(re.findall(r"-(\d+)\.png$", p)[0]))
                for k, (ip, ep) in enumerate(zip(imgs, f["pages"])):
                    img = Image.open(ip).convert("L")
                    check(text[k].count("SYNTHETIC TEST DATA") >= 2, tag + " SYNTHETIC TEST DATA twice on page", f"{f['file']} p{k + 1}")
                    p = pg_by[ep["page_index"]]
                    fq, bq = p["form_qr_mm"], p["booklet_qr_mm"]
                    try:
                        ft = qr.decode_region(img, tuple(int(round(v * PXMM)) for v in (fq[0], fq[1], fq[0] + fq[2], fq[1] + fq[3])))["text"]
                        bt = qr.decode_region(img, tuple(int(round(v * PXMM)) for v in (bq[0], bq[1], bq[0] + bq[2], bq[1] + bq[3])))["text"]
                    except qr.QRDecodeError as e:
                        check(False, tag + " QR decode", f"{f['file']} p{k + 1} {e}"); continue
                    check(ft == ep["form_qr"] and bt == ep["booklet_qr"] == "ARESB1|" + b["booklet_code"], tag + " QRs match expected page",
                          f"{f['file']} p{k + 1} {ft}")
                    check(ft.split("|")[3] == b["form_stage"] and ft.split("|")[5] == str(ep["page_index"]), tag + " form QR stage/page")
                    digits = []
                    for x in p["id_grid"]["column_x_mm"]:
                        digits.append("".join(str(r) for r, y in enumerate(p["id_grid"]["digit_y_mm"]) if band(darkness(img, x, y)) == "firm"))
                    check(digits == b["identity"]["id_bubbles"], tag + " ID bubbles", "".join(digits))
                    if ep["page_index"] == 1:
                        for g in p["choice_groups"]:
                            m = b["machine_read"][g["item_id"]]
                            got = {bu["option_id"]: band(darkness(img, *bu["centre_mm"])) for bu in g["bubbles"]}
                            for bu in g["bubbles"]:
                                measured[got[bu["option_id"]]].append(round(darkness(img, *bu["centre_mm"]), 3))
                            firm = [o for o, v in got.items() if v == "firm"]
                            light = [o for o, v in got.items() if v == "light"]
                            if m["state"] == "blank":
                                ok = not firm and not light
                            elif m["state"] == "multiple":
                                ok = len(firm) >= 2 and firm == m["selected"] and not light
                            elif m["state"] == "selected":
                                ok = len(firm) == 1 and firm == m["selected"] and not light
                            else:   # faint (selected_or_review) / partial (review): one light mark, nothing firm
                                ok = not firm and light == m["selected"]
                            check(ok, tag + " choice read-back", f"{g['item_id']} {got} expected {m['state']} {m['selected']}")
                    else:
                        flat = " ".join(text[k].split())
                        check(all(" ".join(l.split()) in flat for l in b["w2_lines"]), tag + " W2 text on page 2 = sample",
                              b["w2_sample"])
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    on_disk = {os.path.relpath(p, KIT) for p in glob.glob(os.path.join(KIT, "sheets", "*.pdf"))}
    check(on_disk == files_seen, "every sheet file is described in expected_results and vice versa",
          str(on_disk ^ files_seen))
    for st in ("PRE", "POST"):
        for arm in ("P", "C"):
            n = sum(len(b["files"][0]["pages"]) for b in exp["booklets"] if b["sitting_stage"] == st and b["batch_class"] == arm)
            info = subprocess.run(["pdfinfo", os.path.join(KIT, "print", f"{st}_batch_class-{arm}.pdf")], capture_output=True, text=True).stdout
            check(int(re.search(r"Pages:\s+(\d+)", info).group(1)) == n, f"print batch {st} {arm} page count", str(n))
    print("measured bubble darkness  firm: min %.3f | light: %s | empty: max %.3f" % (
        min(measured["firm"]), sorted(set(measured["light"])), max(measured["empty"])))
    print(f"\nRESULT: {len(FAILS)} FAIL, {PASSES} PASS")
    sys.exit(1 if FAILS else 0)


if __name__ == "__main__":
    main()
