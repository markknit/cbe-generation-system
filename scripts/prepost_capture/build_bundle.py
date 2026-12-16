#!/usr/bin/env python3
"""Build the PRE and POST scannable answer-sheet bundles for ONE pre/post set (prototype),
following P3's frozen spec docs/PREPOST_ANSWER_SHEET_SPEC.md (markknit/ares_audit @ 9b4e9e0, capture schema 1).

Prototype unit: essmath_1_2 Indices (Essential Mathematics), ARES-U-C1DF7840, paper "essential".
Items, option labels, keys, distractor codes, points and the W2 rubric are read from the APPROVED booklet and
Teacher Guide .docx (data/pre_post_assessments/Essential_Mathematics_Indices_v3/); nothing is typed in here
except layout geometry, objective-id naming and the synthetic fixtures.

Writes, per stage, data/pre_post_assessments/<unit_id>/capture/<paper_id>/<stage>/<form_version>/:
  answer-sheet.docx (editable source)  answer-sheet.pdf (LibreOffice export)  key.json  layout.json  SHA256SUMS
  fixtures/blank-set.pdf  fixtures/marked-set.pdf  fixtures/expected-results.{json,csv}  fixtures/booklet-codes.json

Run from the repo root with the SYSTEM python (it has reportlab's QR encoder; the venv does not):
  /usr/bin/python3 -I scripts/prepost_capture/build_bundle.py [--replace-unissued | --fixtures-only | --key-only]
--key-only rewrites only key.json (e.g. comparison_scale_id from APPROVED_SCALES) and SHA256SUMS of existing bundles,
and refuses if the items read from the sources differ from the existing key.
An existing bundle is never overwritten unless --replace-unissued is given (only while nothing is issued).
--fixtures-only rewrites only fixtures/marked-set.pdf and fixtures/expected-results.{json,csv} of existing bundles,
reusing each fixture's booklet code from fixtures/booklet-codes.json; the answer sheet, key, layout, SHA256SUMS,
blank set and issuance record are not touched.
Synthetic assessment IDs carry a Damm check digit (assessment_id.py, P3 reference ares_audit 654466da).
"""
import csv, hashlib, json, os, secrets, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import sources, qr
from assessment_id import is_valid_assessment_id
from docx_shapes import Doc
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import attribution_ooxml  # Level 3 footer from config/attribution.yaml (2026-12-16)

ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
SRC = os.path.join(ROOT, "data/pre_post_assessments/Essential_Mathematics_Indices_v3")
BOOKLET = os.path.join(SRC, "Essential_Mathematics_Indices_PrePost_Essential_QuestionBooklet_v3.docx")
GUIDE = os.path.join(SRC, "Essential_Mathematics_Indices_PrePost_TeacherGuide_v3.docx")

UNIT_ID = "ARES-U-C1DF7840"     # permanent unit ID (contract R2) of module essmath_1_2
PAPER_ID = "essential"          # the set's only paper (the engine's paper key is "ess", its name "Essential")
FORM_VERSION = 1
KEY_REVISION = 2                # re-lettered 2026-12-15 (P0 brief 20261214T035603Z-P1); 1 = Teacher Guide v3 as committed in 6c7b605a / 0a46dc5a
PAPER_KEY = "ess"               # the pre/post engine's short paper key for PAPER_ID (engine papers: "core", "ess")

# comparison_scale_id (key.json). A shared, reviewed scale ID declares that paper-level scores of the stages carrying it
# may be compared; it stays null until comparability is approved. Scheme (P1, 2026-12-16; the capture spec and CONTRACT
# define none):  cs-<unit hex>-<paper key>-f<form_version>-k<key_revision>, e.g. cs-C1DF7840-ess-f1-k2.
# Same ID on PRE and POST of one form_version only when they are the SAME items, options, keys and points (check_bundle
# checks that). key_revision is part of the ID: a re-keyed form needs a new approval, and results scored under
# different revisions are never compared (rescore both under the newer one first).
APPROVED_SCALES = {
    # (form_version, key_revision): approval record
    (1, 2): "Mark 2026-12-15 (P1 report 20261215T195715Z-P1 recommendation), P0 brief 20261216T065048Z-P1",
}


