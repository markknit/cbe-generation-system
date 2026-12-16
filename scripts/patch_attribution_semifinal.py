#!/usr/bin/env python3
"""Apply the three-level attribution (config/attribution.yaml, current mode) to
EXISTING .docx outputs in place, without re-rendering (P0 brief
20261216T072236Z-P1, semi-final set).

Used for the outputs that must not be rebuilt from source:
  * GS / Essential / Core Maths modules (43): a pipeline re-render re-runs the
    link matcher (links drift) and drops the "Related topic" captions
    (data/REGENERATION_PLAN_2026-12-15.md section 3);
  * science pre/post sets v1/v2 (template-built, 13 re-lettered in place).
Every zip entry other than the edited parts is copied byte for byte.

What it does to each .docx:
  * body: removes the old full block ("ATTRIBUTION AND LICENSING" heading and
    its labelled items, and the empty spacer before it) and every old short
    line ("© ... Aligned with KICD objectives. ..." paragraphs);
  * Lesson Sequence (*_CBE_LessonSequence.docx): inserts the Level 2 header
    lines after the title and subtitle (as generators/lib/attribution.js does);
  * every other file: Level 3 footer in the default Word footer of the first
    section. An old footer line is rewritten in its paragraph (run format and
    any PAGE field kept): old short line -> footer; "© ... CC BY-NC 4.0 ...
    Page" -> footer + " · Page N"; "SeaVuria Science Pre/Post Assessment · X"
    -> footer + " · X". An empty footer gets the line; a file with no footer
    gets a new footer part.
Names are hyperlinks (first mention), as attribution_ooxml.footer_segments().

Usage: python3 scripts/patch_attribution_semifinal.py [--write] PATH [PATH ...]
(needs lxml: run with venv/bin/python or PYTHONPATH=/tmp/p1cfu/pylib).
Without --write it reports what it would change.
"""
import argparse
import collections
import copy
import re
import sys
import zipfile
from pathlib import Path

from lxml import etree

sys.path.insert(0, str(Path(__file__).resolve().parent))
from attribution_ooxml import LINK_COLOR, footer_segments, header_segments, load  # noqa: E402

W_NS = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
R_NS = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'
PR_NS = 'http://schemas.openxmlformats.org/package/2006/relationships'
CT_NS = 'http://schemas.openxmlformats.org/package/2006/content-types'
HL_RT = R_NS + '/hyperlink'
FT_RT = R_NS + '/footer'
FT_CT = 'application/vnd.openxmlformats-officedocument.wordprocessingml.footer+xml'
W = '{%s}' % W_NS
NSMAP = {'w': W_NS, 'r': R_NS}
LABELS = ('Curriculum Alignment: ', 'Content & Pedagogy: ', 'Teacher Involvement: ',
          'Production & Layout: ', 'Licensing & Copyright: ')
A = load()
FOOTER = A['footer']
SCIENCE_PREFIX = re.compile(r'^SeaVuria Science Pre/Post Assessment\s+·\s+')


def text(el):
    return ''.join(t.text or '' for t in el.iter(W + 't'))


def is_old_short(t):
    return t.startswith('©') and 'Aligned with KICD objectives' in t


class Rels:
    def __init__(self, data):
        self.root = etree.fromstring(data) if data else etree.Element('{%s}Relationships' % PR_NS, nsmap={None: PR_NS})
        self.changed = False

    def ids(self):
        return {r.get('Id') for r in self.root}

    def add(self, rtype, target, external=False):
        for r in self.root:
            if r.get('Type') == rtype and r.get('Target') == target and (r.get('TargetMode') == 'External') == external:
                return r.get('Id')
        n, ids = 1, self.ids()
        while f'rIdA{n}' in ids:
            n += 1
        e = etree.SubElement(self.root, '{%s}Relationship' % PR_NS)
        e.set('Id', f'rIdA{n}')
        e.set('Type', rtype)
        e.set('Target', target)
        if external:
            e.set('TargetMode', 'External')
        self.changed = True
        return f'rIdA{n}'

    def target(self, rid):
        for r in self.root:
            if r.get('Id') == rid:
                return r.get('Target')
        return None

    def bytes(self):
        return etree.tostring(self.root, xml_declaration=True, encoding='UTF-8', standalone=True)


def make_runs(segments, rpr, rels):
    """[w:r / w:hyperlink] elements for segments, base run properties rpr (element or None)."""
    out = []
    for seg, url in segments:
        r = etree.Element(W + 'r')
        p = copy.deepcopy(rpr) if rpr is not None else etree.Element(W + 'rPr')
        if url:
            for tag in ('color', 'u'):
                for x in p.findall(W + tag):
                    p.remove(x)
            c = etree.Element(W + 'color'); c.set(W + 'val', LINK_COLOR)
            sz = p.find(W + 'sz')
            (sz.addprevious(c) if sz is not None else p.append(c))
            u = etree.SubElement(p, W + 'u'); u.set(W + 'val', 'single'); u.set(W + 'color', LINK_COLOR)
        if len(p):
            r.append(p)
        t = etree.SubElement(r, W + 't'); t.text = seg
        t.set('{http://www.w3.org/XML/1998/namespace}space', 'preserve')
        if url:
            h = etree.Element(W + 'hyperlink', nsmap=NSMAP)
            h.set('{%s}id' % R_NS, rels.add(HL_RT, url, external=True))
            h.set(W + 'history', '1')
            h.append(r)
            out.append(h)
        else:
            out.append(r)
    return out


