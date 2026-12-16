#!/usr/bin/env python3
"""Apply the 2026-12-12 attribution updates (Mark, P0 briefs 20261212T173318Z-P1
and 20261212T180039Z-P1) to EXISTING outputs, without re-rendering and without
any model call.

Third update (20261212T181530Z): new "Teacher Involvement" item inserted
directly after "Content & Pedagogy" (paragraph formatting and label run copied
from it); new Production & Layout text; teacher sentence in the short line.
OLD_FOOTER / OLD_PRODUCTION also match the previous texts.

Second update (20261212T180039Z): the short footer line prints no URLs; the
first mention of SeaVuria / ARES Education / CC BY-NC 4.0 is the hyperlink.
OLD_FOOTER also matches the first update's footer (URLs printed), so running
this again rewrites those lines; the full block is not touched by that rule.

Why a patch and not a re-render: a pipeline re-render re-runs the ARES link
matcher (links drift), drops the "Related topic" captions in the GS/EM/Core
units and changes Office metadata. Here only the attribution paragraphs (and
the "Source: Seavuria" picture credits) are rewritten; every other zip entry
is copied unchanged.

What it rewrites (text from config/attribution.yaml via attribution_ooxml):
  * lesson footer paragraphs (old Claude / ChatGPT-Codex / "SeaVuria and ARES."
    variants) in docx (body or footer part), pptx (Quick Check title slide)
    and Answer Key html;
  * the "Content & Pedagogy", "Production & Layout" and "Licensing & Copyright"
    paragraphs of the attribution block (label run kept as is);
  * "Source: Seavuria" -> "Source: SeaVuria";
  * "source": "Seavuria" in *_data.json (the URL paths keep the real folder
    name "Seavuria").
Names and URLs become hyperlinks; the URLs stay printed.

Usage:
  python3 scripts/patch_attribution_2026_12.py [--write] PATH [PATH ...]
Without --write it only reports what it would change.
"""
import sys as _sys
# SUPERSEDED 2026-12-16: config/attribution.yaml now has three levels and a mode
# (no lesson_footer / substrand_header list). Use scripts/patch_attribution_semifinal.py.
if __name__ == '__main__':
    _sys.exit('patch_attribution_2026_12.py is superseded: use scripts/patch_attribution_semifinal.py')
import argparse
import collections
import html
import io
import os
import re
import sys
import zipfile
from pathlib import Path
from xml.sax.saxutils import escape

sys.path.insert(0, str(Path(__file__).resolve().parent))
from attribution_ooxml import HYPERLINK_RT, docx_runs_xml, footer_segments, load  # noqa: E402

OLD_FOOTER = re.compile(
    r'^© (\d{4}) SeaVuria and ARES(?: Education)?\. Aligned with KICD objectives\. '
    r'Developed by SeaVuria; technical implementation by ARES '
    r'\(with AI assistance from (?:Claude|ChatGPT/Codex, OpenAI)\)\. '
    r'Licensed under CC BY-NC 4\.0 \(https://creativecommons\.org/licenses/by-nc/4\.0/\)\.$'
    # first 2026-12-12 update (URLs printed in the short line)
    r'|^© (\d{4}) SeaVuria \(https://www\.seavuria\.org/\) and ARES Education '
    r'\(https://areseducation\.org/\)\. Aligned with KICD objectives\. Developed by SeaVuria; '
    r'technical implementation by ARES Education \(with AI assistance\)\. '
    r'Licensed under CC BY-NC 4\.0 \(https://creativecommons\.org/licenses/by-nc/4\.0/\)\.$'
    # second 2026-12-12 update (no URLs, no teacher sentence)
    r'|^© (\d{4}) SeaVuria and ARES Education\. Aligned with KICD objectives\. Developed by SeaVuria; '
    r'technical implementation by ARES Education \(with AI assistance\)\. '
    r'Licensed under CC BY-NC 4\.0\.$')


def footer_year(m):
    return m.group(1) or m.group(2) or m.group(3)
OLD_CONTENT = ('Content & Pedagogy: Developed and adapted by the educator team at SeaVuria '
               '(registered 501(c)(3) in the United States and registered NGO in Kenya, '
               'No. 872-850A-BF11), who designed the pedagogical framework, lesson templates '
               'and exemplar lessons on which this material is based.')
