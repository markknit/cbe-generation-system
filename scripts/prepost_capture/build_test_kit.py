#!/usr/bin/env python3
"""Build P3's known-answer TEST KIT for the essmath_1_2 (Indices, Essential Mathematics) PRE/POST capture prototype.

SYNTHETIC TEST DATA ONLY. Every name, ID, class, account and mark here is made up.
P0 brief 20261215T195715Z-P1 (2026-12-15). Output: data/p3_test_kit_2026-12/.

The kit REFERENCES the frozen bundle (data/pre_post_assessments/ARES-U-C1DF7840/capture/essential/{PRE,POST}/1/);
it does not copy it. Filled sheets are drawn with the bundle's own page drawing (build_bundle.draw_page), so each
page is the real PRE or POST form, plus a "SYNTHETIC TEST DATA" line in the header gap and above the footer
(outside every measured region), a booklet QR/code, a name, class, written ID, ID bubbles, choice marks and W2 text.

Writes:
  roster.csv, roster.json                      1 school, 2 classes x 8 learners, 2 coaches, 1 admin, 2 invalid test IDs
  sheets/<STAGE>_<learner>_<case>.pdf          one file per handed-in booklet (2 pages unless the case says otherwise)
  print/<STAGE>_batch_class-<P|C>.pdf          the class's booklets in hand-in order (print + scan one batch per file)
  booklet-codes.json                           issuance record of the kit's synthetic booklet codes
  expected_results.json                        the answer: machine read, exceptions, resolved responses, scores, pairs
  w2_rubric_and_samples.{md,pdf}               the W2 rubric as the teacher uses it + the 6 sample answers, scored
Hand-written: README.md, FORM_COMPARABILITY.md.

Run from the repo root with the SYSTEM python (reportlab QR encoder):
  /usr/bin/python3 -I scripts/prepost_capture/build_test_kit.py [--replace]
Check with the independent verifier:
  /usr/bin/python3 -I scripts/prepost_capture/verify_test_kit.py
"""
import csv, hashlib, json, os, random, secrets, shutil, subprocess, sys, tempfile
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_bundle as bb
import qr
from assessment_id import make_assessment_id, is_valid_assessment_id
from docx_shapes import Doc

ROOT = bb.ROOT
KIT = os.path.join(ROOT, "data", "p3_test_kit_2026-12")
BUNDLE_REL = "data/pre_post_assessments/ARES-U-C1DF7840/capture/essential"
SYN = "SYNTHETIC TEST DATA"
SYN_LINE = SYN + " · not a real learner, class or school"

# ------------------------------------------------------------------ roster (synthetic)
SCHOOL = dict(school_name="SYNTHETIC TEST SCHOOL", school_prefix="SYN", facility_note="synthetic facility; P3 maps it to its test facility")
CLASSES = {
    "P": dict(class_id="SYN-10P", class_name="TEST 10P", arm="presentation", coach="syn_coach_p"),
    "C": dict(class_id="SYN-10C", class_name="TEST 10C", arm="control", coach="syn_coach_c"),
}
SEQS = {"P": ["012", "027", "103", "145", "230", "318", "402", "457"],
        "C": ["009", "064", "177", "251", "309", "386", "520", "611"]}
STAFF = [
    dict(username="syn_coach_p", display_name="Synthetic Coach P", role="coach", classes=["SYN-10P"]),
    dict(username="syn_coach_c", display_name="Synthetic Coach C", role="coach", classes=["SYN-10C"]),
    dict(username="syn_admin", display_name="Synthetic Admin", role="admin", classes=[]),
]


def roster():
    learners = []
    for arm in ("P", "C"):
        for i, s in enumerate(SEQS[arm], 1):
            lid = f"{arm}-{i:02d}"
            learners.append(dict(learner_key=lid, assessment_id=make_assessment_id(s), sequence=s,
                                 display_name=f"Synthetic Learner {arm}{i:02d}", class_id=CLASSES[arm]["class_id"],
                                 class_name=CLASSES[arm]["class_name"], arm=CLASSES[arm]["arm"]))
    p05 = next(l for l in learners if l["learner_key"] == "P-05")["assessment_id"]
    bad = p05[:3] + str((int(p05[3]) + 1) % 10)
    unknown = make_assessment_id("999")
    invalid = [
        dict(test_id=bad, kind="bad_check_digit", note=f"P-05's ID {p05} with the check digit changed; Damm check fails. "
             "Used on sheets/PRE_P-05_invalid-id-bad-check-digit.pdf."),
        dict(test_id=unknown, kind="not_on_roster", note="valid Damm check digit, but no learner has it. "
             "Used on sheets/POST_X-01_invalid-id-not-on-roster.pdf (a stray booklet in class C's POST batch)."),
    ]
    return learners, invalid