def comparison_scale_id(unit_id, paper_key, form_version, key_revision):
    return f"cs-{unit_id.rsplit('-', 1)[-1]}-{paper_key}-f{form_version}-k{key_revision}"


def approved_scale_id():
    if (FORM_VERSION, KEY_REVISION) not in APPROVED_SCALES:
        return None
    sid = comparison_scale_id(UNIT_ID, PAPER_KEY, FORM_VERSION, KEY_REVISION)
    assert len(sid) <= 24, sid      # capture schema $defs/id: ^[A-Za-z0-9][A-Za-z0-9_-]{0,23}$
    return sid
TITLE = "Indices · Essential Mathematics · Answer sheet"
SUBTITLE = "Grade 10 Essential Mathematics · Sub-Strand 1.2 Indices"
OBJ = "KICD-EM-1-2-"            # + outcome letter a..d (KICD Sub-Strand 1.2 outcomes, as in the Teacher Guide map)
CAPTURE = os.path.join(ROOT, "data/pre_post_assessments", UNIT_ID, "capture", PAPER_ID)

# T1 is one booklet question with four separately scored lines. The guide's outcome cell for T1 is
# "a), b), c)" for the whole set; the Build Log coverage table puts T1 iv under a) and T1 under b).
T1_PRIMARY = {"i": "b", "ii": "b", "iii": "b", "iv": "a"}

# ------------------------------------------------------------------ geometry (mm, page top-left origin)
REG = [[15, 15], [195, 15], [195, 282], [15, 282]]
FORM_QR = [162, 23, 28, 28]
BOOKLET_QR = [158, 60, 30, 30]
ID_X = [22, 30, 38, 46]
ID_Y = [62 + 6 * k for k in range(10)]
NAME_MM = [24, 36, 80, 8]
CLASS_MM = [110, 36, 44, 8]
WRITTEN_ID_MM = [18.5, 49, 31, 8]      # four 7.75 mm boxes centred on the ID columns
W2_RECT = [25, 137, 160, 120]
BUBBLE_D = 4
ROW0, PITCH = 138, 7                   # choice rows on page 1 (y 132..268)
X_ABCD = [52, 64, 76, 88]
X_TF = [64, 88]
X_ASN = [64, 96, 124]
SAFE = 10

ASN_IDS = ["ALWAYS", "SOMETIMES", "NEVER"]
ASN_LABEL = {"ALWAYS": "Always", "SOMETIMES": "Sometimes", "NEVER": "Never"}


def obj_letters(s):
    import re
    # outcome letters only: "a)", "b), c)", "(b)"; not the "d)" that ends a word such as "thousand)"
    return re.findall(r"(?:^|[\s(,])([a-d])\)", s)


