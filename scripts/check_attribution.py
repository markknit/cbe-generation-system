#!/usr/bin/env python3
"""Check rendered outputs against config/attribution.yaml (2026-12-12 rules,
second update: P0 brief 20261212T180039Z, links inside the names).

For every .docx / .pptx / .html / .pdf under the given paths:
  * visible text has 0 hits for "Claude", "Anthropic", "ChatGPT", "OpenAI"
    inside attribution text, and 0 hits for the misspelling "Seavuria"
    (case-sensitive) anywhere in visible text;
  * a file with the full attribution block prints both organisation URLs and
    the licence URL (PDF: exactly once each per block, i.e. not in footers);
  * every short footer line equals lesson_footer (any year), prints no URL,
    and (docx/pptx/html) its hyperlinks are exactly the first mention of
    SeaVuria, ARES Education and CC BY-NC 4.0, each to its own URL;
  * a footer-only PDF prints neither organisation URL;
  * (third update, P0 brief 20261212T181530Z) every full block has
    "Teacher Involvement" directly after "Content & Pedagogy" and the current
    Production & Layout text (docx: paragraph order and exact text; PDF: the
    three items appear consecutively, once per block); every short line has
    the teacher sentence;
  * docx/pptx: every hyperlink r:id in a part resolves in that part's rels,
    and the attribution URLs are hyperlink targets (relationships check).
Hyperlink targets and resource URLs are not visible text, so ARES paths such
as http://ares.local/modules/Seavuria/... (the real folder name) are allowed.

Usage: python3 scripts/check_attribution.py PATH [PATH ...]   (exit 1 on any FAIL)
"""
import collections
import html
import re
import subprocess
import sys
import zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from attribution_ooxml import footer_segments, load  # noqa: E402

A = load()
ORG_URLS = [o['url'] for o in A['organisations']]
URLS = ORG_URLS + [A['license']['url']]
MARKERS = ('Aligned with KICD objectives', 'Licensing & Copyright', 'Production & Layout')
BLOCK = ('Licensing & Copyright', 'Production & Layout')
TOOLS = re.compile(r'Claude|Anthropic|ChatGPT|OpenAI')
FOOTER_RX = re.compile('^' + re.escape(A['footer']).replace(re.escape(A['year']), r'\d{4}', 1) + '$')
HDR = {h['label']: f"{h['label']}: {h['text']}" for h in A['header']}
TEACHER = 'Teacher Involvement'
TEACHER_SENTENCE = [h['text'] for h in A['header'] if h['label'] == TEACHER][0]
assert TEACHER_SENTENCE in A['footer'], 'lesson_footer lacks the teacher sentence'
PDF_RUN = re.sub(r'\s+', '', HDR['Content & Pedagogy'] + HDR[TEACHER] + HDR['Production & Layout'])
FOOTER_LINKS = [(t, u) for t, u in footer_segments() if u]   # expected (text, url), in order


def ooxml_text(z, parts):
    paras = []
    for n in parts:
        x = z.read(n).decode('utf-8', 'ignore')
        for p in re.findall(r'<w:p[ >].*?</w:p>|<a:p>.*?</a:p>', x, re.S):
            paras.append(html.unescape(''.join(re.findall(r'<(?:w|a):t(?: [^>]*)?>([^<]*)<', p))))
    return paras


def part_rels(z, n):
    d, f = n.rsplit('/', 1)
    rn = f'{d}/_rels/{f}.rels'
    rels = z.read(rn).decode('utf-8', 'ignore') if rn in z.namelist() else ''
    return {re.search(r'Id="([^"]+)"', r).group(1): html.unescape(re.search(r'Target="([^"]+)"', r).group(1))
            for r in re.findall(r'<Relationship [^>]*/>', rels)}


def footer_links_ooxml(z, parts):
    """[(paragraph text, [(link text, url)])] for every short footer paragraph."""
    out = []
    for n in parts:
        x = z.read(n).decode('utf-8', 'ignore')
        rels = part_rels(z, n)
        for p in re.findall(r'<w:p[ >].*?</w:p>|<a:p>.*?</a:p>', x, re.S):
            t = html.unescape(''.join(re.findall(r'<(?:w|a):t(?: [^>]*)?>([^<]*)<', p)))
            if 'Aligned with KICD objectives' not in t:
                continue
            links = []
            for m in re.finditer(r'<w:hyperlink [^>]*r:id="([^"]+)"[^>]*>(.*?)</w:hyperlink>', p, re.S):
                links.append((html.unescape(''.join(re.findall(r'<w:t(?: [^>]*)?>([^<]*)<', m.group(2)))), rels.get(m.group(1))))
            for m in re.finditer(r'<a:r>(.*?)</a:r>', p, re.S):
                h = re.search(r'<a:hlinkClick [^>]*r:id="([^"]+)"', m.group(1))
                if h:
                    links.append((html.unescape(''.join(re.findall(r'<a:t>([^<]*)<', m.group(1)))), rels.get(h.group(1))))
            out.append((t, links))
    return out


def footer_links_html(s):
    out = []
    for p in re.findall(r'<p class="attr">(.*?)</p>', s, re.S):
        links = [(html.unescape(t), u) for u, t in re.findall(r'<a href="([^"]+)">([^<]*)</a>', p)]
        out.append((html.unescape(re.sub(r'<[^>]+>', '', p)), links))
    return out


def check_footers(footers):
    fails = []
    for t, links in footers:
        if not FOOTER_RX.match(t):
            fails.append(f'footer text differs from lesson_footer: {t[:90]!r}')
        if TEACHER_SENTENCE not in t:
            fails.append('teacher sentence missing from footer line')
        if 'http' in t:
            fails.append('URL printed in footer line')
        if links != FOOTER_LINKS:
            fails.append(f'footer links {links} != first mentions {FOOTER_LINKS}')
    return sorted(set(fails))


