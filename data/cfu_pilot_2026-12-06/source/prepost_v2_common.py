#!/usr/bin/env python3
"""Shared helpers for the prepost_v2_<module>.py scripts (same method as prepost_v2_phys_2_1.py: copy a v1 set to v2 and swap text in place).
Not run on its own. Needs python-docx (venv)."""
import sys as _s, os as _o; _s.path.insert(0, _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), "..", "..", "..", "scripts")); import normalise_office; normalise_office.install()  # fixed build date, issue #30
import copy, glob, json, os, re, subprocess, sys
import docx
from docx.table import _Row
ROOT = "/home/markk/ares/cbe-generation-system/"
R = ROOT + "data/pre_post_assessments/"
KINDS = ("QuestionBooklet", "AnswerSheet", "TeacherGuide", "BuildLog")

def para_texts(d):
    for p in d.paragraphs: yield p
    for t in d.tables:
        for r in t.rows:
            for c in r.cells:
                for p in c.paragraphs: yield p
def uniq_paras(d): return list({id(p._p): p for p in para_texts(d)}.values())
def set_text(p, new):
    rs = p.runs
    if rs:
        rs[0].text = new
        for r in rs[1:]: r.text = ""
    else: p.add_run(new)
def replace(d, old, new):
    """exact whole-paragraph replacement; must match at least once"""
    hits = [p for p in uniq_paras(d) if p.text == old]
    if not hits: sys.exit(f"NOT FOUND: {old[:80]}")
    for p in hits:
        if old != new: set_text(p, new)
def sub(d, old, new, count=None):
    """substring replacement inside paragraphs; must match (count = exact number of paragraphs if given)"""
    n = 0
    for p in uniq_paras(d):
        if old in p.text:
            set_text(p, p.text.replace(old, new)); n += 1
    if n == 0 or (count is not None and n != count): sys.exit(f"SUB found {n} (want {count}): {old[:80]}")
def find_table(d, head0, head1=None):
    for t in d.tables:
        if t.rows[0].cells[0].text.strip() == head0 and (head1 is None or t.rows[0].cells[1].text.strip().startswith(head1)): return t
    sys.exit(f"table not found: {head0}")
def edit_row(d, head0, prefix, col, new, old=None, head1=None):
    """set the text of one cell in a row of the table headed head0 whose first cell starts with prefix"""
    t = find_table(d, head0, head1)
    rows = [r for r in t.rows if r.cells[0].text.strip().startswith(prefix)]
    if len(rows) != 1: sys.exit(f"row {prefix!r} in {head0}: {len(rows)} found")
    c = rows[0].cells[col]
    if old is not None and c.text.strip() != old: sys.exit(f"cell mismatch {prefix} col {col}: {c.text!r} != {old!r}")
    set_text(c.paragraphs[0], new)
    for p in c.paragraphs[1:]: set_text(p, "")
def edit_key(d, part, col, old, new): edit_row(d, "Part", part, col, new, old)
def add_code_row(d, newcells):
    done = False
    for t in d.tables:
        if t.rows[0].cells[0].text == "Code" and len(t.columns) == 3 and len(t.rows) > 9:
            if t.rows[0].cells[1].text.startswith("What") != (newcells[2] != ""): continue
            sf = [r for r in t.rows if r.cells[0].text == "SF"][0]
            new = copy.deepcopy(sf._tr); sf._tr.addprevious(new); nr = _Row(new, t)
            for c, txt in zip(nr.cells, newcells): set_text(c.paragraphs[0], txt)
            done = True
    if not done: sys.exit("code row not added")
def add_para_after(d, startswith, text):
    ps = [p for p in d.paragraphs if p.text.startswith(startswith)]
    if len(ps) != 1: sys.exit(f"anchor {startswith!r}: {len(ps)}")
    new = copy.deepcopy(ps[0]._p); ps[0]._p.addnext(new)
    from docx.text.paragraph import Paragraph
    set_text(Paragraph(new, ps[0]._parent), text)
