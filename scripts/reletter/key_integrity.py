#!/usr/bin/env python3
"""Key-integrity check for the answer-letter pass: compares a BEFORE tree with an AFTER tree.

Independent of the re-letter scripts' own bookkeeping (it does not read the plan). For every lettered question it
maps each option TEXT to its role ('KEY' or the misconception code) and requires the maps to be identical before
and after, so the option marked correct before is the option marked correct after, and every wrong option keeps its
code. Covers:
  * CFUs (substrands/*.json, cfus + reserveCfus, by lessonId): answer text, option set, wrong[].opt -> code and text,
    correctNote and reasonLooks letters -> option text (ifs/teacherCheck are not compared here).
  * Pre/post sets (every Teacher Guide key table x its booklets): key letter and 'If wrong' codes, by option text.
    'If wrong' compared with the whole description per letter, not only the code. Rows whose key is not a letter (T/F, numbers) must be unchanged text.
  * Scan bundle key.json files: correct_option_id + misconceptions, by option text in the matching booklet.
  * CFU text that cites a pre/post option ('1b C'): the cited option text must be the same before and after.
Exit 0 = 0 mismatches. Usage: key_integrity.py --before <root> --after <root>"""
import argparse, glob, json, os, re, sys
import docx

H = 'data/cfu_pilot_2026-12-06/'
PP = 'data/pre_post_assessments/'
LET = 'ABCD'
LABEL = re.compile(r'^(\d+[a-z]|[A-Z]{1,3}\d{1,2})\s\s')
OPT = re.compile(r'^([A-D])\.\s\s(.*)$', re.S)
KEYC = re.compile(r'^([A-D])(?:\s\s.*)?$', re.S)
WRONG = re.compile(r'(?:^|(?<=\s))([A-D]): ')
REF = re.compile(r'(?<![\w.])Q?(\d+[a-z]):? ((?:[Oo]ptions? )?[A-D](?:(?:, | and | or |/)[A-D])*)(?![\w′\'])')
REF2 = re.compile(r'\b[Oo]ptions? ([A-D](?:(?:, | and | or )[A-D])*) (?:in|of) Q?(\d+[a-z])\b')


def wrong_cell(wc):
    """'A: M1   C: M2 (calculates the area)   D: SF' -> {letter: full description}"""
    ms = list(WRONG.finditer(wc))
    return {m.group(1): wc[m.end():(ms[i + 1].start() if i + 1 < len(ms) else len(wc))].strip() for i, m in enumerate(ms)}

bad = []


def err(m): bad.append(m)


def booklet(path):
    d = docx.Document(path); items, cur = {}, None
    for p in d.paragraphs:
        t = p.text; m = LABEL.match(t)
        if m: cur = m.group(1); items[cur] = []; continue
        m = OPT.match(t)
        if m and cur is not None: items[cur].append((m.group(1), m.group(2).strip()))
        elif t.strip() and cur is not None and items[cur]: cur = None
    return {k: v for k, v in items.items() if v}


def folder_items(folder):
    out = {}
    for b in sorted(glob.glob(folder + '/*QuestionBooklet*.docx')):
        for k, v in booklet(b).items():
            if k in out and out[k] != v: err(f'{folder}: {k} printed differently in two booklets')
            out[k] = v
    return out


def guide_rows(path):
    d = docx.Document(path); rows = {}
    for t in d.tables:
        h = [c.text.strip() for c in t.rows[0].cells]
        if 'Correct answer' not in h: continue
        ki = h.index('Correct answer'); wi = next(i for i, x in enumerate(h) if x.startswith('If wrong'))
        for r in t.rows[1:]:
            c = [x.text.strip() for x in r.cells]
            rows[c[0]] = (c[ki], c[wi])
    return rows


def roles(opts, key, wrong):
    letters = [l for l, _ in opts]
    if letters != list(LET[:len(letters)]): return None, f'option letters {"".join(letters)}'
    m = {k: v for k, v in wrong.items() if k.startswith('_')}
    for l, t in opts:
        if t in m: return None, f'duplicate option text {t!r}'
        m[t] = 'KEY' if l == key else wrong.get(l, '?')
    return m, None


