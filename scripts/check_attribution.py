#!/usr/bin/env python3
"""Check rendered outputs against config/attribution.yaml (three levels, 2026-12-15).

Levels (MaryMargaret Welch, "Attribution: Final Text for Each Level"); the
yaml's `mode: draft | final` selects the text (ATTRIBUTION_YAML=<path> checks
against another copy, e.g. a scratch final-mode build).

For every .docx / .pptx / .html / .pdf under the given paths:
  * Lesson Sequence (*_CBE_LessonSequence.*): the Level 2 header lines, exactly
    and in order (docx: one paragraph each; PDF: on page 1); docx: the names
    are hyperlinks (first mention, header-wide) to their URLs.
  * Credits page (*Credits*.docx/.pdf under a credits folder): every Level 1
    paragraph exactly (banner in draft mode only), links on first mentions.
  * Every other file: the Level 3 footer line. docx: a paragraph in a footer
    part that is the footer text, optionally followed by " · <suffix>"
    (page number, unit), and the first section has a default footer;
    pptx: on the first and the last slide (Quick Check decks: every slide);
    html: <p class="attr"> exactly the footer; PDF: on EVERY page.
    docx/pptx/html: its hyperlinks are exactly the first mention of each name
    to its URL (relationship targets checked, not just the text).
  * Forbidden visible text, any file:
      both modes : the old full block ("ATTRIBUTION AND LICENSING",
                   "Licensing & Copyright:" outside credits pages), the old
                   short line ("Aligned with KICD objectives. Developed by"),
                   the old licence ("CC BY-NC 4.0", ".../licenses/by-nc/4.0"),
                   "For SeaVuria only" (except internal Build Logs), "Seavuria", "validated by Kenyan teachers"
                   (old teacher sentence), AI tool names in attribution text;
      draft mode : "licensed under" / "Licensed under" (no licence is granted
                   before sign-off), the final-only footer/header text;
      final mode : "DRAFT", "To be released under", "is to be released".
  * docx/pptx: every r:id in a checked part resolves in that part's rels.
Scan answer sheets (capture/ bundles, drawn pages): the footer line must be
printed on each page as plain text (no hyperlinks on a machine-read sheet).
Files named *BuildLog* and the teacher index.html are internal/navigation
pages: forbidden-text rules apply, the footer is not required.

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
from attribution_ooxml import footer_segments, header_segments, load, split_links  # noqa: E402

A = load()
MODE = A['mode']
FOOTER = A['footer']
HEADER = A['header_lines']
FOOTER_LINKS = [(t, u) for t, u in footer_segments() if u]
HEADER_LINKS = [[(t, u) for t, u in segs if u] for segs in header_segments()]
CR = A['credits']
CREDIT_PARAS = ([CR['banner']] if CR['banner'] else []) + [CR['title']] \
    + [f"{i['label']}: {i['text']}" for i in CR['items']] \
    + [CR['how_to_use']['heading'], CR['how_to_use']['intro']] + [f'• {b}' for b in CR['how_to_use']['bullets']] \
    + [CR['acknowledgements']['heading'], CR['acknowledgements']['text']]

FORBID_ALWAYS = [
    ('ATTRIBUTION AND LICENSING', 'old full block'),
    ('Aligned with KICD objectives. Developed by', 'old short line'),
    ('CC BY-NC 4.0', 'old licence CC BY-NC 4.0'),
    ('licenses/by-nc/4.0', 'old licence URL'),
    ('Seavuria', 'misspelling "Seavuria"'),
    ('validated by Kenyan teachers', 'old teacher sentence'),
]
FORBID_MODE = {
    'draft': [('licensed under', 'licence grant in draft mode'), ('Licensed under', 'licence grant in draft mode'),
              (A['other']['footer'], 'final-mode footer in draft mode')]
             + [(t, 'final-mode header in draft mode') for t in A['other']['header_lines']],
    'final': [('DRAFT', '"DRAFT" in final mode'), ('To be released under', 'draft wording in final mode'),
              ('is to be released', 'draft wording in final mode')],
}
TOOLS = re.compile(r'Claude|Anthropic|ChatGPT|OpenAI|Codex')
P_RX = re.compile(r'<w:p[ >].*?</w:p>|<a:p>.*?</a:p>', re.S)
T_RX = re.compile(r'<(?:w|a):t(?: [^>]*)?>([^<]*)<')
norm = lambda s: re.sub(r'\s+', ' ', s).strip()
squash = lambda s: re.sub(r'\s+', '', s)


def kind(p):
    n = p.name
    if 'Credits' in n and 'credits' in str(p.parent).lower():
        return 'credits'
    if '_CBE_LessonSequence.' in n:
        return 'lesson_sequence'
    if '/capture/' in str(p) and p.suffix.lower() == '.docx':
        return 'scan_sheet'   # machine-read answer sheet: footer drawn as page text, no hyperlinks
    if 'BuildLog' in n or 'Build_Log' in n or n == 'index.html':
        return 'internal'
    return 'footer'


def part_rels(z, n):
    d, f = n.rsplit('/', 1)
    rn = f'{d}/_rels/{f}.rels'
    rels = z.read(rn).decode('utf-8', 'ignore') if rn in z.namelist() else ''
    out = {}
    for r in re.findall(r'<Relationship [^>]*/>', rels):
        out[re.search(r'Id="([^"]+)"', r).group(1)] = html.unescape(re.search(r'Target="([^"]+)"', r).group(1))
    return out


def para_links(p, rels):
    links = []
    for m in re.finditer(r'<w:hyperlink [^>]*r:id="([^"]+)"[^>]*>(.*?)</w:hyperlink>', p, re.S):
        links.append((html.unescape(''.join(re.findall(r'<w:t(?: [^>]*)?>([^<]*)<', m.group(2)))), rels.get(m.group(1))))
    for m in re.finditer(r'<a:r>(.*?)</a:r>', p, re.S):
        h = re.search(r'<a:hlinkClick [^>]*r:id="([^"]+)"', m.group(1))
        if h:
            links.append((html.unescape(''.join(re.findall(r'<a:t>([^<]*)<', m.group(1)))), rels.get(h.group(1))))
    return links


def paras_of(z, n):
    """[(text, links)] for each paragraph of part n."""
    x = z.read(n).decode('utf-8', 'ignore')
    rels = part_rels(z, n)
    return [(html.unescape(''.join(T_RX.findall(p))), para_links(p, rels)) for p in P_RX.findall(x)]


def dangling(z, parts):
    errs = []
    for n in parts:
        x = z.read(n).decode('utf-8', 'ignore')
        have = part_rels(z, n)
        errs += [f'{n}: dangling r:id {rid}' for rid in set(re.findall(r'r:id="([^"]+)"', x)) if rid not in have]
    return errs


def is_footer_line(t):
    t = t.strip()
    return t == FOOTER or (t.startswith(FOOTER + ' · ') and len(t) > len(FOOTER) + 3)


def check_footer_paras(found, where):
    """found: [(text, links)] footer paragraphs. FAIL if none or links wrong."""
    if not found:
        return [f'no Level 3 footer line {where}']
    bad = [links for _, links in found if links != FOOTER_LINKS]
    return [f'footer links {bad[0]} != {FOOTER_LINKS}'] if bad else []


def check_docx(p, z, k):
    fails = []
    body = 'word/document.xml'
    fparts = sorted(n for n in z.namelist() if re.match(r'word/footer\d*\.xml$', n))
    hparts = sorted(n for n in z.namelist() if re.match(r'word/header\d*\.xml$', n))
    parts = [body] + fparts + hparts
    fails += dangling(z, parts)
    bparas = paras_of(z, body)
    allp = bparas + [q for n in fparts + hparts for q in paras_of(z, n)]
    if k == 'lesson_sequence':
        texts = [t for t, _ in bparas]
        try:
            i = texts.index(HEADER[0])
        except ValueError:
            fails.append('Level 2 header line 1 missing or not exact')
        else:
            if texts[i:i + len(HEADER)] != HEADER:
                fails.append('Level 2 header lines not exact / not in order')
            elif i > 12:
                fails.append(f'Level 2 header not at the top (paragraph {i})')
            else:
                for j, (t, links) in enumerate(bparas[i:i + len(HEADER)]):
                    if links != HEADER_LINKS[j]:
                        fails.append(f'header line {j + 1} links {links} != {HEADER_LINKS[j]}')
    elif k == 'credits':
        nonempty = [(t, links) for t, links in bparas if t.strip()]
        texts = [t for t, _ in nonempty]
        i0 = texts.index(CREDIT_PARAS[0]) if CREDIT_PARAS[0] in texts else 0
        if i0 > 2 or texts[i0:i0 + len(CREDIT_PARAS)] != CREDIT_PARAS:
            diff = [(a, b) for a, b in zip(texts[i0:], CREDIT_PARAS) if a != b][:1]
            fails.append(f'credits text differs from yaml: {diff or "count"}')
        seen = set()
        exp = [[(t, u) for t, u in split_links(c, seen=seen) if u] for c in CREDIT_PARAS]
        got = [links for _, links in nonempty[i0:i0 + len(CREDIT_PARAS)]]
        if got != exp:
            fails.append('credits links differ from first-mention rule')
    elif k == 'scan_sheet':
        if not any(is_footer_line(t) for t, _ in allp):
            fails.append('no Level 3 footer line on the scan sheet')
    elif k == 'footer':
        doc = z.read(body).decode('utf-8', 'ignore')
        first_sect = re.search(r'<w:sectPr\b.*?</w:sectPr>', doc, re.S)
        if not first_sect or 'w:footerReference' not in first_sect.group(0) or 'w:type="default"' not in first_sect.group(0):
            fails.append('first section has no default footer')
        found = [(t, l) for n in fparts for t, l in paras_of(z, n) if is_footer_line(t)]
        fails += check_footer_paras(found, 'in the Word footer')
    return fails, [t for t, _ in allp]


def check_pptx(p, z, k):
    slides = sorted((n for n in z.namelist() if re.match(r'ppt/slides/slide\d+\.xml$', n)),
                    key=lambda n: int(re.search(r'(\d+)\.xml$', n).group(1)))
    fails = dangling(z, slides)
    per = {n: paras_of(z, n) for n in slides}
    texts = [t for n in slides for t, _ in per[n]]
    if k == 'footer' and slides:
        need = slides if 'QuickCheck' in p.name else sorted({slides[0], slides[-1]})
        for n in need:
            found = [(t, l) for t, l in per[n] if is_footer_line(t)]
            fails += check_footer_paras(found, f'on {n.rsplit("/", 1)[1]}')
    return fails, texts


def check_html(p, k):
    s = p.read_text(encoding='utf-8', errors='ignore')
    text = html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'<(style|script)\b.*?</\1>', ' ', s, flags=re.S)))
    fails = []
    if k == 'footer':
        attrs = re.findall(r'<p class="attr">(.*?)</p>', s, re.S)
        found = [(html.unescape(re.sub(r'<[^>]+>', '', a)),
                  [(html.unescape(t), u) for u, t in re.findall(r'<a href="([^"]+)">([^<]*)</a>', a)]) for a in attrs]
        found = [(t, l) for t, l in found if is_footer_line(t)]
        fails += check_footer_paras(found, '(<p class="attr">)')
    return fails, [norm(text)]


def check_pdf(p, k):
    out = subprocess.run(['pdftotext', '-layout', str(p), '-'], capture_output=True).stdout.decode('utf-8', 'ignore')
    pages = out.split('\f')
    if pages and not pages[-1].strip():
        pages = pages[:-1]
    fails = []
    if k == 'footer':
        missing = [i + 1 for i, pg in enumerate(pages) if squash(FOOTER) not in squash(pg)]
        if missing:
            fails.append(f'Level 3 footer missing on page(s) {missing[:8]} of {len(pages)}')
    elif k == 'lesson_sequence':
        if not pages or squash(' '.join(HEADER)) not in squash(pages[0]):
            fails.append('Level 2 header not on page 1')
    elif k == 'credits':
        flat = squash(out)
        miss = [c for c in CREDIT_PARAS if squash(c) not in flat]
        if miss:
            fails.append(f'credits text missing: {miss[0][:60]!r}')
    return fails, [norm(pg) for pg in pages]


def forbidden(texts, k):
    fails = []
    joined = '\n'.join(texts)
    rules = FORBID_ALWAYS + FORBID_MODE[MODE]
    for s, why in rules:
        if s in joined:
            fails.append(why)
    if k != 'internal' and 'For SeaVuria only' in joined:
        fails.append('"For SeaVuria only" in a distributed file')
    if k != 'credits' and 'Licensing & Copyright:' in joined:
        fails.append('old full block (Licensing & Copyright) outside the credits page')
    attr = [t for t in texts if '©' in t or 'SeaVuria and ARES' in t]
    if any(TOOLS.search(t) for t in attr):
        fails.append('AI tool name in attribution text')
    return fails


def check(path):
    p = Path(path)
    ext = p.suffix.lower()
    k = kind(p)
    try:
        if ext == '.docx':
            fails, texts = check_docx(p, zipfile.ZipFile(p), k)
        elif ext == '.pptx':
            fails, texts = check_pptx(p, zipfile.ZipFile(p), k)
        elif ext == '.html':
            fails, texts = check_html(p, k)
        elif ext == '.pdf':
            fails, texts = check_pdf(p, k)
        else:
            return None
    except (zipfile.BadZipFile, KeyError) as e:
        return p, k, [f'unreadable: {e}']
    return p, k, sorted(set(fails + forbidden(texts, k)))


def main():
    files = []
    for root in sys.argv[1:]:
        r = Path(root)
        files += [r] if r.is_file() else [f for f in r.rglob('*') if f.suffix.lower() in ('.docx', '.pptx', '.html', '.pdf')
                                          and not f.name.startswith('~$')]
    counts = collections.Counter()
    failed = []
    with ThreadPoolExecutor(12) as ex:
        for res in ex.map(check, files):
            if res is None:
                continue
            p, k, fails = res
            counts[(p.suffix.lower()[1:], k)] += 1
            if fails:
                failed.append((p, fails))
    print(f'check_attribution: mode={MODE}')
    for (typ, k), v in sorted(counts.items()):
        print(f'  {v:5d}  {typ:5s} {k}')
    why = collections.Counter(f for _, fs in failed for f in fs)
    for f, v in why.most_common(15):
        print(f'  reason x{v}: {f[:150]}')
    print(f'FAIL files: {len(failed)} of {sum(counts.values())}')
    for p, f in failed[:40]:
        print(f'  {p}: {"; ".join(f)[:300]}')
    sys.exit(1 if failed else 0)


if __name__ == '__main__':
    main()