# ------------------------------------------------------------------ key from the approved documents
def build_items():
    tg = sources.teacher_guide(GUIDE)
    bk = sources.booklet(BOOKLET)
    assert tg["total_points"] == 21 and tg["w2_points"] == 3 and tg["lines"] == 18, tg["total_points"]
    assert len(tg["w2_rubric"]) == 3, tg["w2_rubric"]
    approved = set(tg["codes"])
    items, rows = [], []          # rows: (item_id, label, kind, option_ids, section)
    for b in bk["items"]:
        code = b["code"]
        k = tg["key"][code]
        letters = obj_letters(tg["outcomes"][code]["outcome"])
        prim, sec = OBJ + letters[0], [OBJ + c for c in letters[1:]]
        common = dict(pair_item_id=None, primary_objective_id=prim, secondary_objective_ids=sec)
        if code == "W2":
            comps = []
            for cid, line in zip(["mistake", "reason", "check"], tg["w2_rubric"]):
                pts = int(line.split(" point")[0])
                comps.append(dict(component_id=cid, descriptor=line, allowed_points=list(range(pts + 1)), max_points=pts))
            items.append(dict(item_id="W2", parent_item_id=None, printed_label="W2", **common, max_points=tg["w2_points"],
                              kind="teacher_rubric", components=comps))
            continue
        if b["options"]:                        # A-D multiple choice
            opts = list(b["options"])
            assert opts == ["A", "B", "C", "D"], (code, opts)
            correct = k["correct"].split()[0]
            mis = []
            for part in k["wrong"].split("   "):
                o, c = part.split(": ")
                assert c in approved and o != correct
                mis.append(dict(option_id=o, code=c))
            items.append(dict(item_id=code, parent_item_id=None, printed_label=code, **common, max_points=1, kind="single_choice",
                              option_ids=opts, correct_option_id=correct, blank_points=0, multiple_points=0, misconceptions=mis))
            rows.append((code, code, "abcd", opts, b["section"]))
        elif b["sublines"]:                     # True/False lines
            keys = dict(zip(*[iter(k["correct"].split())] * 2))
            wrong = dict(p.split(": ") for p in k["wrong"].split("   "))
            for n, _stmt in b["sublines"]:
                iid, corr = f"{code}-{n}", keys[n]
                p = T1_PRIMARY[n]
                assert wrong[n] in approved
                items.append(dict(item_id=iid, parent_item_id=code, printed_label=f"{code} {n}", pair_item_id=None,
                                  primary_objective_id=OBJ + p, secondary_objective_ids=[OBJ + c for c in letters if c != p],
                                  max_points=1, kind="single_choice", option_ids=["T", "F"], correct_option_id=corr,
                                  blank_points=0, multiple_points=0,
                                  misconceptions=[dict(option_id="F" if corr == "T" else "T", code=wrong[n])]))
                rows.append((iid, f"{code} {n}", "tf", ["T", "F"], b["section"] if n == "i" else None))
        else:                                   # Always / Sometimes / Never
            corr = k["correct"].upper()
            assert corr in ASN_IDS
            ws, c = k["wrong"].split(": ")
            wrong_opts = [w.upper() for w in ws.split(" or ")]
            assert c in approved and set(wrong_opts) == set(ASN_IDS) - {corr}
            items.append(dict(item_id=code, parent_item_id=None, printed_label=code, **common, max_points=1, kind="single_choice",
                              option_ids=ASN_IDS, correct_option_id=corr, blank_points=0, multiple_points=0,
                              misconceptions=[dict(option_id=o, code=c) for o in ASN_IDS if o in wrong_opts]))
            rows.append((code, code, "asn", ASN_IDS, b["section"]))
    # same questions PRE and POST: each scored part pairs with itself
    for it in items:
        it["pair_item_id"] = "pair-" + it["item_id"]
    total = sum(it["max_points"] for it in items)
    assert total == tg["total_points"], total
    w2_label = next(p for p in bk["paras"] if p.startswith("W2  "))
    return items, rows, total, w2_label, tg


# ------------------------------------------------------------------ layout
def choice_layout(rows):
    groups, y = [], ROW0
    for iid, label, kind, opts, section in rows:
        xs = {"abcd": X_ABCD, "tf": X_TF, "asn": X_ASN}[kind]
        groups.append(dict(item_id=iid, label=label, kind=kind, section=section, y=y,
                           bubbles=[dict(option_id=o, centre_mm=[x, y]) for o, x in zip(opts, xs)]))
        y += PITCH
    seen = set()
    for g in groups:                    # print each booklet section name once, at its first row
        if g["section"] in seen:
            g["section"] = None
        seen.add(g["section"])
    assert groups[-1]["y"] + BUBBLE_D / 2 <= 268 and groups[0]["y"] - BUBBLE_D / 2 >= 132
    return groups


def layout_json(stage, groups):
    pages = []
    for pi in (1, 2):
        pages.append(dict(
            page_index=pi, registration_centres_mm=REG, form_qr_mm=FORM_QR, booklet_qr_mm=BOOKLET_QR,
            id_grid=dict(column_x_mm=ID_X, digit_y_mm=ID_Y),
            identity_crops=dict(name_mm=NAME_MM, class_mm=CLASS_MM, written_id_mm=WRITTEN_ID_MM),
            choice_groups=[dict(item_id=g["item_id"], bubbles=g["bubbles"]) for g in groups] if pi == 1 else [],
            written_regions=[dict(item_id="W2", component_ids=["mistake", "reason", "check"], rect_mm=W2_RECT)] if pi == 2 else []))
    return dict(schema_version=1, unit_id=UNIT_ID, paper_id=PAPER_ID, stage=stage, form_version=FORM_VERSION,
                page_size_mm=[210, 297], registration_square_mm=5, bubble_diameter_mm=BUBBLE_D, page_count=2, pages=pages)


