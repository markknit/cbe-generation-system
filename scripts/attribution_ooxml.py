#!/usr/bin/env python3
"""Attribution text for the Python renderers (python-docx / python-pptx / raw OOXML).

Single source of truth: config/attribution.yaml (the same file
generators/lib/attribution.js reads). Never hardcode the text.
ATTRIBUTION_YAML=<path> reads another copy (used to prove a final-mode build
in a scratch directory without touching the committed yaml).

Three levels (MaryMargaret Welch, "Attribution: Final Text for Each Level",
2026-12-15), text selected by `mode: draft | final`:
  header_lines  Level 2, top of each Lesson Sequence only
  footer        Level 3, one line on every page of every other document
  credits       Level 1, the credits page (one per subject package)
Link rule (Mark, 2026-12-15): the names are the links. In each line /
paragraph the FIRST mention of each organisation name, of the licence name
(and its full name / URL) and of "About and Credits" (when credits_url is
set) is a hyperlink; later mentions are plain text.
split_links() mirrors splitLinks() in generators/lib/attribution.js.
"""
import os
import re
from datetime import date
from functools import lru_cache
from pathlib import Path
from xml.sax.saxutils import escape

import yaml

ROOT = Path(__file__).resolve().parents[1]
CONFIG = Path(os.environ.get('ATTRIBUTION_YAML') or ROOT / 'config' / 'attribution.yaml')
LINK_COLOR = '1F6B75'
W_NS = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
HYPERLINK_RT = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink'
MODES = ('draft', 'final')
CREDITS_LINK_TEXT = 'About and Credits'


def _pick(v, mode):
    return v[mode] if isinstance(v, dict) else v


@lru_cache(maxsize=None)
def load(year=None):
    a = yaml.safe_load(CONFIG.read_text(encoding='utf-8'))
    mode = a.get('mode')
    if mode not in MODES:
        raise ValueError(f'attribution: mode must be draft or final, not {mode!r}')
    y = str(year or (date.today().year if a['year'] == 'auto' else a['year']))
    fill = lambda t: ' '.join(str(t).replace('{YEAR}', y).split())
    c = a['credits']
    credits = {
        'banner': fill(c['draft_banner']) if mode == 'draft' else None,
        'title': fill(c['title']),
        'items': [{'label': i['label'], 'text': fill(_pick(i['text'], mode))} for i in c['items']],
        'how_to_use': {'heading': fill(c['how_to_use']['heading']), 'intro': fill(c['how_to_use']['intro']),
                       'bullets': [fill(b) for b in c['how_to_use']['bullets']]},
        'acknowledgements': {'heading': fill(c['acknowledgements']['heading']),
                             'text': fill(_pick(c['acknowledgements']['text'], mode))},
    }
    out = {
        'mode': mode,
        'year': y,
        'license': a['license'],
        'organisations': a.get('organisations') or [],
        'credits_url': a.get('credits_url'),
        'header_lines': [fill(t) for t in a['substrand_header'][mode]],
        'footer': fill(a['file_footer'][mode]),
        'credits': credits,
        # the other mode's texts, for check_attribution (final mode must carry none of the draft text)
        'other': {'header_lines': [fill(t) for t in a['substrand_header'][MODES[mode == 'draft']]],
                  'footer': fill(a['file_footer'][MODES[mode == 'draft']])},
    }
    flat = [out['footer'], *out['header_lines'], *(i['text'] for i in credits['items'])]
    if any('{YEAR}' in t for t in flat):
        raise ValueError('attribution: unreplaced {YEAR} placeholder')
    return out


def link_targets(year=None):
    a = load(year)
    lic = a['license']
    t = [(x, lic['url']) for x in (lic.get('full_name'), lic['url'], lic['name']) if x]
    for o in a['organisations']:
        t += [(o['name'], o['url']), (o['url'], o['url'])]
    if a['credits_url']:
        t.append((CREDITS_LINK_TEXT, a['credits_url']))
    return sorted(t, key=lambda p: -len(p[0]))


