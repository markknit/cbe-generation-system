#!/usr/bin/env python3
"""Attribution text for the Python renderers (python-docx / raw OOXML).

Single source of truth: config/attribution.yaml (the same file
generators/lib/attribution.js reads). Never hardcode the text.

Link rules (Mark, 2026-12-12): in the full block the licence name/URL, each
organisation name and each organisation URL are hyperlinks and the URLs are
printed visibly. The short footer line prints no URLs; only the first mention
of each name is a hyperlink (lesson_footer_links: first_mention).
split_links() mirrors splitLinks() in generators/lib/attribution.js.
"""
import re
from datetime import date
from functools import lru_cache
from pathlib import Path
from xml.sax.saxutils import escape

import yaml

ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / 'config' / 'attribution.yaml'
LINK_COLOR = '1F6B75'
W_NS = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
HYPERLINK_RT = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink'


@lru_cache(maxsize=None)
def load(year=None):
    a = yaml.safe_load(CONFIG.read_text(encoding='utf-8'))
    y = str(year or (date.today().year if a['year'] == 'auto' else a['year']))
    fill = lambda t: str(t).replace('{YEAR}', y)
    out = {
        'year': y,
        'license': a['license'],
        'organisations': a.get('organisations') or [],
        'footer': fill(a['lesson_footer']),
        'footer_links': a.get('lesson_footer_links') or 'all',
        'header': [{'label': h['label'], 'text': fill(h['text'])} for h in a['substrand_header']],
        'slide_footer': fill(a['slide_footer']),
    }
    if '{YEAR}' in out['footer'] or any('{YEAR}' in h['text'] for h in out['header']):
        raise ValueError('attribution: unreplaced {YEAR} placeholder')
    return out


def link_targets(year=None):
    a = load(year)
    lic = a['license']
    t = [(x, lic['url']) for x in (lic.get('full_name'), lic['url'], lic['name']) if x]
    for o in a['organisations']:
        t += [(o['name'], o['url']), (o['url'], o['url'])]
    return sorted(t, key=lambda p: -len(p[0]))


def split_links(text, year=None, first_only=False):
    """[(segment, url or None)] in order; url set means 'make a hyperlink'.
    first_only: link only the first mention of each target text."""
    targets = link_targets(year)
    by_text = dict(targets)
    rx = re.compile('|'.join(re.escape(t) for t, _ in targets))
    out, last, seen = [], 0, set()
    for m in rx.finditer(text):
        if first_only and m.group(0) in seen:
            continue
        seen.add(m.group(0))
        if m.start() > last:
            out.append((text[last:m.start()], None))
        out.append((m.group(0), by_text[m.group(0)]))
        last = m.end()
    if last < len(text):
        out.append((text[last:], None))
    return out


def footer_segments(year=None):
    """The short footer line as segments, linked per lesson_footer_links."""
    a = load(year)
    return split_links(a['footer'], year, first_only=a['footer_links'] == 'first_mention')


def docx_link_rpr(base_rpr):
    """Link run properties from a plain run's <w:rPr>…</w:rPr> (or ''): colour
    LINK_COLOR + single underline in the same colour, schema order kept."""
    inner = re.sub(r'^<w:rPr>|</w:rPr>$', '', base_rpr or '')
    inner = re.sub(r'<w:color\b[^>]*/>', '', inner)
    inner = re.sub(r'<w:u\b[^>]*/>', '', inner)
    color = f'<w:color w:val="{LINK_COLOR}"/>'
    m = re.search(r'<w:(sz|szCs|highlight|u|effect|bdr|shd|fitText|vertAlign|rtl|cs|em|lang|eastAsianLayout|specVanish|oMath)\b', inner)
    inner = inner[:m.start()] + color + inner[m.start():] if m else inner + color
    return f'<w:rPr>{inner}<w:u w:val="single" w:color="{LINK_COLOR}"/></w:rPr>'


def docx_runs_xml(text, base_rpr, new_rel, year=None, segments=None):
    """WordprocessingML runs for `text` (or pre-split `segments`); links via new_rel(url) -> rId."""
    parts = []
    for seg, url in (segments if segments is not None else split_links(text, year)):
        t = f'<w:t xml:space="preserve">{escape(seg)}</w:t>'
        if url:
            parts.append(f'<w:hyperlink w:history="1" r:id="{new_rel(url)}"><w:r>{docx_link_rpr(base_rpr)}{t}</w:r></w:hyperlink>')
        else:
            parts.append(f'<w:r>{base_rpr or ""}{t}</w:r>')
    return ''.join(parts)


def set_python_docx_paragraph(paragraph, text, font='Arial', size_pt=7, segments=None):
    """Replace a python-docx paragraph's runs with attribution text + hyperlinks."""
    from docx.oxml import parse_xml
    from docx.opc.constants import RELATIONSHIP_TYPE as RT
    for child in list(paragraph._p):
        if child.tag != f'{{{W_NS}}}pPr':
            paragraph._p.remove(child)
    half = int(round(size_pt * 2))
    base = (f'<w:rPr><w:rFonts w:ascii="{font}" w:hAnsi="{font}"/>'
            f'<w:sz w:val="{half}"/></w:rPr>')
    part = paragraph.part
    xml = docx_runs_xml(text, base, lambda url: part.relate_to(url, RT.HYPERLINK, is_external=True), segments=segments)
    wrapper = parse_xml(f'<w:p xmlns:w="{W_NS}" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">{xml}</w:p>')
    for child in list(wrapper):
        paragraph._p.append(child)