def form_payload(stage, pi):
    return f"ARES1|{UNIT_ID}|{PAPER_ID}|{stage}|{FORM_VERSION}|{pi}|2"


def tuple_text(stage, pi):
    return f"{UNIT_ID} / {PAPER_ID} / {stage} / v{FORM_VERSION} / {pi} of 2"


INSTR = "Write your four-digit assessment ID. Fill one bubble in each column, including any leading zero."


def draw_page(pg, stage, pi, groups, w2_label, tmp):
    for cx, cy in REG:
        pg.rect(cx - 2.5, cy - 2.5, 5, 5, fill="000000", line=None)
    png = os.path.join(tmp, f"form_{stage}_{pi}.png")
    qr.qr_png(form_payload(stage, pi), png, module_px=24)
    pg.image(*FORM_QR, png)
    # header
    pg.text(24, 10.5, 36, 12, stage, size=28, bold=True, valign="c")
    pg.text(62, 10.5, 96, 5.5, TITLE, size=10.5, bold=True)
    pg.text(62, 16.5, 96, 4.5, SUBTITLE + f" · Page {pi} of 2", size=8.5)
    pg.text(62, 21.5, 96, 4.5, tuple_text(stage, pi), size=8.5)
    # identity
    pg.text(NAME_MM[0], 32, 40, 3.8, "Name", size=8, bold=True)
    pg.rect(*NAME_MM, lw=0.75)
    pg.text(CLASS_MM[0], 32, 40, 3.8, "Class", size=8, bold=True)
    pg.rect(*CLASS_MM, lw=0.75)
    x0, y0, w, h = WRITTEN_ID_MM
    for k in range(4):
        pg.rect(x0 + k * w / 4, y0, w / 4, h, lw=0.75)
    pg.text(54, 48.5, 98, 9, INSTR, size=9, bold=True)
    for r, y in enumerate(ID_Y):
        pg.text(13.5, y - 2, 5, 4, str(r), size=8, align="right", valign="c")
        for x in ID_X:
            pg.ellipse(x, y, BUBBLE_D)
    # instructions and the example filled bubble (away from measured regions)
    pg.text(56, 64, 70, 4.5, "Fill like this:", size=9, valign="c")
    pg.ellipse(84, 66.25, BUBBLE_D, fill="000000")
    pg.text(56, 72, 96, 20, "Use a dark pencil or a black pen. Fill the circle completely.\n"
                            "Fill one bubble for each question. To change an answer, rub it out completely.\n"
                            "Do not write on the codes, the black squares or the empty box at the top right.",
            size=8.5)
    pg.text(40, 275.5, 130, 4.5, f"{TITLE} · {stage} · page {pi} of 2", size=7.5, align="center", color="333333")
    # Level 3 attribution footer (plain text: a machine-read sheet carries no hyperlinks), below the page line
    pg.text(20, 281, 170, 4, attribution_ooxml.load()["footer"], size=7, align="center", color="333333")
    if pi == 1:
        pg.text(24, 124.5, 160, 5, "Answers. Fill ONE bubble for each question.", size=10, bold=True)
        for g in groups:
            y = g["y"]
            pg.text(24, y - 2.5, 20, 5, g["label"], size=9.5, bold=True, valign="c")
            for b in g["bubbles"]:
                x = b["centre_mm"][0]
                lab = {"abcd": b["option_id"], "tf": {"T": "True", "F": "False"}.get(b["option_id"]), "asn": ASN_LABEL.get(b["option_id"])}[g["kind"]]
                lw = 4 if g["kind"] == "abcd" else 17
                pg.text(x - 3.2 - lw, y - 2, lw, 4, lab, size=9, align="right", valign="c")
                pg.ellipse(x, y, BUBBLE_D)
            if g["section"]:
                pg.text(136, y - 2.2, 52, 7, g["section"], size=7.5, italic=True, color="333333")
    else:
        code, rest = w2_label.split("  ", 1)
        pg.text(25, 121, 160, 14, [(code + "  ", dict(bold=True, size=10.5)), (rest, {})], size=9.5)
        pg.rect(*W2_RECT, lw=0.75)
        x, y, w, h = W2_RECT
        for ly in range(int(y) + 9, int(y + h) - 3, 9):
            pg.hline(x + 3, ly, w - 6, line="999999", lw=0.4)