OLD_PRODUCTION = re.compile(
    r'^Production & Layout: Educational design and curriculum sequencing by SeaVuria\. '
    r'Technical layout, structural formatting, and digital optimization/implementation executed '
    r'in partnership with ARES Education \(registered 501\(c\)\(3\) in the United States and Canada '
    r'\(as Afretech Aid\) and registered NGO in Kenya\), with lesson drafting and compilation '
    r'assisted by AI \((?:Claude, Anthropic|ChatGPT/Codex, OpenAI)\)\.$'
    # first 2026-12-12 update ("Lessons drafted and compiled ..." sentence)
    r'|^Production & Layout: Educational design and curriculum sequencing by SeaVuria\. '
    r'Technical layout, structural formatting, and digital optimization/implementation executed '
    r'in partnership with ARES Education \(https://areseducation\.org/; registered 501\(c\)\(3\) in the '
    r'United States and Canada \(as Afretech Aid\) and registered NGO in Kenya\)\. Lessons drafted and '
    r'compiled by ARES Education \(with AI assistance\)\.$')
TEACHER = 'Teacher Involvement'   # third update: inserted directly after Content & Pedagogy
OLD_LICENSING = re.compile(
    r'^Licensing & Copyright: © (\d{4}) SeaVuria and ARES(?: Education)?\. This work is licensed under a '
    r'Creative Commons Attribution-NonCommercial 4\.0 International License \(CC BY-NC 4\.0\)\. ')
SOURCE_OLD, SOURCE_NEW = 'Source: Seavuria', 'Source: SeaVuria'

W_P = re.compile(r'<w:p[ >].*?</w:p>', re.S)
A_P = re.compile(r'<a:p>.*?</a:p>', re.S)
W_T = re.compile(r'<w:t(?: [^>]*)?>([^<]*)</w:t>')
A_T = re.compile(r'<a:t>([^<]*)</a:t>')

stats = collections.Counter()


def text_of(xml, rx):
    return html.unescape(''.join(rx.findall(xml)))


def header_text(label, year):
    for h in load(year)['header']:
        if h['label'] == label:
            return h['text']
    raise KeyError(label)


class Rels:
    """One part's relationships file: reuse/add external hyperlinks."""

    def __init__(self, xml):
        self.xml = xml or ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
                           '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
                           '</Relationships>')
        self.created = xml is None
        self.changed = False
        self.n = 0

    def ids(self):
        return set(re.findall(r'Id="([^"]+)"', self.xml))

    def get(self, url):
        for m in re.finditer(r'<Relationship [^>]*/>', self.xml):
            r = m.group(0)
            if f'Target="{escape(url)}"' in r and HYPERLINK_RT in r and 'TargetMode="External"' in r:
                return re.search(r'Id="([^"]+)"', r).group(1)
        existing = self.ids()
        while True:
            self.n += 1
            rid = f'rIdAttr{self.n}'
            if rid not in existing:
                break
        self.xml = self.xml.replace('</Relationships>',
                                    f'<Relationship Id="{rid}" Type="{HYPERLINK_RT}" Target="{escape(url)}" '
                                    f'TargetMode="External"/></Relationships>')
        self.changed = True
        return rid

    def drop_unused(self, candidates, part_xml):
        for rid in candidates:
            if f'r:id="{rid}"' in part_xml:
                continue
            new = re.sub(r'<Relationship [^>]*Id="%s"[^>]*/>' % re.escape(rid), '', self.xml)
            if new != self.xml:
                self.xml, self.changed = new, True


def plain_rpr(run_xml):
    m = re.search(r'<w:rPr>.*?</w:rPr>', run_xml, re.S)
    return m.group(0) if m else ''