def split_links(text, year=None, first_only=True, seen=None):
    """[(segment, url or None)] in order; url set means 'make a hyperlink'.
    first_only: link only the first mention of each target text (pass a shared
    `seen` set to carry 'first' across several paragraphs)."""
    targets = link_targets(year)
    by_text = dict(targets)
    rx = re.compile('|'.join(re.escape(t) for t, _ in targets))
    out, last = [], 0
    seen = set() if seen is None else seen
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
    """The Level 3 file footer line as linked segments."""
    return split_links(load(year)['footer'], year)


def header_segments(year=None):
    """[[segments] per Level 2 header line]; first mention counted across the whole header."""
    seen = set()
    return [split_links(t, year, seen=seen) for t in load(year)['header_lines']]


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


def _base_rpr(font, size_pt, color=None, bold=False):
    half = int(round(size_pt * 2))
    return (f'<w:rPr><w:rFonts w:ascii="{font}" w:hAnsi="{font}"/>' + ('<w:b/>' if bold else '')
            + (f'<w:color w:val="{color}"/>' if color else '') + f'<w:sz w:val="{half}"/></w:rPr>')


def append_python_docx_runs(paragraph, segments, font='Arial', size_pt=7, color=None, bold=False):
    """Append linked runs (segments from split_links / footer_segments) to a python-docx paragraph."""
    from docx.oxml import parse_xml
    from docx.opc.constants import RELATIONSHIP_TYPE as RT
    part = paragraph.part
    xml = docx_runs_xml(None, _base_rpr(font, size_pt, color, bold),
                        lambda url: part.relate_to(url, RT.HYPERLINK, is_external=True), segments=segments)
    wrapper = parse_xml(f'<w:p xmlns:w="{W_NS}" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">{xml}</w:p>')
    for child in list(wrapper):
        paragraph._p.append(child)


def set_python_docx_paragraph(paragraph, text, font='Arial', size_pt=7, segments=None, color=None):
    """Replace a python-docx paragraph's runs with attribution text + hyperlinks."""
    for child in list(paragraph._p):
        if child.tag != f'{{{W_NS}}}pPr':
            paragraph._p.remove(child)
    append_python_docx_runs(paragraph, segments if segments is not None else split_links(text), font, size_pt, color)


def set_python_docx_footer(document, font='Arial', size_pt=7, page_number=False, color=None):
    """Level 3 footer on every section of a python-docx Document (footer part,
    so it prints on every page). page_number=True appends ' · Page N'."""
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    from docx.shared import Pt
    for s in document.sections:
        s.footer.is_linked_to_previous = False
        p = s.footer.paragraphs[0]
        set_python_docx_paragraph(p, None, font, size_pt, segments=footer_segments(), color=color)
        if page_number:
            r = p.add_run(' · Page ')
            r.font.size = Pt(size_pt)
            r2 = p.add_run()
            r2.font.size = Pt(size_pt)
            for t, txt in (('begin', None), (None, ' PAGE '), ('end', None)):
                if t:
                    e = OxmlElement('w:fldChar'); e.set(qn('w:fldCharType'), t); r2._r.append(e)
                else:
                    e = OxmlElement('w:instrText'); e.set(qn('xml:space'), 'preserve'); e.text = txt; r2._r.append(e)


def pptx_set_text_frame(shape, segments, suffix='', size_pt=None, color=None, link_color=None):
    """python-pptx: put linked segments (+ plain suffix) into a shape's first
    paragraph, keeping the first run's formatting; names become hlinkClick links."""
    from copy import deepcopy
    tf = shape.text_frame
    p = tf.paragraphs[0]
    proto = deepcopy(p.runs[0]._r) if p.runs else None
    for extra in tf.paragraphs[1:]:
        extra._p.getparent().remove(extra._p)
    for r in list(p.runs):
        r._r.getparent().remove(r._r)
    for seg, url in list(segments) + ([(suffix, None)] if suffix else []):
        r = p.add_run()
        if proto is not None and proto.find('{http://schemas.openxmlformats.org/drawingml/2006/main}rPr') is not None:
            r._r.insert(0, deepcopy(proto.find('{http://schemas.openxmlformats.org/drawingml/2006/main}rPr')))
        r.text = seg
        if size_pt:
            from pptx.util import Pt
            r.font.size = Pt(size_pt)
        if url:
            r.hyperlink.address = url
    return p