def prepost_maps(root):
    out = {}
    for g in sorted(glob.glob(os.path.join(root, PP, '*/*TeacherGuide*.docx'))):
        folder = os.path.dirname(g); items = folder_items(folder)
        name = os.path.relpath(g, os.path.join(root, PP))
        name = re.sub(r'_v\d\.docx$', '', name)
        for lab, (kc, wc) in guide_rows(g).items():
            m = KEYC.match(kc)
            if lab not in items or not m:
                out[(name, lab)] = ('raw', kc, wc); continue
            mp, e = roles(items[lab], m.group(1), wrong_cell(wc))
            out[(name, lab)] = ('map', mp, e)
    return out


def cfu_maps(root):
    out = {}
    for f in sorted(glob.glob(os.path.join(root, H, 'substrands/*.json'))):
        mod = os.path.basename(f)[:-5]; j = json.load(open(f))
        for grp in ('cfus', 'reserveCfus'):
            for c in j.get(grp) or []:
                if 'options' not in c: continue
                opts = list(zip(LET, [o.strip() for o in c['options']]))
                wrong = {w['opt']: (w.get('code', '?'), w.get('text', '')) for w in c.get('wrong', [])}
                txt = dict(opts)
                cn = re.match(r'^([A-D])\. (.*)$', c.get('correctNote', ''), re.S)
                if c.get('correctNote') and not cn: wrong['_note'] = ('correctNote has no leading letter', c['correctNote'])
                elif cn: wrong['_note'] = (txt.get(cn.group(1)), cn.group(2))
                rl = []
                for x in c.get('reasonLooks', []):
                    mm = re.match(r'^([A-D]) reasoning:(.*)$', x, re.S)
                    rl.append((txt.get(mm.group(1)), mm.group(2)) if mm else (None, x))
                wrong['_reasons'] = tuple(sorted(rl, key=str))
                mp, e = roles(opts, c['answer'], wrong)
                out[(mod, grp, c.get('lessonId') or c.get('id') or c.get('lesson'))] = (mp, e)
    return out


def bundle_maps(root):
    return {os.path.relpath(k, os.path.join(root, PP)): json.load(open(k))
            for k in sorted(glob.glob(os.path.join(root, PP, '*/capture/*/*/*/key.json')))}


def bundle_check(root_b, root_a):
    """key.json vs the Essential booklet of the set the bundle is for (found via the bundle's first item labels)."""
    kb, ka = bundle_maps(root_b), bundle_maps(root_a)
    if set(kb) != set(ka): err(f'bundle key.json sets differ: {sorted(set(kb) ^ set(ka))}')
    n = 0
    for rel in sorted(set(kb) & set(ka)):
        jb, ja = kb[rel], ka[rel]
        for root, j, tag in ((root_b, jb, 'before'), (root_a, ja, 'after')):
            j['_maps'] = {}
            book = BUNDLE_BOOKLET(root, j)
            for it in j['items']:
                if not lettered(it):
                    j['_maps'][it['printed_label']] = ('raw', it.get('correct_option_id'), it.get('misconceptions')); continue
                opts = book.get(it['printed_label'])
                if not opts: err(f'{rel} {tag}: {it["printed_label"]} not in booklet'); continue
                wrong = {x['option_id']: x['code'] for x in it.get('misconceptions', [])}
                mp, e = roles(opts, it['correct_option_id'], wrong)
                if e: err(f'{rel} {tag} {it["printed_label"]}: {e}')
                j['_maps'][it['printed_label']] = mp
        for lab in jb['_maps']:
            n += 1
            if jb['_maps'][lab] != ja['_maps'].get(lab): err(f'{rel} {lab}: option->role differs before/after')
    return n


def lettered(it):
    return it.get('kind') == 'single_choice' and set(it.get('option_ids') or []) <= set(LET)