def rewrite_paragraph(p, segments, rels, keep_fields=False):
    """Replace p's text runs with segments (format from its first text run); keep pPr and,
    if keep_fields, the field runs (fldChar/instrText) after the new text."""
    first = next((r for r in p.iter(W + 'r') if r.find(W + 't') is not None), None)
    rpr = first.find(W + 'rPr') if first is not None else None
    rpr = copy.deepcopy(rpr) if rpr is not None else None
    fields = [r for r in p.findall(W + 'r') if r.find(W + 'fldChar') is not None or r.find(W + 'instrText') is not None] \
        if keep_fields else []
    for ch in list(p):
        if ch.tag != W + 'pPr':
            p.remove(ch)
    for e in make_runs(segments, rpr, rels):
        p.append(e)
    for f in fields:
        if f.find(W + 'rPr') is None and rpr is not None:
            f.insert(0, copy.deepcopy(rpr))
        p.append(f)


def footer_paragraph_xml():
    return etree.fromstring(
        f'<w:p xmlns:w="{W_NS}"><w:pPr><w:jc w:val="center"/></w:pPr>'
        f'<w:r><w:rPr><w:rFonts w:ascii="Arial" w:hAnsi="Arial"/><w:color w:val="666666"/><w:sz w:val="14"/></w:rPr>'
        f'<w:t>x</w:t></w:r></w:p>')


def patch_footer_part(root, rels):
    """Rewrite / fill the footer part. Returns a change label or None."""
    paras = root.findall('.//' + W + 'p')
    for p in paras:
        t = text(p).strip()
        if t == FOOTER or t.startswith(FOOTER + ' · '):
            return None
        if is_old_short(t):
            rewrite_paragraph(p, footer_segments(), rels)
            return 'footer: old short line'
        if t.startswith('©') and 'CC BY-NC 4.0' in t:
            rewrite_paragraph(p, footer_segments() + [(' · Page ', None)], rels, keep_fields=True)
            return 'footer: old licence + page'
        m = SCIENCE_PREFIX.match(t)
        if m:
            rest = re.sub(r'\s+·\s+', ' · ', t[m.end():]).strip()
            rewrite_paragraph(p, footer_segments() + [(' · ' + rest, None)], rels, keep_fields=True)
            return 'footer: science line'
    if all(not text(p).strip() for p in paras):
        if paras:
            p = paras[0]
            if p.find(W + 'r') is None:
                p.append(footer_paragraph_xml().find(W + 'r'))
            rewrite_paragraph(p, footer_segments(), rels)
        else:
            p = footer_paragraph_xml(); root.append(p); rewrite_paragraph(p, footer_segments(), rels)
        return 'footer: filled empty footer'
    raise ValueError(f'footer has unknown text: {[text(p) for p in paras][:2]}')


def rels_name(part):
    d, f = part.rsplit('/', 1)
    return f'{d}/_rels/{f}.rels'