def remap_lessons(d, m, paras=None):
    """renumber lesson references (stale numbers from an older, longer unit) in a document: m = {old: new}"""
    def one(mo): return mo.group(1) + str(m.get(int(mo.group(2)), int(mo.group(2))))
    for p in (paras if paras is not None else uniq_paras(d)):
        t = p.text
        n = re.sub(r"(\bL)(\d+)\b", one, t)
        n = re.sub(r"(\bLessons? )(\d+)\b", one, n)
        n = re.sub(r"(\bLessons? \d+ to )(\d+)\b", one, n)
        if n != t: set_text(p, n)
def module_lessons(mod):
    js = f"const m=require('{ROOT}generators/data/{mod}_data.js');console.log(JSON.stringify(m.LESSONS.map(l=>[l.lessonId,l.title])))"
    return json.loads(subprocess.check_output(["node", "-e", js]))
TEMPLATE_LOG = R + "Physics_Mechanical_Properties_of_Materials_v1/Physics_Mechanical_Properties_of_Materials_PrePost_BuildLog_v1.docx"
def add_unit_ids_to_buildlog(d, mod, unit_id):
    """For sets that lack them: Unit ID input row + section 9 Lesson IDs table (copied from a finished set's build log)."""
    tp = docx.Document(TEMPLATE_LOG)
    t0 = d.tables[0]; src = [r for r in tp.tables[0].rows if r.cells[0].text == "Unit ID"][0]
    new = copy.deepcopy(src._tr); t0.rows[0]._tr.addnext(new); nr = _Row(new, t0)
    set_text(nr.cells[1].paragraphs[0], f"{unit_id} (META.unitId in generators/data/{mod}_data.js). Printed in the Teacher Guide header and here (permanent-ID rule).")
    pts = tp.paragraphs; i0 = [i for i, p in enumerate(pts) if p.text.startswith("9  Lesson IDs")][0]
    body = d.element.body; sect = body[-1]
    for p in (pts[i0], pts[i0 + 1]): sect.addprevious(copy.deepcopy(p._p))
    tbl = copy.deepcopy(tp.tables[-1]._tbl); sect.addprevious(tbl)
    from docx.table import Table
    T = Table(tbl, d._body); L = module_lessons(mod)
    while len(T.rows) - 1 < len(L): T.rows[-1]._tr.addnext(copy.deepcopy(T.rows[-1]._tr))
    while len(T.rows) - 1 > len(L): T._tbl.remove(T.rows[-1]._tr)
    for k, (lid, title) in enumerate(L, 1):
        for c, txt in zip(T.rows[k].cells, (str(k), lid, title)): set_text(c.paragraphs[0], txt)
def build(src_name, dst_name, edits, extras, lesson_map=None):
    # PREPOST_OUT=<dir>: write the set to <dir>/<dst_name>/ (scratch rebuild for comparison); templates are always read from R.
    SRC, DST = R + src_name + "/", os.path.join(os.environ.get("PREPOST_OUT") or R, dst_name) + "/"
    os.makedirs(DST, exist_ok=True)
    for k in KINDS:
        src = glob.glob(SRC + f"*{k}_v1.docx")[0]
        d = docx.Document(src)
        if k == "TeacherGuide" and lesson_map: remap_lessons(d, lesson_map)
        for old, new in edits.get(k, []): replace(d, old, new)
        if k in extras: extras[k](d)
        out = DST + os.path.basename(src).replace("_v1.docx", "_v2.docx")
        d.save(out); print("wrote", out)
        _level3_footer(out)

def _level3_footer(path):
    """Level 3 attribution footer from config/attribution.yaml (2026-12-16): the
    templates' "SeaVuria Science Pre/Post Assessment" footer gains the yaml line."""
    import sys as _sy, pathlib as _pl
    _sy.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "scripts"))
    import patch_attribution_semifinal as _pa
    _pa.patch_docx(_pl.Path(path), True)

def table_paras(t):
    return list({id(p._p): p for r in t.rows for c in r.cells for p in c.paragraphs}.values())