# ------------------------------------------------------------------ W2 samples (rubric components mistake / reason / check)
W2_SAMPLES = {
    "W2-A": dict(lines=["Wanjiru added the indices: 4 + 2 = 6.", "(3⁴)² is two groups of 3⁴, so 4 + 4 = 8 threes.",
                        "The indices multiply: 4 × 2 = 8, so 3⁸.", "Check: 81 × 81 = 6561 = 3⁸, but 3⁶ = 729."],
                 scores=dict(mistake=1, reason=1, check=1),
                 why=["mistake: names Wanjiru's error (added 4 + 2)", "reason: two groups of 3⁴ = 8 factors, indices multiply",
                      "check: 81 × 81 = 6561 = 3⁸ against 3⁶ = 729"]),
    "W2-B": dict(lines=["Wanjiru added the indices, 4 + 2 = 6.", "(3⁴)² means two groups of 3⁴, so 4 + 4 = 8 factors of 3.",
                        "So you multiply the indices: 4 × 2 = 8."],
                 scores=dict(mistake=1, reason=1, check=0),
                 why=["mistake: says Wanjiru added the indices", "reason: two groups of 3⁴ = 8 factors, so the indices multiply",
                      "check: none (no worked value and no written-out factors; restating the rule is not a check)"]),
    "W2-C": dict(lines=["Wanjiru added the powers 4 + 2."],
                 scores=dict(mistake=1, reason=0, check=0),
                 why=["mistake: says Wanjiru added the powers", "reason: none given", "check: none"]),
    "W2-D": dict(lines=["Otieno multiplied but you add the powers, so 3⁶.", "Check: 3⁴ × 3⁴ = 3×3×3×3×3×3×3×3, I count eight 3s."],
                 scores=dict(mistake=0, reason=0, check=1),
                 why=["mistake: blames Otieno, the right learner: 0", "reason: wrong rule (add): 0",
                      "check: writes out 3⁴ × 3⁴ and counts eight 3s (the descriptor's own example); the Teacher Guide says a learner who chose Wanjiru or "
                      "'Both' in W1 can still earn the check point"]),
    "W2-E": dict(lines=["I think Wanjiru is right, 4 + 2 = 6."],
                 scores=dict(mistake=0, reason=0, check=0),
                 why=["mistake: agrees with the error: 0", "reason: 0", "check: 0"]),
    "W2-F": dict(lines=["Wanjiru added 4 and 2.", "Check: 81 × 81 = 6561 and 3⁸ = 6561, so Otieno is right."],
                 scores=dict(mistake=1, reason=0, check=1),
                 why=["mistake: says Wanjiru added 4 and 2", "reason: no explanation of why the indices multiply: 0",
                      "check: 81 × 81 = 6561 = 3⁸"]),
    "EMPTY": dict(lines=[], scores=dict(mistake=0, reason=0, check=0),
                  why=["empty working box: the teacher enters an explicit 0 for each component (not left pending)"]),
}

# ------------------------------------------------------------------ booklets
# (sitting, learner, case, n_correct, w2, form_stage, mods, page_plan)
#   n_correct: number of the 18 choice lines answered correctly (before mods); "all"/"none" for 18/0
#   mods: {item_id: (kind, [options])} kind in blank | double | faint | partial ; the mod items' correctness is set by the mod
#   page_plan: "both" | "p1-only" | "p2-first"
B = [
    ("PRE", "P-01", "all-wrong", "none", "EMPTY", None, {}, "both"),
    ("PRE", "P-02", "mixed", 6, "W2-C", None, {}, "both"),
    ("PRE", "P-03", "blank-items", 7, "EMPTY", None, {"P3": ("blank", []), "S2": ("blank", [])}, "both"),
    ("PRE", "P-04", "double-mark", 8, "W2-D", None, {"A1": ("double", ["A", "C"])}, "both"),
    ("PRE", "P-05", "invalid-id-bad-check-digit", 5, "W2-E", None, {}, "both"),
    ("PRE", "P-06", "mixed", 9, "W2-C", None, {}, "both"),
    ("PRE", "P-07", "wrong-stage-POST-form", 6, "W2-C", "POST", {}, "both"),
    ("PRE", "P-08", "mixed", 4, "W2-E", None, {}, "both"),
    ("PRE", "C-01", "all-correct", "all", "W2-A", None, {}, "both"),
    ("PRE", "C-02", "mixed", 7, "W2-C", None, {}, "both"),
    ("PRE", "C-03", "partial-mark", 8, "W2-E", None, {"P1": ("partial", ["D"])}, "both"),
    ("PRE", "C-04", "mixed", 6, "EMPTY", None, {}, "both"),
    ("PRE", "C-05", "page-order-shuffled", 10, "W2-C", None, {}, "p2-first"),
    ("PRE", "C-06", "missing-page-2", 5, "W2-E", None, {}, "p1-only"),
    ("PRE", "C-07", "mixed", 12, "W2-B", None, {}, "both"),
    ("PRE", "C-08", "mixed", 9, "W2-F", None, {}, "both"),
    ("POST", "P-01", "all-correct", "all", "W2-A", None, {}, "both"),
    ("POST", "P-02", "mixed", 14, "W2-B", None, {}, "both"),
    ("POST", "P-03", "mixed", 15, "W2-F", None, {}, "both"),
    ("POST", "P-04", "faint-mark", 16, "W2-A", None, {"N1": ("faint", ["A"])}, "both"),
    ("POST", "P-05", "mixed", 13, "W2-B", None, {}, "both"),
    ("POST", "P-06", "missing-page-2", 15, "W2-A", None, {}, "p1-only"),
    ("POST", "P-07", "mixed", 12, "W2-F", None, {}, "both"),
    ("POST", "P-08", "page-order-shuffled", 13, "W2-B", None, {}, "p2-first"),
    ("POST", "C-01", "all-correct", "all", "W2-A", None, {}, "both"),
    ("POST", "C-02", "mixed", 9, "W2-C", None, {}, "both"),
    ("POST", "C-03", "blank-item", 9, "W2-D", None, {"W1": ("blank", [])}, "both"),
    ("POST", "C-04", "mixed", 8, "W2-C", None, {}, "both"),
    ("POST", "C-05", "double-mark", 10, "W2-B", None, {"T1-ii": ("double", ["T", "F"])}, "both"),
    ("POST", "C-06", "mixed", 7, "W2-C", None, {}, "both"),
    ("POST", "C-07", "all-wrong", "none", "EMPTY", None, {}, "both"),
    ("POST", "C-08", "mixed", 11, "W2-F", None, {}, "both"),
    ("POST", "X-01", "invalid-id-not-on-roster", 10, "W2-C", None, {}, "both"),
]
RESCAN = {("PRE", "C-06"), ("POST", "P-06")}      # page 2 supplied later as its own file