def BUNDLE_BOOKLET(root, j):
    m = json.load(open(os.path.join(root, H, 'MANIFEST.json')))['rows']
    # match the unit id to a set via any booklet whose labels equal the key's printed labels
    labs = [it['printed_label'] for it in j['items'] if lettered(it)]
    paper = {'essential': '_Essential_', 'core': '_Core_'}.get(j['paper_id'], '')
    found = None
    for r in m:
        for b in glob.glob(os.path.join(root, PP, r['prepost'], f'*{paper}QuestionBooklet*.docx')):
            items = booklet(b)
            if all(l in items for l in labs):
                if found is not None and found != items: err(f'two different booklets match bundle {j["unit_id"]}')
                found = items
    if found is not None: return found
    err(f'no booklet found for bundle {j["unit_id"]} {j["paper_id"]}'); return {}


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--before', required=True); ap.add_argument('--after', required=True)
    a = ap.parse_args()
    # CFUs
    cb, ca = cfu_maps(a.before), cfu_maps(a.after)
    if set(cb) != set(ca): err(f'CFU id sets differ: {sorted(set(cb) ^ set(ca))[:10]}')
    nc = moved_c = 0
    for k in sorted(set(cb) & set(ca)):
        (mb, eb), (ma, ea) = cb[k], ca[k]
        if eb or ea: err(f'CFU {k}: {eb or ea}'); continue
        nc += 1
        if mb != ma: err(f'CFU {k}: option->role differs: {mb} vs {ma}')
    for k in set(cb) & set(ca):
        jb = [c for c in json.load(open(os.path.join(a.before, H, f'substrands/{k[0]}.json'))).get(k[1]) or [] if (c.get('lessonId') or c.get('id') or c.get('lesson')) == k[2]]
        ja = [c for c in json.load(open(os.path.join(a.after, H, f'substrands/{k[0]}.json'))).get(k[1]) or [] if (c.get('lessonId') or c.get('id') or c.get('lesson')) == k[2]]
        if jb and ja and jb[0].get('answer') != ja[0].get('answer'): moved_c += 1
    # Pre/post
    pb, pa = prepost_maps(a.before), prepost_maps(a.after)
    if set(pb) != set(pa): err(f'pre/post rows differ: {sorted(set(pb) ^ set(pa))[:10]}')
    npp = nraw = 0
    for k in sorted(set(pb) & set(pa)):
        b, x = pb[k], pa[k]
        if b[0] != x[0]: err(f'pre/post {k}: row kind changed {b[0]} -> {x[0]}'); continue
        if b[0] == 'raw':
            nraw += 1
            if b[1:] != x[1:]: err(f'pre/post {k}: non-letter row changed {b[1:]} -> {x[1:]}')
            continue
        if b[2] or x[2]: err(f'pre/post {k}: {b[2] or x[2]}'); continue
        npp += 1
        if b[1] != x[1]: err(f'pre/post {k}: option->role differs:\n   before {b[1]}\n   after  {x[1]}')
    # Bundle
    nb = bundle_check(a.before, a.after)
    # CFU -> pre/post citations
    man = {r['module']: r['prepost'] for r in json.load(open(os.path.join(a.after, H, 'MANIFEST.json')))['rows']}
    nref = 0
    for f in sorted(glob.glob(os.path.join(a.after, H, 'substrands/*.json'))):
        mod = os.path.basename(f)[:-5]
        if mod not in man: continue
        fb = os.path.join(a.before, H, f'substrands/{mod}.json')
        ib, ia = folder_items(os.path.join(a.before, PP, man[mod])), folder_items(os.path.join(a.after, PP, man[mod]))
        jb, ja = json.load(open(fb)), json.load(open(f))
        def cites(j, items):
            out = []
            def walk(o, path):
                if isinstance(o, str):
                    found = [(lab, lets) for lab, lets in REF.findall(o)] + [(lab, lets) for lets, lab in REF2.findall(o)]
                    for lab, lets in found:
                        if lab in items:
                            for let in re.findall(r'\b[A-D]\b', lets.replace('Option', '').replace('option', '')):
                                out.append((path, lab, dict(items[lab]).get(let)))
                elif isinstance(o, list): [walk(v, path + f'[{i}]') for i, v in enumerate(o)]
                elif isinstance(o, dict): [walk(v, path + '.' + kk) for kk, v in o.items()]
            walk({'cfus': j.get('cfus'), 'reserveCfus': j.get('reserveCfus')}, '')
            return out
        xb, xa = cites(jb, ib), cites(ja, ia)
        nref += len(xb)
        if xb != xa: err(f'{mod}: CFU citations of pre/post options resolve differently:\n   before {xb}\n   after  {xa}')
    print(f'CFU questions compared: {nc} (answer letter changed: {moved_c})')
    print(f'pre/post lettered rows compared: {npp}; non-letter rows unchanged-checked: {nraw}')
    print(f'scan bundle items compared: {nb}')
    print(f'CFU citations of pre/post options checked: {nref}')
    print(f'MISMATCHES: {len(bad)}')
    for m in bad[:60]: print(' -', m)
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