def check_links(z, parts):
    errs, targets = [], set()
    names = set(z.namelist())
    for n in parts:
        x = z.read(n).decode('utf-8', 'ignore')
        rids = set(re.findall(r'r:id="([^"]+)"', x))
        d, f = n.rsplit('/', 1)
        rn = f'{d}/_rels/{f}.rels'
        rels = z.read(rn).decode('utf-8', 'ignore') if rn in names else ''
        have = {}
        for r in re.findall(r'<Relationship [^>]*/>', rels):
            have[re.search(r'Id="([^"]+)"', r).group(1)] = re.search(r'Target="([^"]+)"', r).group(1)
        for rid in rids:
            if rid not in have:
                errs.append(f'{n}: dangling r:id {rid}')
            else:
                targets.add(html.unescape(have[rid]))
    return errs, targets


def check_block_paras(paras):
    """docx/pptx paragraphs: Teacher Involvement right after Content & Pedagogy; P&L current."""
    fails = []
    for i, t in enumerate(paras):
        if t.startswith('Content & Pedagogy: '):
            if i + 1 >= len(paras) or paras[i + 1] != HDR[TEACHER]:
                fails.append('Teacher Involvement not directly after Content & Pedagogy')
        if t.startswith(f'{TEACHER}: ') and t != HDR[TEACHER]:
            fails.append('Teacher Involvement text differs from yaml')
        if t.startswith('Production & Layout: ') and t != HDR['Production & Layout']:
            fails.append('Production & Layout text differs from yaml')
    if sum(t.startswith('Content & Pedagogy: ') for t in paras) != sum(t == HDR[TEACHER] for t in paras):
        fails.append('Teacher Involvement count != Content & Pedagogy count')
    return sorted(set(fails))


def check(path):
    p = Path(path)
    ext = p.suffix.lower()
    fails = []
    linked = None
    if ext in ('.docx', '.pptx'):
        z = zipfile.ZipFile(p)
        rx = r'ppt/slides/slide\d+\.xml$' if ext == '.pptx' else r'word/(document|footer\d*|header\d*)\.xml$'
        parts = [n for n in z.namelist() if re.match(rx, n)]
        paras = ooxml_text(z, parts)
        errs, linked = check_links(z, parts)
        fails += errs + check_footers(footer_links_ooxml(z, parts)) + check_block_paras(paras)
    elif ext == '.html':
        s = p.read_text(encoding='utf-8', errors='ignore')
        paras = [html.unescape(re.sub(r'<[^>]+>', '', s))]
        linked = set(re.findall(r'href="([^"]+)"', s))
        fails += check_footers(footer_links_html(s))
    elif ext == '.pdf':
        out = subprocess.run(['pdftotext', '-raw', str(p), '-'], capture_output=True).stdout.decode('utf-8', 'ignore')
        paras = [re.sub(r'\s+', ' ', out)]
    else:
        return None
    text = '\n'.join(paras)
    carries = any(m in text for m in MARKERS)
    if 'Seavuria' in text:
        fails.append('"Seavuria" in visible text')
    attr_paras = [t for t in paras if any(m in t for m in MARKERS + ('©',))] if ext != '.pdf' else paras
    if any(TOOLS.search(t) for t in attr_paras if ('Aligned with KICD' in t or 'Production & Layout' in t or ext == '.pdf')):
        hits = sorted(set(m.group(0) for t in attr_paras for m in TOOLS.finditer(t)))
        fails.append('AI tool name in attribution text: ' + ', '.join(hits))
    if carries:
        flat = re.sub(r'\s+', '', text) if ext == '.pdf' else text
        has_block = any(m in text for m in BLOCK)
        if has_block:
            for u in URLS:
                if u not in flat:
                    fails.append(f'URL not printed in full block: {u}')
        if ext == '.pdf':
            blocks = flat.count('Licensing&Copyright:')
            if flat.count(PDF_RUN) != blocks:
                fails.append(f'Content/Teacher/Production run found {flat.count(PDF_RUN)}x, expected {blocks}')
            if TEACHER_SENTENCE.replace(' ', '') not in flat:
                fails.append('teacher sentence missing')
            for u in ORG_URLS:
                if flat.count(u) != blocks:
                    fails.append(f'{u} printed {flat.count(u)}x, expected {blocks} (full block only)')
        if '(with AI assistance)' not in (re.sub(r'\s+', ' ', text)):
            fails.append('"(with AI assistance)" missing')
        if linked is not None:
            for u in URLS:
                if u not in linked:
                    fails.append(f'not a hyperlink target: {u}')
    return p, carries, fails


def main():
    files = []
    for root in sys.argv[1:]:
        r = Path(root)
        files += [r] if r.is_file() else [f for f in r.rglob('*') if f.suffix.lower() in ('.docx', '.pptx', '.html', '.pdf')]
    counts = collections.Counter()
    failed = []
    with ThreadPoolExecutor(12) as ex:
        for res in ex.map(check, files):
            if res is None:
                continue
            p, carries, fails = res
            typ = p.suffix.lower()[1:]
            counts[(typ, 'with attribution' if carries else 'no attribution block')] += 1
            if fails:
                failed.append((p, fails))
    for k, v in sorted(counts.items()):
        print(f'  {v:5d}  {k[0]:5s} {k[1]}')
    print(f'FAIL files: {len(failed)}')
    for p, f in failed[:40]:
        print(f'  {p}: {"; ".join(f)}')
    sys.exit(1 if failed else 0)


if __name__ == '__main__':
    main()
