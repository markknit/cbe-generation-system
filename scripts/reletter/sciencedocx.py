"""Read the lettered parts of a v2 science pre/post set (Question Booklet + Teacher Guide) straight from the Word files.
Booklet: a part line '<n><x>  <stem>' followed by option paragraphs '<L>.  <text>' (L = A..D). Guide: the key table
'Part | Correct answer | If wrong, it suggests…' with 'L' or 'L  (<value>)' and 'L: <code>   L: <code>'."""
import re, glob, os
import docx

PART = re.compile(r'^(\d+[a-z])\s\s')
OPT = re.compile(r'^([A-D])\.\s\s(.*)$', re.S)
KEY = re.compile(r'^([A-D])(?:\s\s(.*))?$', re.S)
WRONG = re.compile(r'([A-D]): ')


def files(folder):
    out = {}
    for k in ('QuestionBooklet', 'AnswerSheet', 'TeacherGuide', 'BuildLog'):
        f = glob.glob(os.path.join(folder, f'*_{k}_v2.docx'))
        if len(f) != 1: raise SystemExit(f'{folder}: {len(f)} {k} files')
        out[k] = f[0]
    return out


def booklet_parts(d):
    """-> ordered dict part -> dict(stem_para, opts=[(letter, para)])  (only parts with lettered options)"""
    parts, cur = {}, None
    for p in d.paragraphs:
        t = p.text
        m = PART.match(t)
        if m:
            cur = m.group(1); parts[cur] = dict(stem=p, opts=[]); continue
        m = OPT.match(t)
        if m and cur is not None:
            parts[cur]['opts'].append((m.group(1), p))
        elif t.strip() and cur is not None and parts[cur]['opts']:
            cur = None  # options ended
    out = {}
    for k, v in parts.items():
        if not v['opts']: continue
        letters = ''.join(l for l, _ in v['opts'])
        if letters not in ('ABC', 'ABCD'): raise SystemExit(f'part {k}: option letters {letters}')
        out[k] = v
    return out


def key_table(d):
    ts = [t for t in d.tables if [c.text.strip() for c in t.rows[0].cells][:2] == ['Part', 'Correct answer']]
    if len(ts) != 1: raise SystemExit(f'{len(ts)} key tables')
    rows = {}
    for r in ts[0].rows[1:]:
        c = r.cells
        rows[c[0].text.strip()] = r
    return ts[0], rows