MARK = "262626"          # firm pencil/pen fill, as the bundle fixtures
FAINT = "B8B8B8"         # light, complete fill
CHOICE_ORDER = bb.ORDER


def responses(key_items, sitting, learner, n_correct, mods):
    """Intended responses: {item: {"marks": [(option, style)], "final": state/selected}}"""
    by = {it["item_id"]: it for it in key_items if it["kind"] == "single_choice"}
    rng = random.Random(f"kit-2026-12|{sitting}|{learner}")
    free = [i for i in CHOICE_ORDER if i not in mods]
    if n_correct == "all":
        corr = set(free)
    elif n_correct == "none":
        corr = set()
    else:
        k = n_correct - sum(1 for i, (kind, o) in mods.items() if kind in ("faint", "partial") and o[0] == by[i]["correct_option_id"])
        corr = set(rng.sample(free, k))
    out = {}
    for iid in CHOICE_ORDER:
        it = by[iid]
        if iid in mods:
            kind, opts = mods[iid]
            if kind == "blank":
                out[iid] = dict(marks=[], final_state="blank", final_selected=[])
            elif kind == "double":
                out[iid] = dict(marks=[(o, "firm") for o in opts], final_state="multiple", final_selected=list(opts))
            else:
                out[iid] = dict(marks=[(opts[0], kind)], final_state="selected", final_selected=[opts[0]])
            continue
        if iid in corr:
            o = it["correct_option_id"]
        else:
            o = rng.choice([x for x in it["option_ids"] if x != it["correct_option_id"]])
        out[iid] = dict(marks=[(o, "firm")], final_state="selected", final_selected=[o])
    return out


def item_points(it, state, selected):
    if state == "blank":
        return it["blank_points"]
    if state == "multiple":
        return it["multiple_points"]
    return it["max_points"] if selected[0] == it["correct_option_id"] else 0


MACHINE = {
    "firm": None,
    "faint": "faint but complete mark: a reader may call it selected (low confidence) or send it to teacher review; "
             "it must NOT be read as blank without review or as another option",
    "partial": "partial mark (a small filled area off-centre inside the bubble): expected teacher review (uncertain mark)",
}


# ------------------------------------------------------------------ drawing
def syn_marks(pg):
    pg.text(62, 26.3, 96, 4.5, SYN, size=8.5, bold=True, color="404040")
    pg.text(40, 280.5, 130, 4.5, SYN_LINE, size=7.5, bold=True, align="center", color="404040")


def fill(pg, c, style):
    x, y = c
    if style == "firm":
        pg.ellipse(x, y, 3.4, fill=MARK, line=None)
    elif style == "faint":
        pg.ellipse(x, y, 3.4, fill=FAINT, line=None)
    elif style == "partial":
        pg.ellipse(x + 0.7, y + 0.5, 1.8, fill=MARK, line=None)
    else:
        raise ValueError(style)