def to_pdf(docx_path, outdir):
    prof = tempfile.mkdtemp(prefix="lo_profile_")
    try:
        subprocess.run(["soffice", f"-env:UserInstallation=file://{prof}", "--headless", "--convert-to", "pdf",
                        "--outdir", outdir, docx_path], check=True, capture_output=True, timeout=180)
    finally:
        shutil.rmtree(prof, ignore_errors=True)
    return os.path.join(outdir, os.path.splitext(os.path.basename(docx_path))[0] + ".pdf")


# ------------------------------------------------------------------ synthetic fixtures
NAMES = {1: "Synthetic Learner 01", 2: "Synthetic Learner 02", 3: "Synthetic Learner 03", 4: "Synthetic Learner 04"}
CLASS = "TEST 10X"
ORDER = ["N1", "N2", "P1", "P2", "P3", "P4", "P5", "T1-i", "T1-ii", "T1-iii", "T1-iv", "A1", "A2", "A3", "S1", "S2", "S3", "W1"]


def R(s):
    out = {}
    for iid, v in zip(ORDER, s.split()):
        out[iid] = None if v == "-" else (v.split("+") if "+" in v else v)
    return out


W2_FULL = ["Wanjiru added the indices: 4 + 2 = 6.", "(3⁴)² is two groups of 3⁴, so 4 + 4 = 8 threes.",
           "The indices multiply: 4 × 2 = 8, so 3⁸.", "Check: 81 × 81 = 6561 = 3⁸, but 3⁶ = 729."]
# fixture: (n, id, form_stage_or_None(same), responses, w2 lines, teacher W2 scores, note)
FIXTURES = {
    "PRE": [
        (1, "0427", None, R("A D A B B D A T T F F B C D ALWAYS SOMETIMES ALWAYS A"),
         ["I think Wanjiru is right, 4 + 2 = 6."], dict(mistake=0, reason=0, check=0), "leading-zero ID; explicit W2 zeros"),
        (2, "1368", None, R("C A B A - A B F F T F A C D SOMETIMES - NEVER B"),
         ["Wanjiru added 4 + 2."], dict(mistake=1, reason=0, check=0), "two blank groups (P3, S2)"),
        (3, "5223", None, R("C D B A A D B F T+F T F A+C C D SOMETIMES NEVER ALWAYS B"),
         W2_FULL[:3], dict(mistake=1, reason=1, check=0), "two multiple-mark groups (T1-ii, A1)"),
        (4, "0739", "POST", R("C D B A A D B F T T F A C D SOMETIMES NEVER ALWAYS B"),
         W2_FULL, dict(mistake=1, reason=1, check=1), "WRONG STAGE: POST form pages handed in at the PRE sitting"),
    ],
    "POST": [
        (1, "0427", None, R("C D B A A D B F T T F A C D SOMETIMES NEVER ALWAYS B"),
         W2_FULL, dict(mistake=1, reason=1, check=1), "leading-zero ID; all correct"),
        (2, "1368", None, R("C D B A A B B F T T F A C - SOMETIMES NEVER ALWAYS B"),
         W2_FULL[:2], dict(mistake=1, reason=1, check=0), "one blank group (A3)"),
        (3, "5223", None, R("C D B A+B A D B F T T T A C D ALWAYS NEVER ALWAYS B"),
         [], dict(mistake=0, reason=0, check=0), "one multiple-mark group (P2); empty W2 box scored 0"),
        (4, "0739", "PRE", R("C D B A A D B F T T F A C D SOMETIMES NEVER ALWAYS B"),
         W2_FULL[:1], dict(mistake=1, reason=0, check=0), "WRONG STAGE: PRE form pages handed in at the POST sitting"),
    ],
}