def patch_docx_part(xml, rels, kind):
    removed = set()
    insert_teacher = f'{TEACHER}: ' not in xml   # idempotent: insert once per part

    def para(m):
        p = m.group(0)
        t = text_of(p, W_T)
        ppr = (re.match(r'<w:p(?: [^>]*)?>(<w:pPr>.*?</w:pPr>|<w:pPr/>)?', p, re.S).group(1) or '')
        popen = re.match(r'<w:p(?: [^>]*)?>', p).group(0)
        runs = re.findall(r'<w:r>.*?</w:r>|<w:r [^>]*>.*?</w:r>', re.sub(r'<w:hyperlink\b.*?</w:hyperlink>', '', p, flags=re.S), re.S)
        fm = OLD_FOOTER.match(t)
        if fm:
            stats[f'{kind}:footer'] += 1
            removed.update(re.findall(r'r:id="([^"]+)"', p))
            body = docx_runs_xml(None, plain_rpr(runs[0]), rels.get, segments=footer_segments(footer_year(fm)))
            return f'{popen}{ppr}{body}</w:p>'
        if (insert_teacher and t == 'Content & Pedagogy: ' + header_text('Content & Pedagogy', None)):
            first = runs[0]
            if text_of(first, W_T) != 'Content & Pedagogy: ':
                raise ValueError(f'unexpected label run in {kind}: {text_of(first, W_T)!r}')
            stats[f'{kind}:header:{TEACHER} inserted'] += 1
            label_run = first.replace('>Content &amp; Pedagogy: <', f'>{TEACHER}: <')
            if label_run == first:
                raise ValueError('label run text not found')
            body_rpr = plain_rpr(runs[1]) if len(runs) > 1 else ''
            body = docx_runs_xml(header_text(TEACHER, None), body_rpr, rels.get)
            return p + f'{popen}{ppr}{label_run}{body}</w:p>'
        for label, ok, yr in (('Content & Pedagogy', t == OLD_CONTENT, None),
                              ('Production & Layout', bool(OLD_PRODUCTION.match(t)), None),
                              ('Licensing & Copyright', bool(OLD_LICENSING.match(t)),
                               (OLD_LICENSING.match(t) or [None, None])[1])):
            if ok and t == f'{label}: ' + header_text(label, yr):
                ok = False   # already the current text: leave the full block untouched
            if ok:
                first = runs[0]
                if text_of(first, W_T) != f'{label}: ':
                    raise ValueError(f'unexpected label run in {kind}: {text_of(first, W_T)!r}')
                stats[f'{kind}:header:{label}'] += 1
                removed.update(re.findall(r'r:id="([^"]+)"', p))
                body_rpr = plain_rpr(runs[1]) if len(runs) > 1 else plain_rpr(first).replace('<w:b/>', '').replace('<w:bCs/>', '')
                body = docx_runs_xml(header_text(label, yr), body_rpr, rels.get, )
                return f'{popen}{ppr}{first}{body}</w:p>'
        if SOURCE_OLD in t:
            if t != SOURCE_OLD:
                raise ValueError(f'"{SOURCE_OLD}" inside other text: {t[:120]!r}')
            new = p.replace(f'>{SOURCE_OLD}</w:t>', f'>{SOURCE_NEW}</w:t>')
            if new == p:
                raise ValueError('Source credit split across runs')
            stats[f'{kind}:source'] += 1
            return new
        return p

    out = W_P.sub(para, xml)
    rels.drop_unused(removed, out)
    return out


def patch_pptx_slide(xml, rels):
    removed = set()

    def para(m):
        p = m.group(0)
        fm = OLD_FOOTER.match(text_of(p, A_T))
        if not fm:
            return p
        stats['pptx:footer'] += 1
        removed.update(re.findall(r'r:id="([^"]+)"', p))
        ppr = re.search(r'<a:pPr[^>]*/>|<a:pPr[^>]*>.*?</a:pPr>', p, re.S)
        ppr = ppr.group(0) if ppr else ''
        runs = re.findall(r'<a:r>.*?</a:r>', p, re.S)
        plain = next(r for r in runs if 'hlinkClick' not in r)
        rpr = re.search(r'<a:rPr[^>]*>.*?</a:rPr>|<a:rPr[^>]*/>', plain, re.S).group(0)
        link_tpl = next((r for r in runs if 'hlinkClick' in r), None)
        if link_tpl:
            lrpr = re.search(r'<a:rPr[^>]*>.*?</a:rPr>', link_tpl, re.S).group(0)
        else:
            raise ValueError('no link run template in pptx footer')
        end = re.search(r'<a:endParaRPr[^>]*/>', p)
        parts = []
        for seg, url in footer_segments(footer_year(fm)):
            r = re.sub(r'r:id="[^"]+"', f'r:id="{rels.get(url)}"', lrpr) if url else rpr
            parts.append(f'<a:r>{r}<a:t>{escape(seg)}</a:t></a:r>')
        return '<a:p>' + ppr + ''.join(parts) + (end.group(0) if end else '') + '</a:p>'

    out = A_P.sub(para, xml)
    rels.drop_unused(removed, out)
    return out