def draw_booklet(d, tmp, groups, w2_label, form_stage, code, name, class_name, sid, resp, w2_lines):
    hand = dict(font="DejaVu Sans", italic=True, color="1A1A1A")
    pages = []
    for pi in (1, 2):
        pg = d.page()
        bb.draw_page(pg, form_stage, pi, groups, w2_label, tmp)
        syn_marks(pg)
        png = os.path.join(tmp, f"bk_{code}.png")
        if not os.path.exists(png):
            qr.qr_png(f"ARESB1|{code}", png, module_px=24)
        pg.image(*bb.BOOKLET_QR, png)
        pg.text(bb.BOOKLET_QR[0] - 5, bb.BOOKLET_QR[1] + bb.BOOKLET_QR[3] + 1, bb.BOOKLET_QR[2] + 10, 4, code, size=7,
                font="Liberation Mono", align="center")
        pg.text(bb.NAME_MM[0] + 2, bb.NAME_MM[1], bb.NAME_MM[2] - 4, bb.NAME_MM[3], name, size=11, valign="c", **hand)
        pg.text(bb.CLASS_MM[0] + 2, bb.CLASS_MM[1], bb.CLASS_MM[2] - 4, bb.CLASS_MM[3], class_name, size=11, valign="c", **hand)
        x0, y0, w, h = bb.WRITTEN_ID_MM
        for k, ch in enumerate(sid):
            pg.text(x0 + k * w / 4, y0, w / 4, h, ch, size=13, align="center", valign="c", **hand)
            fill(pg, (bb.ID_X[k], bb.ID_Y[int(ch)]), "firm")
        if pi == 1:
            for g in groups:
                for o, style in resp[g["item_id"]]["marks"]:
                    fill(pg, next(b["centre_mm"] for b in g["bubbles"] if b["option_id"] == o), style)
        else:
            x, y, ww, hh = bb.W2_RECT
            for k, line in enumerate(w2_lines):
                pg.text(x + 4, y + 2 + 9 * k, ww - 8, 7, line, size=12, valign="b", **hand)
        pages.append(dict(page_index=pi, form_qr=bb.form_payload(form_stage, pi), booklet_qr=f"ARESB1|{code}"))
    return pages