def new_booklet_code(used):
    while True:
        c = secrets.token_hex(12).upper()   # 96-bit random value
        if c not in used:
            used.add(c)
            return c


def overlay(pg, pi, booklet_code, tmp, fx=None, groups=None):
    png = os.path.join(tmp, f"bk_{booklet_code}.png")
    if not os.path.exists(png):
        qr.qr_png(f"ARESB1|{booklet_code}", png, module_px=24)
    pg.image(*BOOKLET_QR, png)
    pg.text(BOOKLET_QR[0] - 5, BOOKLET_QR[1] + BOOKLET_QR[3] + 1, BOOKLET_QR[2] + 10, 4, booklet_code, size=7,
            font="Liberation Mono", align="center")
    if not fx:
        return
    n, sid, _, resp, w2, _, _ = fx
    hand = dict(font="DejaVu Sans", italic=True, color="1A1A1A")
    pg.text(NAME_MM[0] + 2, NAME_MM[1], NAME_MM[2] - 4, NAME_MM[3], NAMES[n], size=11, valign="c", **hand)
    pg.text(CLASS_MM[0] + 2, CLASS_MM[1], CLASS_MM[2] - 4, CLASS_MM[3], CLASS, size=11, valign="c", **hand)
    x0, y0, w, h = WRITTEN_ID_MM
    for k, dch in enumerate(sid):
        pg.text(x0 + k * w / 4, y0, w / 4, h, dch, size=13, align="center", valign="c", **hand)
        pg.ellipse(ID_X[k], ID_Y[int(dch)], 3.4, fill="262626", line=None)
    if pi == 1:
        for g in groups:
            v = resp[g["item_id"]]
            for o in ([] if v is None else v if isinstance(v, list) else [v]):
                c = next(b["centre_mm"] for b in g["bubbles"] if b["option_id"] == o)
                pg.ellipse(c[0], c[1], 3.4, fill="262626", line=None)
    else:
        x, y, ww, hh = W2_RECT
        for k, line in enumerate(w2):
            pg.text(x + 4, y + 2 + 9 * k, ww - 8, 7, line, size=12, valign="b", **hand)


def score(key_items, resp, w2s):
    by = {it["item_id"]: it for it in key_items}
    per, total, review = {}, 0, []
    for iid in ORDER:
        it, v = by[iid], resp[iid]
        if v is None:
            per[iid] = dict(state="blank", selected=[], auto_points=None, points_after_policy=it["blank_points"])
            review.append(f"{iid}: blank (confirm, then {it['blank_points']} points)")
        elif isinstance(v, list):
            per[iid] = dict(state="multiple", selected=v, auto_points=None, points_after_policy=it["multiple_points"])
            review.append(f"{iid}: two marks {'+'.join(v)} (teacher review, then {it['multiple_points']} points)")
        else:
            p = it["max_points"] if v == it["correct_option_id"] else 0
            per[iid] = dict(state="selected", selected=[v], auto_points=p, points_after_policy=p)
        total += per[iid]["points_after_policy"]
    total += sum(w2s.values())
    return per, total, review


