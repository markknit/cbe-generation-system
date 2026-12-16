#!/usr/bin/env python3
""""admission number" -> "assessment ID" in pre/post .docx sets that are NOT
rebuilt by a builder (science v1/v2 sets, incl. the 13 re-lettered in place,
and the superseded Mathematics Indices v1/v2), in place
(data/REGENERATION_PLAN_2026-12-15.md section 3a; P0 brief 20261216T072236Z-P1).

Replacements (case-sensitive, in document / header / footer parts, across runs):
  "Admission no.:"            -> "Assessment ID:"     (answer sheet field)
  "Admission no."             -> "Assessment ID"
  "Admission numbers matter"  -> "Assessment IDs matter"   (teacher guide)
  "admission numbers"         -> "assessment IDs"
  "admission number"          -> "assessment ID"       (booklet last line, guide settle line, build log notes)
Only text changes; the run that holds the start of a match keeps its format.
Booklet, sheet and guide of one set are patched together, so they agree.

Usage: venv/bin/python scripts/patch_prepost_assessment_id.py [--write] DIR [DIR ...]
"""
import argparse
import collections
import re
import sys
import zipfile
from pathlib import Path

from lxml import etree

W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
REPL = [('Admission no.:', 'Assessment ID:'), ('Admission no.', 'Assessment ID'),
        ('Admission numbers matter', 'Assessment IDs matter'), ('admission numbers', 'assessment IDs'),
        ('admission number', 'assessment ID')]
RX = re.compile('|'.join(re.escape(o) for o, _ in REPL))
NEW = dict(REPL)


def fix_paragraph(p):
    ts = list(p.iter(W + 't'))
    full = ''.join(t.text or '' for t in ts)
    hits = list(RX.finditer(full))
    if not hits:
        return []
    # char offset -> (t index, offset)
    spans, pos = [], 0
    for t in ts:
        n = len(t.text or '')
        spans.append((pos, pos + n))
        pos += n
    texts = [t.text or '' for t in ts]
    for m in reversed(hits):
        a, b = m.start(), m.end()
        ia = next(i for i, (s, e) in enumerate(spans) if s <= a < e)
        ib = next(i for i, (s, e) in enumerate(spans) if s < b <= e)
        sa, sb = spans[ia][0], spans[ib][0]
        if ia == ib:
            texts[ia] = texts[ia][:a - sa] + NEW[m.group(0)] + texts[ia][b - sa:]
        else:
            texts[ia] = texts[ia][:a - sa] + NEW[m.group(0)]
            for k in range(ia + 1, ib):
                texts[k] = ''
            texts[ib] = texts[ib][b - sb:]
    for t, x in zip(ts, texts):
        t.text = x
        if x != x.strip():
            t.set('{http://www.w3.org/XML/1998/namespace}space', 'preserve')
    return [m.group(0) for m in hits]


def patch(path, write):
    z = zipfile.ZipFile(path)
    new, found = {}, []
    for n in z.namelist():
        if not re.match(r'word/(document|header\d*|footer\d*)\.xml$', n):
            continue
        root = etree.fromstring(z.read(n))
        hits = [h for p in root.iter(W + 'p') for h in fix_paragraph(p)]
        if hits:
            found += hits
            new[n] = etree.tostring(root, xml_declaration=True, encoding='UTF-8', standalone=True)
    if write and new:
        tmp = path.with_suffix('.docx.tmp')
        with zipfile.ZipFile(tmp, 'w') as out:
            for info in z.infolist():
                out.writestr(info, new.get(info.filename) or z.read(info.filename))
        z.close()
        tmp.replace(path)
    return found


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--write', action='store_true')
    ap.add_argument('dirs', nargs='+')
    a = ap.parse_args()
    tally, files = collections.Counter(), 0
    for d in map(Path, a.dirs):
        for f in sorted(d.glob('*.docx')):
            hits = patch(f, a.write)
            files += bool(hits)
            tally.update(hits)
    print(f'{"WROTE" if a.write else "DRY RUN"}: {files} files changed')
    for k, v in tally.most_common():
        print(f'  {v:5d}  {k!r}')


if __name__ == '__main__':
    sys.exit(main())
