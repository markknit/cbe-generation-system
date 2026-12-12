"""Read the approved pre/post booklet and Teacher Guide (.docx) without python-docx: plain zip + XML.
Returns paragraphs (in order) and tables (rows of cell texts). Used by the builder to take items,
keys, labels, points and the W2 rubric from the approved documents, and by the checker to re-verify."""
import re
import zipfile
import xml.etree.ElementTree as ET

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"


def _ptext(p):
    return "".join(t.text or "" for t in p.iter(W + "t"))


def read_docx(path):
    with zipfile.ZipFile(path) as z:
        root = ET.fromstring(z.read("word/document.xml"))
    body = root.find(W + "body")
    paras, tables = [], []
    for el in body:
        if el.tag == W + "p":
            t = _ptext(el).strip()
            if t:
                paras.append(t)
        elif el.tag == W + "tbl":
            rows = []
            for tr in el.iter(W + "tr"):
                rows.append([" / ".join(_ptext(p).strip() for p in tc.iter(W + "p") if _ptext(p).strip())
                             for tc in tr.findall(W + "tc")])
            tables.append(rows)
    return paras, tables


def teacher_guide(path):
    """Answer key, outcome map, code table, total points and the W2 rubric from the Teacher Guide."""
    paras, tables = read_docx(path)
    out = dict(key={}, outcomes={}, codes={}, w2_rubric=[], total_points=None, w2_points=None, lines=None, w2_note=None)
    for t in tables:
        h = t[0]
        if h[:2] == ["Code", "Correct answer"]:
            for code, correct, wrong in t[1:]:
                out["key"][code] = dict(correct=correct, wrong=wrong)
        elif h[:2] == ["Code", "KICD / unit outcome"]:
            for code, outcome, lessons in t[1:]:
                out["outcomes"][code] = dict(outcome=outcome, lessons=lessons)
        elif h[:2] == ["Code", "What the learner thinks"]:
            for row in t[1:]:
                out["codes"][row[0]] = row[1]
    for i, p in enumerate(paras):
        m = re.search(r"W2 is out of (\d+)\.\s+Essential paper: (\d+) points \((\d+) circled\)", p)
        if m:
            out["w2_points"], out["total_points"], out["lines"] = map(int, m.groups())
        if p.startswith("W2 rubric"):
            j = i + 1
            while j < len(paras) and re.match(r"\d+ points?: ", paras[j]):
                out["w2_rubric"].append(paras[j]); j += 1
            if j < len(paras):
                out["w2_note"] = paras[j]
    return out


def booklet(path):
    """Items in booklet order: code, stem, options (letter -> text) or sub-lines, and section headings."""
    paras, tables = read_docx(path)
    items, section = [], None
    code_re = re.compile(r"^([A-Z]\d)\s{2}(.*)$")
    opt_re = re.compile(r"^([A-D])\.\s{2}(.*)$")
    sub_re = re.compile(r"^(i|ii|iii|iv)\.\s{2}(.*)$")
    for p in paras:
        if p.startswith("Section "):
            section = p; continue
        m = code_re.match(p)
        if m:
            items.append(dict(code=m.group(1), stem=m.group(2), section=section, options={}, sublines=[])); continue
        m = opt_re.match(p)
        if m and items:
            items[-1]["options"][m.group(1)] = m.group(2); continue
        m = sub_re.match(p)
        if m and items:
            items[-1]["sublines"].append((m.group(1), m.group(2)))
    return dict(items=items, paras=paras, tables=tables)
