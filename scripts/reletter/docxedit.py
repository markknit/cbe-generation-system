"""Run-preserving edits of Word paragraphs (python-docx elements)."""
from docx.oxml.ns import qn

W_T, W_R, W_TAB, W_BR, W_PPR = qn('w:t'), qn('w:r'), qn('w:tab'), qn('w:br'), qn('w:pPr')


def body_paragraphs(doc):
    """every w:p in the body, in document order (tables, nested tables and text boxes included); headers/footers excluded"""
    return list(doc.element.body.iter(qn('w:p')))


def char_map(p):
    """[(char, w:t element or None, index)] for the visible text of paragraph element p (runs only; tabs as '\\t')."""
    out = []
    for r in p.iter(W_R):
        for el in r:
            if el.tag == W_T:
                for i, ch in enumerate(el.text or ''): out.append((ch, el, i))
            elif el.tag == W_TAB: out.append(('\t', None, 0))
            elif el.tag == W_BR: out.append(('\n', None, 0))
    return out


def ptext(p):
    return ''.join(c for c, _, _ in char_map(p))


def edit_same_length(p, new):
    """apply a same-length text change character by character, keeping every run's formatting"""
    cm = char_map(p); old = ''.join(c for c, _, _ in cm)
    if len(old) != len(new): raise ValueError('length changed')
    by = {}
    for (c, node, i), n in zip(cm, new):
        if c != n:
            if node is None: raise ValueError('edit on a tab/break')
            by.setdefault(node, []).append((i, n))
    for node, chs in by.items():
        t = list(node.text)
        for i, n in chs: t[i] = n
        node.text = ''.join(t)


def set_single_run_text(p, new):
    """replace the whole visible text; allowed only for a paragraph whose text sits in one w:t (formatting of that run kept)"""
    ts = [t for r in p.iter(W_R) for t in r if t.tag == W_T]
    nonempty = [t for t in ts if t.text]
    if len(nonempty) != 1: raise ValueError(f'{len(nonempty)} text runs')
    nonempty[0].text = new
    if new != new.strip(): nonempty[0].set(qn('xml:space'), 'preserve')


def content_children(p):
    return [el for el in p if el.tag != W_PPR]