def sha(p):
    with open(p, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def gs(args):
    subprocess.run(["gs", "-q", "-dNOPAUSE", "-dBATCH", "-dSAFER", "-sDEVICE=pdfwrite", *args], check=True)


def pdf_pages(src_pdf, tmp, tag):
    """Single-page PDFs via ghostscript (pdfseparate copies every shared font and image into each page: ~6x larger)."""
    def page(n):
        out = os.path.join(tmp, f"{tag}-{n}.pdf")
        if not os.path.exists(out):
            gs([f"-dFirstPage={n}", f"-dLastPage={n}", "-o", out, src_pdf])
        return out
    return page


def unite(parts, out):
    """Join in the given order, then one ghostscript pass so fonts and images are stored once."""
    tmpd = tempfile.mkdtemp(prefix="unite_")
    try:
        joined = os.path.join(tmpd, "j.pdf")
        if len(parts) == 1:
            shutil.copy(parts[0], joined)
        else:
            subprocess.run(["pdfunite", *parts, joined], check=True)
        gs(["-o", out, joined])
    finally:
        shutil.rmtree(tmpd, ignore_errors=True)


# ------------------------------------------------------------------ W2 rubric document
def w2_docs(tg, w2_label, key_items):
    w2 = next(it for it in key_items if it["item_id"] == "W2")
    used = {}
    for b in B:
        used.setdefault(b[4], []).append(f"{b[0]} {b[1]}")
    md = [f"# W2 rubric and synthetic sample answers ({SYN})", "",
          "Essential Mathematics 1.2 Indices, PRE/POST paper `essential` (unit `ARES-U-C1DF7840`), "
          f"key_revision {KEY_REV}. The rubric text is copied from the Teacher Guide v3 at build time "
          "(the same text as `components[].descriptor` in key.json).", "",
          "## The item", "", "Booklet, Section 5 \"Who Is Right?\": two learners wrote (3⁴)² as a single power. "
          "Wanjiru: (3⁴)² = 3⁴⁺² = 3⁶ (added the indices). Otieno: (3⁴)² means 3⁴ × 3⁴, that is 4 + 4 = 8 factors of 3, "
          "so (3⁴)² = 3⁸ (correct). W1 asks who is right (key B, Otieno).", "",
          f"> {w2_label}", "", "## Rubric (3 points, one per component, each 0 or 1)", "",
          "| Component | Descriptor (Teacher Guide) | Points |", "|---|---|---|"]
    for c in w2["components"]:
        md.append(f"| `{c['component_id']}` | {c['descriptor']} | {c['allowed_points']} |")
    md += ["", f"Teacher Guide note: {tg['w2_note']}", "",
           "How the teacher scores it: read the whole W2 box (page 2) and enter each component as 0 or 1. "
           "An empty box is scored as explicit zeros (0, 0, 0), not left pending. The W2 score is the sum (0-3). "
           "The components are additive; there is no rule that one component depends on another.", "",
           "## Sample answers (as written in the W2 box of the synthetic sheets)", ""]
    for sid_, s in W2_SAMPLES.items():
        tot = sum(s["scores"].values())
        md.append(f"### {sid_}: expected W2 = {tot} / 3  (mistake {s['scores']['mistake']}, reason {s['scores']['reason']}, "
                  f"check {s['scores']['check']})")
        md.append("")
        md += [f"> {l}" for l in s["lines"]] or ["> (box left empty)"]
        md.append("")
        md += [f"- {w}" for w in s["why"]]
        md.append(f"- Used on: {', '.join(used.get(sid_, ['(not used)']))}")
        md.append("")
    with open(os.path.join(KIT, "w2_rubric_and_samples.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(md) + "\n")

    from reportlab.lib.pagesizes import A4
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.lib.units import mm
    from reportlab.lib import colors
    from xml.sax.saxutils import escape as E
    pdfmetrics.registerFont(TTFont("DV", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"))
    pdfmetrics.registerFont(TTFont("DVB", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"))
    st = ParagraphStyle("b", fontName="DV", fontSize=9.5, leading=12.5)
    h = ParagraphStyle("h", fontName="DVB", fontSize=11, leading=14, spaceBefore=6, spaceAfter=3)
    q = ParagraphStyle("q", parent=st, leftIndent=8 * mm, fontName="DV", textColor=colors.HexColor("#1A1A1A"))

    def banner(c, doc):
        c.saveState(); c.setFont("DVB", 9); c.setFillColor(colors.HexColor("#404040"))
        c.drawCentredString(A4[0] / 2, A4[1] - 10 * mm, SYN_LINE)
        c.drawCentredString(A4[0] / 2, 8 * mm, f"{SYN} · W2 rubric and samples · page {doc.page}")
        c.restoreState()
    els = [Paragraph(E(f"W2 rubric and synthetic sample answers"), ParagraphStyle("t", parent=h, fontSize=14, leading=18)),
           Paragraph(E(f"Essential Mathematics 1.2 Indices · PRE and POST (same item) · key_revision {KEY_REV} · {SYN}"), st),
           Paragraph("Item", h), Paragraph(E("Two learners wrote (3⁴)² as a single power. Wanjiru wrote 3⁶; Otieno wrote 3⁸. "
                                             "W1: Who is right? (key B, Otieno)."), st),
           Paragraph(E(w2_label), q), Paragraph("Rubric: 3 points, one per component (0 or 1)", h)]
    rows = [[Paragraph("<b>Component</b>", st), Paragraph("<b>Descriptor (Teacher Guide)</b>", st), Paragraph("<b>Points</b>", st)]]
    for c in w2["components"]:
        rows.append([Paragraph(E(c["component_id"]), st), Paragraph(E(c["descriptor"]), st), Paragraph(E(str(c["allowed_points"])), st)])
    t = Table(rows, colWidths=[28 * mm, 120 * mm, 22 * mm])
    t.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), 0.5, colors.grey), ("VALIGN", (0, 0), (-1, -1), "TOP")]))
    els += [t, Spacer(1, 4), Paragraph(E("Teacher Guide note: " + tg["w2_note"]), st),
            Paragraph(E("Score the whole W2 box on page 2. Enter each component as 0 or 1. An empty box is explicit "
                        "zeros (0, 0, 0), not pending. W2 score = sum (0-3). Components are additive."), st),
            Paragraph("Sample answers and expected scores", h)]
    for sid_, s in W2_SAMPLES.items():
        tot = sum(s["scores"].values())
        els.append(Paragraph(E(f"{sid_}: W2 = {tot}/3 (mistake {s['scores']['mistake']}, reason {s['scores']['reason']}, "
                               f"check {s['scores']['check']})"), ParagraphStyle("s", parent=st, fontName="DVB", spaceBefore=5)))
        for l in s["lines"] or ["(box left empty)"]:
            els.append(Paragraph(E(l), q))
        for w in s["why"]:
            els.append(Paragraph(E("• " + w), st))
        els.append(Paragraph(E("Used on: " + ", ".join(used.get(sid_, ["(not used)"]))), st))
    doc = SimpleDocTemplate(os.path.join(KIT, "w2_rubric_and_samples.pdf"), pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm,
                            topMargin=18 * mm, bottomMargin=16 * mm, title=f"W2 rubric and samples ({SYN})")
    doc.build(els, onFirstPage=banner, onLaterPages=banner)


# ------------------------------------------------------------------ main
KEY_REV = None


def main():
    global KEY_REV
    replace = "--replace" in sys.argv
    if os.path.exists(os.path.join(KIT, "expected_results.json")) and not replace:
        sys.exit(f"REFUSED: {KIT} already built; pass --replace to rebuild (new booklet codes are issued).")
    items, rows, total, w2_label, tg = bb.build_items()
    groups = bb.choice_layout(rows)
    keys, key_sha = {}, {}
    for st in ("PRE", "POST"):
        kp = os.path.join(ROOT, BUNDLE_REL, st, "1", "key.json")
        keys[st] = json.load(open(kp, encoding="utf-8"))
        key_sha[st] = sha(kp)
        assert keys[st]["items"] == items, f"{st} key.json differs from the Teacher Guide; rebuild the bundle first"
    KEY_REV = keys["PRE"]["key_revision"]
    assert KEY_REV == keys["POST"]["key_revision"] == bb.KEY_REVISION
    assert keys["PRE"]["comparison_scale_id"] == keys["POST"]["comparison_scale_id"], "PRE/POST comparison_scale_id differ"
    by = {it["item_id"]: it for it in items}

    learners, invalid = roster()
    L = {l["learner_key"]: l for l in learners}
    for l in learners:
        assert is_valid_assessment_id(l["assessment_id"])
    assert len({l["assessment_id"] for l in learners}) == 16
    for v in invalid:
        assert v["test_id"] not in {l["assessment_id"] for l in learners}

    for sub in ("sheets", "print"):
        p = os.path.join(KIT, sub)
        if os.path.isdir(p):
            shutil.rmtree(p)
        os.makedirs(p)

    # booklet codes: unique against the bundle's issuance records too
    used = set()
    for st in ("PRE", "POST"):
        used |= {r["booklet_code"] for r in json.load(open(os.path.join(ROOT, BUNDLE_REL, st, "1", "fixtures", "booklet-codes.json")))["codes"]}

    def new_code():
        while True:
            c = secrets.token_hex(12).upper()
            if c not in used:
                used.add(c); return c

    tmp = tempfile.mkdtemp(prefix="p3kit_")
    issuance, booklets = [], []
    for stage in ("PRE", "POST"):
        d = Doc()
        stage_b = [b for b in B if b[0] == stage]
        drawn = []
        for sitting, lk, case, ncor, w2id, fstage, mods, plan in stage_b:
            fs = fstage or sitting
            code = new_code()
            if lk == "X-01":
                name, cls, arm, sid = "Synthetic Visitor X01", CLASSES["C"]["class_name"], "C", invalid[1]["test_id"]
            else:
                l = L[lk]; name, cls, arm = l["display_name"], l["class_name"], lk[0]
                sid = invalid[0]["test_id"] if case == "invalid-id-bad-check-digit" else l["assessment_id"]
            resp = responses(items, sitting, lk, ncor, mods)
            pages = draw_booklet(d, tmp, groups, w2_label, fs, code, name, cls, sid, resp, W2_SAMPLES[w2id]["lines"])
            issuance.append(dict(booklet_code=code, form_stage=fs, sitting_stage=sitting, learner_key=lk, case=case))
            drawn.append((sitting, lk, case, ncor, w2id, fs, mods, plan, code, name, cls, arm, sid, resp, pages))
        d.save(os.path.join(tmp, f"{stage}.docx"), title=f"{SYN} {stage}")
        pdf = bb.to_pdf(os.path.join(tmp, f"{stage}.docx"), tmp)
        page = pdf_pages(pdf, tmp, f"{stage}pg")
        for n, (sitting, lk, case, ncor, w2id, fs, mods, plan, code, name, cls, arm, sid, resp, pages) in enumerate(drawn):
            p1, p2 = page(2 * n + 1), page(2 * n + 2)
            fname = f"{sitting}_{lk}_{case}.pdf"
            order = {"both": [p1, p2], "p1-only": [p1], "p2-first": [p2, p1]}[plan]
            unite(order, os.path.join(KIT, "sheets", fname))
            files = [dict(file=f"sheets/{fname}", pages=[pages[0] if p == p1 else pages[1] for p in order])]
            for k, pp in enumerate(files[0]["pages"], 1):
                pp["file_page"] = k
            if (sitting, lk) in RESCAN:
                rf = f"{sitting}_{lk}_rescan-page-2-only.pdf"
                unite([p2], os.path.join(KIT, "sheets", rf))
                files.append(dict(file=f"sheets/{rf}", pages=[dict(pages[1], file_page=1)]))
            booklets.append(build_record(by, total, sitting, lk, case, ncor, w2id, fs, mods, plan, code, name, cls, arm, sid,
                                         resp, files, L, invalid))
    # print batches: per stage and class, hand-in order = learner order; rescans in their own batch file
    for stage in ("PRE", "POST"):
        for arm in ("P", "C"):
            parts = [os.path.join(KIT, f["file"]) for b in booklets if b["sitting_stage"] == stage and b["batch_class"] == arm
                     for f in b["files"][:1]]
            unite(parts, os.path.join(KIT, "print", f"{stage}_batch_class-{arm}.pdf"))
    unite([os.path.join(KIT, f["file"]) for b in booklets for f in b["files"][1:]], os.path.join(KIT, "print", "RESCAN_batch_page-2s.pdf"))
    shutil.rmtree(tmp, ignore_errors=True)

    results, pairs, classes = summarise(booklets, learners)
    with open(os.path.join(KIT, "roster.json"), "w", encoding="utf-8") as f:
        json.dump(dict(synthetic=True, note=SYN_LINE, school=SCHOOL, classes=list(CLASSES.values()), staff=STAFF,
                       learners=learners, invalid_test_ids=invalid,
                       id_rule="assessment_id = 3-digit sequence + Damm check digit (scripts/prepost_capture/assessment_id.py, "
                               "P3 reference ares_audit scripts/prepost_assessment_id.py); school-scoped by school_prefix"),
                  f, ensure_ascii=False, indent=1); f.write("\n")
    with open(os.path.join(KIT, "roster.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["synthetic", "record_type", "school_prefix", "key", "assessment_id", "display_name", "role", "class_id", "class_name",
                    "arm", "note"])
        for l in learners:
            w.writerow(["SYNTHETIC", "learner", "SYN", l["learner_key"], l["assessment_id"], l["display_name"], "learner",
                        l["class_id"], l["class_name"], l["arm"], ""])
        for s in STAFF:
            for cid in s["classes"] or [""]:
                c = next((c for c in CLASSES.values() if c["class_id"] == cid), None)
                w.writerow(["SYNTHETIC", "staff", "SYN", s["username"], "", s["display_name"], s["role"], cid,
                            c["class_name"] if c else "", c["arm"] if c else "", ""])
        for v in invalid:
            w.writerow(["SYNTHETIC", "invalid_test_id", "SYN", "", v["test_id"], "", "", "", "", "", v["kind"] + ": " + v["note"]])
    with open(os.path.join(KIT, "booklet-codes.json"), "w", encoding="utf-8") as f:
        json.dump(dict(synthetic=True, note="Issuance record of the kit's synthetic booklet codes (random 96-bit, unique, "
                       "and not reused from the bundle fixtures).", codes=issuance), f, indent=1); f.write("\n")
    rules = dict(
        choice="1 point when the single selected option = correct_option_id; 0 for any other option",
        blank="state blank -> blank_points = 0", multiple="state multiple (confirmed by the teacher) -> multiple_points = 0",
        uncertain="faint/partial marks go to teacher review; the resolved response here is what the teacher confirms",
        w2="teacher rubric: components mistake, reason, check, each 0 or 1; W2 = sum (0-3); empty box = explicit 0,0,0",
        total="sum of the 18 choice lines + W2; max_points 21",
        percent="total / 21 * 100 (exact fraction; stored rounded to 2 dp, half-even)",
        accepted="one accepted result per learner and sitting; wrong-stage and not-on-roster booklets are quarantined and give "
                 "no result; a bad-check-digit ID is accepted only after the teacher assigns the booklet to a roster learner "
                 "from the name crop; a booklet missing page 2 is incomplete (W2 pending, no total) until the page-2 rescan "
                 "is matched by booklet code",
        paired_change="POST total - PRE total for a learner with an accepted result at both sittings; also in percentage "
                      "points (change / 21 * 100). Learners without both results are listed as unpaired and left out",
        class_means="over paired learners only: sum and n are given exactly; means rounded to 4 dp (half-even)",
        comparability="same booklet, items, key and maxima PRE and POST (see FORM_COMPARABILITY.md); key.json "
                      f"comparison_scale_id {keys['PRE']['comparison_scale_id']!r} on both stages (null = not approved); "
                      "pair only results scored under the same key_revision")
    exp = dict(synthetic=True, note=SYN_LINE, kit="data/p3_test_kit_2026-12", unit_id=bb.UNIT_ID, paper_id=bb.PAPER_ID,
               form_version=bb.FORM_VERSION, key_revision=KEY_REV,
               comparison_scale_id=keys["PRE"]["comparison_scale_id"], max_points=total,
               bundle=dict(path=BUNDLE_REL, key_sha256=key_sha), scoring_rules=rules,
               machine_read_note="'machine_read' is what a correct reader should report before any teacher action; "
                                 "'resolved' is the ground truth after teacher review. Faint marks may legitimately go "
                                 "either way (see each item's note).",
               booklets=booklets, results=results, pairs=pairs, classes=classes)
    with open(os.path.join(KIT, "expected_results.json"), "w", encoding="utf-8") as f:
        json.dump(exp, f, ensure_ascii=False, indent=1); f.write("\n")
    w2_docs(tg, w2_label, items)
    print(f"built {KIT}: {len(booklets)} booklets")


def build_record(by, total, sitting, lk, case, ncor, w2id, fs, mods, plan, code, name, cls, arm, sid, resp, files, L, invalid):
    roster_ids = {l["assessment_id"]: k for k, l in L.items()}
    exceptions = []
    if fs != sitting:
        exceptions.append(dict(code="WRONG_STAGE", detail=f"form QR says {fs}; sitting is {sitting}",
                               action="quarantine the booklet; no result for this sitting"))
    if not is_valid_assessment_id(sid):
        exceptions.append(dict(code="ID_CHECK_DIGIT_INVALID", detail=f"bubbled and written ID {sid} fails the Damm check",
                               action=f"teacher review: name crop reads '{name}'; teacher assigns the booklet to roster learner "
                                      f"{lk} ({L[lk]['assessment_id']})"))
    elif sid not in roster_ids:
        exceptions.append(dict(code="ID_NOT_ON_ROSTER", detail=f"{sid} has a valid check digit but is not on the class roster",
                               action="quarantine; admin escalation; no result"))
    if plan == "p1-only":
        exceptions.append(dict(code="MISSING_PAGE", detail="page 2 (W2) not in this file",
                               action="hold as incomplete (choice lines read, W2 pending, no total) until the page-2 rescan "
                                      "file is matched by booklet code; then complete"))
    if plan == "p2-first":
        exceptions.append(dict(code="NONE_PAGE_ORDER", detail="page 2 is scanned before page 1",
                               action="no exception expected: pages are joined by booklet code and page index"))
    machine, resolved, cpts = {}, {}, 0
    for iid in CHOICE_ORDER:
        r, it = resp[iid], by[iid]
        styles = [s for _, s in r["marks"]]
        if not r["marks"]:
            m = dict(state="blank", selected=[], note=None)
        elif len(r["marks"]) > 1:
            m = dict(state="multiple", selected=[o for o, _ in r["marks"]], note="two firm marks: teacher review, then multiple")
        elif styles[0] == "firm":
            m = dict(state="selected", selected=[r["marks"][0][0]], note=None)
        else:
            m = dict(state="selected_or_review" if styles[0] == "faint" else "review", selected=[r["marks"][0][0]],
                     note=MACHINE[styles[0]])
        machine[iid] = m
        pts = item_points(it, r["final_state"], r["final_selected"])
        resolved[iid] = dict(state=r["final_state"], selected=r["final_selected"], points=pts,
                             correct_option_id=it["correct_option_id"])
        cpts += pts
    w2s = dict(W2_SAMPLES[w2id]["scores"])
    w2tot = sum(w2s.values())
    quarantined = any(e["code"] in ("WRONG_STAGE", "ID_NOT_ON_ROSTER") for e in exceptions)
    assigned = None if quarantined else lk
    tot = None if quarantined else cpts + w2tot
    disp = ("QUARANTINE: no result" if quarantined else
            "INCOMPLETE until page-2 rescan, then ACCEPTED" if plan == "p1-only" else
            "ACCEPTED after teacher review" if exceptions and exceptions[0]["code"].startswith("ID_") or
            any(m["state"] != "selected" for m in machine.values()) else "ACCEPTED")
    return dict(booklet_code=code, sitting_stage=sitting, form_stage=fs, case=case, batch_class=arm,
                truth_learner_key=lk, assigned_learner_key=assigned, files=files,
                identity=dict(name_written=name, class_written=cls, id_written=sid, id_bubbles=list(sid),
                              id_check_digit_valid=is_valid_assessment_id(sid), on_roster=sid in roster_ids),
                exceptions=exceptions, machine_read=machine, resolved=resolved, choice_points=cpts,
                w2_sample=w2id, w2_lines=W2_SAMPLES[w2id]["lines"], w2_component_scores=w2s, w2_points=w2tot,
                before_rescan=dict(choice_points=cpts, w2="pending", total=None) if plan == "p1-only" else None,
                total=tot, percent=None if tot is None else float(round(Fraction(tot * 100, total), 2)),
                disposition=disp)


def summarise(booklets, learners):
    total = 21
    results = []
    acc = {}
    for b in booklets:
        if b["assigned_learner_key"]:
            k = (b["assigned_learner_key"], b["sitting_stage"])
            assert k not in acc, k
            acc[k] = b
    for l in learners:
        for st in ("PRE", "POST"):
            b = acc.get((l["learner_key"], st))
            results.append(dict(learner_key=l["learner_key"], assessment_id=l["assessment_id"], arm=l["arm"], sitting_stage=st,
                                status="accepted" if b else "missing", booklet_code=b["booklet_code"] if b else None,
                                total=b["total"] if b else None,
                                reason=None if b else "only booklet was quarantined (wrong stage)"))
    pairs, classes = [], {}
    for l in learners:
        pre, post = acc.get((l["learner_key"], "PRE")), acc.get((l["learner_key"], "POST"))
        if pre and post:
            ch = post["total"] - pre["total"]
            pairs.append(dict(learner_key=l["learner_key"], arm=l["arm"], paired=True, pre_total=pre["total"],
                              post_total=post["total"], change_points=ch, change_pct_points=float(round(Fraction(ch * 100, total), 2))))
        else:
            pairs.append(dict(learner_key=l["learner_key"], arm=l["arm"], paired=False, pre_total=pre and pre["total"],
                              post_total=post and post["total"], change_points=None, change_pct_points=None,
                              reason="no accepted " + ("PRE" if not pre else "POST") + " result"))
    for arm_key, arm in (("P", "presentation"), ("C", "control")):
        ps = [p for p in pairs if p["arm"] == arm and p["paired"]]
        n = len(ps)
        s_pre, s_post = sum(p["pre_total"] for p in ps), sum(p["post_total"] for p in ps)
        s_ch = s_post - s_pre
        classes[arm] = dict(class_id=CLASSES[arm_key]["class_id"], n_roster=8,
                            n_pre_accepted=sum(1 for r in results if r["arm"] == arm and r["sitting_stage"] == "PRE" and r["status"] == "accepted"),
                            n_post_accepted=sum(1 for r in results if r["arm"] == arm and r["sitting_stage"] == "POST" and r["status"] == "accepted"),
                            n_paired=n, unpaired=[p["learner_key"] for p in pairs if p["arm"] == arm and not p["paired"]],
                            sum_pre_paired=s_pre, sum_post_paired=s_post, sum_change_points=s_ch,
                            mean_pre_paired=float(round(Fraction(s_pre, n), 4)), mean_post_paired=float(round(Fraction(s_post, n), 4)),
                            mean_change_points=float(round(Fraction(s_ch, n), 4)),
                            mean_change_pct_points=float(round(Fraction(s_ch * 100, n * total), 4)))
    classes["presentation_minus_control_mean_change_points"] = float(round(
        Fraction(classes["presentation"]["sum_change_points"], classes["presentation"]["n_paired"])
        - Fraction(classes["control"]["sum_change_points"], classes["control"]["n_paired"]), 4))
    return results, pairs, classes


if __name__ == "__main__":
    main()