def rels_name(part):
    d, f = part.rsplit('/', 1)
    return f'{d}/_rels/{f}.rels'


def patch_zip(path, write):
    with zipfile.ZipFile(path) as z:
        infos = z.infolist()
        data = {i.filename: z.read(i.filename) for i in infos}
    is_pptx = path.suffix == '.pptx'
    changed = {}
    for name in list(data):
        if is_pptx:
            if not re.match(r'ppt/slides/slide\d+\.xml$', name):
                continue
        elif not re.match(r'word/(document|footer\d*|header\d*)\.xml$', name):
            continue
        xml = data[name].decode('utf-8')
        if not (OLD_FOOTER.pattern and ('Aligned with KICD' in xml or 'Seavuria' in xml
                                         or 'Content &amp; Pedagogy' in xml or 'Licensing &amp; Copyright' in xml)):
            continue
        rn = rels_name(name)
        rels = Rels(data[rn].decode('utf-8') if rn in data else None)
        new = patch_pptx_slide(xml, rels) if is_pptx else patch_docx_part(xml, rels, path.suffix[1:])
        if new != xml:
            changed[name] = new.encode('utf-8')
            if rels.changed:
                changed[rn] = rels.xml.encode('utf-8')
    if changed and write:
        buf = io.BytesIO()
        with zipfile.ZipFile(buf, 'w') as out:
            for i in infos:
                out.writestr(i, changed.get(i.filename, data[i.filename]), compress_type=i.compress_type)
            for name in changed:
                if name not in data:   # new rels part (footer had none)
                    zi = zipfile.ZipInfo(name, date_time=infos[0].date_time)
                    zi.compress_type = zipfile.ZIP_DEFLATED
                    out.writestr(zi, changed[name])
        path.write_bytes(buf.getvalue())
    return bool(changed)


def patch_html(path, write):
    s = path.read_text(encoding='utf-8')

    def para(m):
        fm = OLD_FOOTER.match(html.unescape(re.sub(r'<[^>]+>', '', m.group(2))))
        if not fm:
            return m.group(0)
        stats['html:footer'] += 1
        body = ''.join(f'<a href="{url}">{escape(seg)}</a>' if url else escape(seg)
                       for seg, url in footer_segments(footer_year(fm)))
        return m.group(1) + body + m.group(3)

    new = re.sub(r'(<p class="attr">)(.*?)(</p>)', para, s, flags=re.S)
    if new != s and write:
        path.write_text(new, encoding='utf-8')
    return new != s


def patch_json(path, write):
    s = path.read_text(encoding='utf-8')
    n = s.count('"source": "Seavuria"')
    if n:
        stats['json:source'] += n
        if write:
            path.write_text(s.replace('"source": "Seavuria"', '"source": "SeaVuria"'), encoding='utf-8')
    return bool(n)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--write', action='store_true')
    ap.add_argument('paths', nargs='+')
    a = ap.parse_args()
    files_changed = collections.Counter()
    for root in a.paths:
        root = Path(root)
        files = [root] if root.is_file() else sorted(p for p in root.rglob('*') if p.is_file())
        for p in files:
            ext = p.suffix.lower()
            if ext in ('.docx', '.pptx'):
                ch = patch_zip(p, a.write)
            elif ext == '.html' and 'AnswerKey' in p.name:
                ch = patch_html(p, a.write)
            elif p.name.endswith('_data.json'):
                ch = patch_json(p, a.write)
            else:
                continue
            if ch:
                files_changed[re.sub(r'^.*_(?:L\d+_)?', '', p.name)] += 1
    print('files changed by type' + ('' if a.write else ' (dry run)') + ':')
    for k, v in sorted(files_changed.items()):
        print(f'  {v:5d}  {k}')
    print('paragraphs/fields rewritten:')
    for k, v in sorted(stats.items()):
        print(f'  {v:5d}  {k}')


if __name__ == '__main__':
    main()