# ------------------------------------------------------------------ main
def sha(p):
    with open(p, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def write_key(out, key):
    with open(os.path.join(out, "key.json"), "w", encoding="utf-8") as f:
        json.dump(key, f, ensure_ascii=False, indent=1); f.write("\n")


def write_sums(out):
    with open(os.path.join(out, "SHA256SUMS"), "w") as f:
        for n in ("answer-sheet.pdf", "answer-sheet.docx", "key.json", "layout.json"):
            f.write(f"{sha(os.path.join(out, n))}  {n}\n")


def key_only(items, total):
    """Rewrite key.json and SHA256SUMS of the existing bundles only (metadata such as comparison_scale_id).
    Refuses if the items or maximum read from the approved documents differ from the existing key: a scoring change
    needs a new key_revision and a full rebuild. Answer sheet, layout and fixtures are not touched."""
    for stage in ("PRE", "POST"):
        out = os.path.join(CAPTURE, stage, str(FORM_VERSION))
        old = json.load(open(os.path.join(out, "key.json"), encoding="utf-8"))
        if old["items"] != items or old["max_points"] != total or old["key_revision"] != KEY_REVISION:
            sys.exit(f"REFUSED: {out}/key.json items/max_points/key_revision differ from the sources; full rebuild needed")
        sums = {l.split()[1]: l.split()[0] for l in open(os.path.join(out, "SHA256SUMS"))}
        key = dict(old, comparison_scale_id=approved_scale_id())
        write_key(out, key)
        write_sums(out)
        for n in ("answer-sheet.pdf", "answer-sheet.docx", "layout.json"):
            assert sha(os.path.join(out, n)) == sums[n], n
        print(f"key-only {out}: comparison_scale_id {old['comparison_scale_id']} -> {key['comparison_scale_id']}")


def main():
    replace = "--replace-unissued" in sys.argv
    fx_only = "--fixtures-only" in sys.argv
    items, rows, total, w2_label, tg = build_items()
    if "--key-only" in sys.argv:
        return key_only(items, total)
    groups = choice_layout(rows)
    used = set()
    for st in ("PRE", "POST"):
        f = os.path.join(CAPTURE, st, str(FORM_VERSION), "fixtures", "booklet-codes.json")
        if os.path.exists(f):
            used |= {r["booklet_code"] for r in json.load(open(f))["codes"]}
    for stage in ("PRE", "POST"):
        out = os.path.join(CAPTURE, stage, str(FORM_VERSION))
        if fx_only:
            if not os.path.isdir(out):
                sys.exit(f"REFUSED: --fixtures-only needs an existing bundle at {out}")
        elif os.path.exists(out):
            if not replace:
                sys.exit(f"REFUSED: {out} exists. Issued forms are never overwritten; use a new form_version, "
                         f"or --replace-unissued while the prototype is not issued.")
            shutil.rmtree(out)
    stage_items = {}
    for stage in ("PRE", "POST"):
        out = os.path.join(CAPTURE, stage, str(FORM_VERSION))
        fxd = os.path.join(out, "fixtures")
        tmp = tempfile.mkdtemp(prefix=f"capture_{stage}_")
        if fx_only:
            old = json.load(open(os.path.join(fxd, "booklet-codes.json")))["codes"]
            old_fx = {r["fixture"]: r for r in old if r["fixture"]}
            marked_set(stage, groups, w2_label, items, total, tmp, fxd, used,
                       reuse={k: v["booklet_code"] for k, v in old_fx.items()}, codes=None)
            shutil.rmtree(tmp, ignore_errors=True)
            print("rebuilt fixtures", fxd)
            continue
        os.makedirs(fxd)
        key = dict(schema_version=1, unit_id=UNIT_ID, paper_id=PAPER_ID, stage=stage, form_version=FORM_VERSION,
                   key_revision=KEY_REVISION, comparison_scale_id=approved_scale_id(), max_points=total, items=items)
        stage_items[stage] = items
        write_key(out, key)
        with open(os.path.join(out, "layout.json"), "w", encoding="utf-8") as f:
            json.dump(layout_json(stage, groups), f, ensure_ascii=False, indent=1); f.write("\n")
        d = Doc()
        for pi in (1, 2):
            draw_page(d.page(), stage, pi, groups, w2_label, tmp)
        d.save(os.path.join(out, "answer-sheet.docx"), title=f"{TITLE} ({stage})")
        pdf = to_pdf(os.path.join(out, "answer-sheet.docx"), tmp)
        shutil.copy(pdf, os.path.join(out, "answer-sheet.pdf"))
        write_sums(out)

        # blank printed set: two issued booklets, labels applied, nothing filled in
        codes = []
        d = Doc()
        for b in range(2):
            c = new_booklet_code(used)
            codes.append(dict(booklet_code=c, form_stage=stage, sitting_stage=stage, set="blank-set", fixture=None))
            for pi in (1, 2):
                pg = d.page(); draw_page(pg, stage, pi, groups, w2_label, tmp); overlay(pg, pi, c, tmp)
        d.save(os.path.join(tmp, "blank-set.docx"))
        shutil.copy(to_pdf(os.path.join(tmp, "blank-set.docx"), tmp), os.path.join(fxd, "blank-set.pdf"))

        marked_set(stage, groups, w2_label, items, total, tmp, fxd, used, reuse=None, codes=codes)
        with open(os.path.join(fxd, "booklet-codes.json"), "w", encoding="utf-8") as f:
            json.dump(dict(note="Issuance record for synthetic fixtures only (random 96-bit codes, checked unique across both stages).",
                           codes=codes), f, indent=1); f.write("\n")
        shutil.rmtree(tmp, ignore_errors=True)
        print("built", out)


def marked_set(stage, groups, w2_label, items, total, tmp, fxd, used, reuse, codes):
    """Marked synthetic set + expected results. reuse = {fixture_id: booklet_code} keeps existing codes."""
    d = Doc()
    expected, csv_rows, pdf_page = [], [], 0
    for fx in FIXTURES[stage]:
        n, sid, form_stage, resp, w2, w2s, note = fx
        assert is_valid_assessment_id(sid), sid
        fs = form_stage or stage
        if reuse is not None:
            c = reuse[f"FX-{stage}-{n:02d}"]
        else:
            c = new_booklet_code(used)
            codes.append(dict(booklet_code=c, form_stage=fs, sitting_stage=stage, set="marked-set", fixture=f"FX-{stage}-{n:02d}"))
        pages = []
        for pi in (1, 2):
            pg = d.page(); draw_page(pg, fs, pi, groups, w2_label, tmp); overlay(pg, pi, c, tmp, fx, groups)
            pdf_page += 1
            pages.append(dict(pdf_page=pdf_page, page_index=pi, form_qr=form_payload(fs, pi), booklet_qr=f"ARESB1|{c}"))
        per, tot, review = score(items, resp, w2s)
        wrong_stage = fs != stage
        expected.append(dict(
            fixture_id=f"FX-{stage}-{n:02d}", note=note, sitting_stage=stage, form_stage=fs, booklet_code=c, pages=pages,
            identity=dict(name=NAMES[n], class_name=CLASS, written_id=sid, id_bubbles=list(sid),
                          id_check="Damm check digit valid (sequence %s, check digit %s)" % (sid[:3], sid[3])),
            choice_responses=per, w2_component_scores=w2s,
            teacher_review=review, total_points_after_review=None if wrong_stage else tot, max_points=total,
            disposition=("QUARANTINE: form stage %s does not match the %s sitting; not scored for this sitting" % (fs, stage))
            if wrong_stage else ("PAIR pages 1+2 by booklet code and matching ID; teacher review needed" if review else
                                 "PAIR pages 1+2 by booklet code and matching ID; auto-scored choices, teacher scores W2")))
        for iid in ORDER:
            e = per[iid]
            csv_rows.append([f"FX-{stage}-{n:02d}", c, fs, sid, iid, e["state"], "+".join(e["selected"]),
                             "" if e["auto_points"] is None else e["auto_points"], e["points_after_policy"]])
        for cid, v in w2s.items():
            csv_rows.append([f"FX-{stage}-{n:02d}", c, fs, sid, f"W2.{cid}", "teacher_scored", "", "", v])
    d.save(os.path.join(tmp, "marked-set.docx"))
    shutil.copy(to_pdf(os.path.join(tmp, "marked-set.docx"), tmp), os.path.join(fxd, "marked-set.pdf"))
    with open(os.path.join(fxd, "expected-results.json"), "w", encoding="utf-8") as f:
        json.dump(dict(synthetic=True, note="All names, IDs, booklet codes and marks are synthetic. Scoring policy from key.json: "
                       "one point per correct line; blank and confirmed multiple = 0; W2 by component (teacher).",
                       unit_id=UNIT_ID, paper_id=PAPER_ID, sitting_stage=stage, form_version=FORM_VERSION,
                       marked_set="marked-set.pdf", fixtures=expected), f, ensure_ascii=False, indent=1); f.write("\n")
    with open(os.path.join(fxd, "expected-results.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["fixture_id", "booklet_code", "form_stage", "assessment_id", "item_or_component", "state", "selected",
                    "auto_points", "points_after_policy_or_teacher"])
        w.writerows(csv_rows)


if __name__ == "__main__":
    main()