def patch_docx(path, write):
    z = zipfile.ZipFile(path)
    names = z.namelist()
    new = {}
    changes = []
    doc = etree.fromstring(z.read('word/document.xml'))
    drels = Rels(z.read('word/_rels/document.xml.rels'))
    body = doc.find(W + 'body')
    kids = list(body)
    # 1. old block + old short lines
    i = 0
    while i < len(kids):
        k = kids[i]
        t = text(k).strip() if k.tag == W + 'p' else ''
        if t == 'ATTRIBUTION AND LICENSING':
            j = i + 1
            while j < len(kids) and kids[j].tag == W + 'p' and text(kids[j]).startswith(LABELS):
                j += 1
            if i > 0 and kids[i - 1].tag == W + 'p' and not text(kids[i - 1]).strip() and kids[i - 1].find('.//' + W + 'br') is None:
                body.remove(kids[i - 1])
            for x in kids[i:j]:
                body.remove(x)
            changes.append(f'removed old block ({j - i} paragraphs)')
            kids = list(body)
            continue
        if k.tag == W + 'p' and is_old_short(t):
            body.remove(k)
            changes.append('removed old short line')
            kids = list(body)
            continue
        i += 1
    if any(text(k).startswith(LABELS) for k in body.findall(W + 'p')):
        raise ValueError('labelled block item left after removal')
    is_ls = '_CBE_LessonSequence' in path.name
    if is_ls:
        texts = [text(k) for k in body.findall(W + 'p')]
        if A['header_lines'][0] not in texts:
            anchor = list(body)[1]
            if anchor.tag != W + 'p':
                raise ValueError('LS: second body element is not the subtitle paragraph')
            seen_paras = []
            for n, segs in enumerate(header_segments()):
                p = etree.Element(W + 'p')
                ppr = etree.SubElement(p, W + 'pPr')
                sp = etree.SubElement(ppr, W + 'spacing')
                sp.set(W + 'before', '80' if n == 0 else '0')
                sp.set(W + 'after', '120' if n == len(A['header_lines']) - 1 else '40')
                rpr = etree.fromstring(f'<w:rPr xmlns:w="{W_NS}"><w:rFonts w:ascii="Arial" w:cs="Arial" w:eastAsia="Arial" '
                                       f'w:hAnsi="Arial"/><w:color w:val="333333"/><w:sz w:val="17"/><w:szCs w:val="17"/></w:rPr>')
                for e in make_runs(segs, rpr, drels):
                    p.append(e)
                seen_paras.append(p)
            for p in reversed(seen_paras):
                anchor.addnext(p)
            changes.append('inserted Level 2 header')
    else:
        sects = doc.findall('.//' + W + 'sectPr')
        first = sects[0]
        ref = next((r for r in first.findall(W + 'footerReference') if r.get(W + 'type') == 'default'), None)
        if ref is None:
            n = 1
            while f'word/footer{n}.xml' in names or f'word/footer{n}.xml' in new:
                n += 1
            part = f'word/footer{n}.xml'
            froot = etree.Element(W + 'ftr', nsmap=NSMAP)
            frels = Rels(None)
            p = footer_paragraph_xml(); froot.append(p)
            rewrite_paragraph(p, footer_segments(), frels)
            rid = drels.add(FT_RT, f'footer{n}.xml')
            for s in sects:
                if not any(r.get(W + 'type') == 'default' for r in s.findall(W + 'footerReference')):
                    fr = etree.Element(W + 'footerReference')
                    fr.set(W + 'type', 'default'); fr.set('{%s}id' % R_NS, rid)
                    hrefs = s.findall(W + 'headerReference')
                    (hrefs[-1].addnext(fr) if hrefs else s.insert(0, fr))
            new[part] = etree.tostring(froot, xml_declaration=True, encoding='UTF-8', standalone=True)
            if frels.changed:
                new[rels_name(part)] = frels.bytes()
            ct = etree.fromstring(z.read('[Content_Types].xml'))
            if not any(o.get('PartName') == '/' + part for o in ct):
                o = etree.SubElement(ct, '{%s}Override' % CT_NS)
                o.set('PartName', '/' + part); o.set('ContentType', FT_CT)
            new['[Content_Types].xml'] = etree.tostring(ct, xml_declaration=True, encoding='UTF-8', standalone=True)
            changes.append('added footer part')
        else:
            part = 'word/' + drels.target(ref.get('{%s}id' % R_NS))
            froot = etree.fromstring(z.read(part))
            rn = rels_name(part)
            frels = Rels(z.read(rn) if rn in names else None)
            what = patch_footer_part(froot, frels)
            if what:
                new[part] = etree.tostring(froot, xml_declaration=True, encoding='UTF-8', standalone=True)
                if frels.changed:
                    new[rn] = frels.bytes()
                changes.append(what)
    if changes and any(c.startswith(('removed', 'inserted', 'added')) for c in changes):
        new['word/document.xml'] = etree.tostring(doc, xml_declaration=True, encoding='UTF-8', standalone=True)
    if drels.changed:
        new['word/_rels/document.xml.rels'] = drels.bytes()
    if write and new:
        tmp = path.with_suffix('.docx.tmp')
        with zipfile.ZipFile(tmp, 'w') as out:
            for info in z.infolist():
                data = new.pop(info.filename, None)
                out.writestr(info, data if data is not None else z.read(info.filename))
            for name, data in new.items():   # new parts
                zi = zipfile.ZipInfo(name, date_time=z.infolist()[0].date_time)
                zi.compress_type = zipfile.ZIP_DEFLATED
                out.writestr(zi, data)
        z.close()
        tmp.replace(path)
    return changes


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--write', action='store_true')
    ap.add_argument('paths', nargs='+')
    a = ap.parse_args()
    files = []
    for r in map(Path, a.paths):
        files += [r] if r.is_file() else sorted(f for f in r.rglob('*.docx') if not f.name.startswith('~$'))
    tally, errs = collections.Counter(), []
    for f in files:
        try:
            ch = patch_docx(f, a.write)
        except Exception as e:   # report, keep going
            errs.append((f, repr(e)))
            continue
        tally.update(ch or ['unchanged'])
    print(f'{"WROTE" if a.write else "DRY RUN"}: {len(files)} docx')
    for k, v in tally.most_common():
        print(f'  {v:5d}  {k}')
    for f, e in errs:
        print(f'  ERROR {f}: {e}')
    sys.exit(1 if errs else 0)


if __name__ == '__main__':
    main()
