"""Find and remap option-letter references in free text (re-lettering, P0 brief 20261214T035603Z-P1).

A letter A-D in a text is one of:
  - an item reference: '<item> <letters>' where <item> is a lettered item of the set ('1b C', 'Q5b D', '3b B, D', '5c B and C',
    'P1 C', 'Option C in 1c', '5b: options A and C'). Remapped with that item's old->new letter map.
  - covered by a generic safe pattern (the article 'A', 'A-D', '0.10 A', '25 C', answer-sheet bubble rows, ...). Kept.
  - covered by a rule in the reviewed rules file (keep, or remap as a named item). Kept or remapped.
  - anything else: UNKNOWN. Callers must stop (never write a partial change) until a rule classifies it.
"""
import re, json

L = r'(?<![A-Za-z0-9’\'\-])'
R = r'(?![A-Za-z0-9’\'\-])'
SEP = r'(?:, and |, | and | or |/)'
LETS = rf'[A-D](?:{SEP}[A-D](?![A-Za-z0-9’\'\-]))*'
LETTER = re.compile(L + r'([A-D])' + R)
# words that name a thing labelled with a letter in a question context ('Tray C', 'angle A', 'Bottles B and C'); never 'option'
LABEL_WORDS = ('[Aa]ngle|[Pp]oint|[Vv]ertex|[Cc]orner|[Tt]riangle|[Ss]ide|[Rr]ectangle|[Ss]hape|[Tt]ray|[Pp]ot|[Bb]ottle|[Ss]ample|[Ss]ource'
               '|[Ss]ite|[Ss]heet|[Ss]tation|Part|Pattern|[Gg]roup|[Ff]lask|[Tt]ube|[Bb]eaker|[Jj]ar|[Pp]lot|[Ff]ield|[Tt]own|[Ss]hop|[Ss]chool'
               '|[Ff]arm|[Bb]ox|[Bb]ag|[Cc]ard|[Rr]oute|[Ll]ine|[Pp]lant|[Ss]eed|[Cc]ar|[Bb]all|[Bb]lock|[Ss]pring|[Ww]ire|[Bb]ulb|[Ll]amp'
               '|[Rr]esistor|[Ll]iquid|[Ss]olution|[Ss]ubstance|[Ee]lement|[Mm]etal|[Ll]eaf|[Ss]pecimen|[Cc]ell|[Tt]ank|[Cc]ontainer'
               '|[Bb]owl|[Dd]ish|[Rr]egion|[Zz]one|[Ss]tage|[Ss]ector|[Pp]ile|[Ss]hoot|[Bb]ranch|[Ss]witch|[Mm]agnet|[Pp]ole|[Cc]oil'
               '|[Tt]rolley|[Bb]oat|[Rr]ope|[Bb]eam|[Rr]od|[Ll]ens|[Mm]irror|[Ss]creen|[Ww]ave|[Rr]ay|[Gg]as|[Bb]urner|[Mm]ixture'
               '|[Ll]ayer|[Rr]ock|[Ss]oil|[Ww]ell|[Rr]iver|[Ll]ake|[Hh]ouse|[Rr]oom|[Ww]all|[Rr]oof|[Ww]indow|[Ff]ood|[Dd]iet|[Ss]trip'
               '|[Bb]ean|[Mm]odel|[Dd]esign|[Cc]ase|[Gg]raph|[Cc]urve|[Tt]able|[Cc]olumn|[Rr]ow|[Rr]eading|[Tt]est|[Tt]rial|[Ss]etup|[Ss]et-up'
               '|[Pp]atient|[Pp]erson|[Ll]earner|[Ss]tudent|[Tt]eam|[Cc]lass|[Ff]actory|[Cc]ompany|[Bb]rand|[Pp]acket|[Bb]ottle|[Cc]up'
               '|[Oo]ffer|[Tt]oken|[Ee]vent|[Tt]ask|[Pp]roblem|[Aa]ctivity|[Aa]ctivities|[Ii]nvestigation|[Rr]unner|[Pp]ump|[Ff]rustum|[Pp]air'
               '|[Cc]ondition|[Ss]panner|[Ss]alt|[Cc]laim|[Qq]uotation|[Ss]ection|[Bb]ox|[Mm]arked|[Ll]abelled|[Ss]chool|[Ss]pecimen|[Ss]heet')
# a CFU's references to its own options
OWN = [r'^(?P<lets>[A-D])\. ', r'\b(?P<lets>[A-D]) reasoning', r'\bshow (?P<lets>[A-D]) with',
       rf'\b[Mm]any choose (?P<lets>{LETS})' + R,
       rf'\b(?:[Cc]hoose|[Cc]hooses|[Cc]hose|[Cc]hoosing|[Pp]ick|[Pp]icks|[Pp]icked|[Cc]ircle|[Cc]ircles|[Cc]ircled|[Ss]elect|[Ss]elects|[Ss]elected) (?P<lets>{LETS})' + R,
       rf'\b[Oo]ptions? (?P<lets>{LETS})' + R + r'(?! (?:in|of) )', r'\b[Aa]nswer (?P<lets>[A-D])' + R]

SAFE = [
    r'\bA(?= (?!and\b|or\b|to\b|against\b|with\b|is\b|are\b|has\b|was\b|in\b|on\b)[A-Za-z0-9‘“\'"(£])',  # article
    r'\bA(?=’s\b)',
    r'[A-D][–-][A-D]\b', r'\bA to D\b', r'\bA, B, C(?:,)? (?:and|or) D\b',
    r'\b[A-D] = ', r'°C\b', r'(?<!Q)\b\d+(?:\.\d+)? [AC]' + R, r'\(A\)',
    r'^(?:[A-D]\s{2,})+[A-D]$', r'^[A-D]$',
    r'\b[A-D]′', r'\b[A-D](?=\(\s*-?\d)', r'\bP\([^()]*\)', r'\b[A-D]₁|\b[A-D]₂', r'[Vv]itamins? [A-D]\b', r'\bdegrees [AC]\b',
    rf'\b(?:{LABEL_WORDS})s? {LETS}' + R,
]
SAFE_RE = [re.compile(s) for s in SAFE]


def item_ref_res(labels):
    lab = '|'.join(sorted((re.escape(x) for x in labels), key=len, reverse=True)) or r'(?!x)x'
    return [
        # '1b C', 'Q1c A', '3b B, D', '5c B and C', '5b: options A and C', '1a iii' is not lettered so never matches
        re.compile(rf'{L}Q?(?P<item>{lab})(?::)? (?:[Oo]ptions? )?(?P<lets>{LETS}){R}'),
        # 'Option C in 1c', 'options A and B of 2b'
        re.compile(rf'\b[Oo]ptions? (?P<lets>{LETS}) (?:in|of) Q?(?P<item>{lab}){R}'),
    ]


class Unknown(str):
    """An unclassified letter: str() is a readable snippet; .rule() suggests a keep rule (a window around the letter that stops
    before any other single letter A-D, so a later change to a neighbouring reference does not break the rule)."""
    def __new__(cls, text, i):
        o = str.__new__(cls, text[max(0, i - 40):i + 31]); o.text, o.i = text, i; return o

    def rule(self):
        t, i = self.text, self.i
        lo, hi = i, i + 1
        while lo > 0 and i - lo < 14 and not _single(t, lo - 1): lo -= 1
        while hi < len(t) and hi - i < 15 and not _single(t, hi): hi += 1
        while hi - lo < 20 and (lo > 0 or hi < len(t)):  # too short (letters close together): widen, other letters included
            if lo > 0: lo -= 1
            if hi < len(t) and hi - lo < 20: hi += 1
        return re.escape(t[lo:hi])


def _single(t, k):
    return bool(LETTER.match(t, k)) and (k == 0 or not re.match(r'[A-Za-z0-9’\'\-]', t[k - 1]))


class Classifier:
    def __init__(self, maps, rules=(), own=None, perms=None):
        """maps: {item_label: {old_letter: new_letter}} for every lettered item of the set (identity map for unchanged items).
        rules: [{'re': pattern, 'keep': True} | {'re': pattern, 'item': label}] for this unit/document; in an 'item' rule the
        letters inside named group 'lets' (or the whole match) are remapped with that item's map. A 'replace' rule swaps the whole
        match for fixed text, only when the item's map contains 'requires_map' (else it stops: the wording must be reviewed)."""
        self.maps = maps
        self.refs = item_ref_res(list(maps))
        self.rules = [(re.compile(r['re']), r) for r in rules]
        self.used_rules = set()
        self.perms = perms or {}  # item -> perm, for 'seq' rules
        self.own = own  # {old: new} for a CFU's own option letters, or None (no own-reference forms recognised)
        self.own_res = [re.compile(x) for x in OWN] if own is not None else []

    def run(self, text):
        """-> (new_text, n_remapped_letters, unknown_snippets)"""
        edits, covered = {}, set()

        def remap_span(s, e, item):
            mp = self.maps[item]
            for mo in LETTER.finditer(text, s, e):
                i = mo.start(1)
                if i in covered: continue
                covered.add(i); edits[i] = mp.get(mo.group(1), mo.group(1))

        seq_edits = []
        # order: explicit item/seq/_self rules, then generic item references, then own references, then keep rules, then SAFE;
        # a keep rule can therefore never hide a '<part> <letter>' reference.
        for rx, r in [x for x in self.rules if not x[1].get('keep')]:
            for mo in rx.finditer(text):
                self.used_rules.add(r['re'])
                if 'replace' in r:  # fixed wording, valid only for the reviewed letter move (e.g. old B -> new A in 6b)
                    mp = self.maps.get(r['item'])
                    if mp is None or any(mp.get(k) != v for k, v in r['requires_map'].items()):
                        raise SystemExit(f'rule {r["re"]!r}: written for {r["item"]} map {r["requires_map"]}, plan gives {mp}; review the wording')
                    covered.update(range(mo.start(), mo.end()))
                    seq_edits.append((mo.start(), mo.end(), r['replace']))
                    continue
                if r.get('seq'):  # a list of names in option order, e.g. 'Akinyi, Mwende, Kiprop': permuted with the item
                    perm = self.perms.get(r['item'])
                    if perm is None: raise SystemExit(f'rule {r["re"]!r}: no permutation for {r["item"]}')
                    names = mo.group('seq').split(', ')
                    if len(names) != len(perm): raise SystemExit(f'rule {r["re"]!r}: {len(names)} names for {len(perm)} options')
                    covered.update(range(mo.start('seq'), mo.end('seq')))
                    seq_edits.append((mo.start('seq'), mo.end('seq'), ', '.join(names[o] for o in perm)))
                    continue
                s, e = (mo.start('lets'), mo.end('lets')) if 'lets' in rx.groupindex else (mo.start(), mo.end())
                if r['item'] == '_self':
                    if self.own is None: raise SystemExit(f'rule {r["re"]!r}: _self used where no own letters apply')
                    for m2 in LETTER.finditer(text, s, e):
                        i = m2.start(1)
                        if i not in covered: covered.add(i); edits[i] = self.own.get(m2.group(1), m2.group(1))
                else:
                    if r['item'] not in self.maps: raise SystemExit(f'rule {r["re"]!r}: item {r["item"]} is not a lettered item')
                    remap_span(s, e, r['item'])
        for rx in self.refs:
            for mo in rx.finditer(text):
                remap_span(mo.start('lets'), mo.end('lets'), mo.group('item'))
        for rx in self.own_res:
            for mo in rx.finditer(text):
                for m2 in LETTER.finditer(text, mo.start('lets'), mo.end('lets')):
                    i = m2.start(1)
                    if i in covered: continue
                    covered.add(i); edits[i] = self.own.get(m2.group(1), m2.group(1))
        for rx, r in [x for x in self.rules if x[1].get('keep')]:
            for mo in rx.finditer(text):
                self.used_rules.add(r['re'])
                s, e = (mo.start('lets'), mo.end('lets')) if 'lets' in rx.groupindex else (mo.start(), mo.end())
                covered.update(range(s, e))
        for rx in SAFE_RE:
            for mo in rx.finditer(text): covered.update(range(mo.start(), mo.end()))
        unknown = [Unknown(text, mo.start(1)) for mo in LETTER.finditer(text) if mo.start(1) not in covered]
        n = sum(1 for i, v in edits.items() if v != text[i])
        out = list(text)
        for i, v in edits.items(): out[i] = v
        out = ''.join(out)
        for s0, e0, rep in sorted(seq_edits, reverse=True):
            if out[s0:e0] != rep: n += 1
            out = out[:s0] + rep + out[e0:]
        return out, n, unknown


def load_rules(path, unit, doc):
    try:
        allr = json.load(open(path))['rules']
    except FileNotFoundError:
        return []
    return [r for r in allr if r['unit'] == unit and r['doc'] in (doc, '*')]


def lettered_map(old_key_idx, new_key_idx, n, anchored=()):
    """Permutation used everywhere: the correct option moves from old_key_idx to new_key_idx; anchored options (e.g. 'Both of them',
    'Neither of them') keep their places; the other distractors keep their relative order in the free places.
    -> perm with perm[new_index] = old_index."""
    free = [i for i in range(n) if i not in anchored]
    if old_key_idx in anchored:
        if new_key_idx != old_key_idx: raise ValueError('anchored key cannot move')
        return list(range(n))
    if new_key_idx not in free: raise ValueError('target is an anchored place')
    others = [i for i in free if i != old_key_idx]
    perm = list(range(n))
    it = iter(others)
    for pos in free:
        perm[pos] = old_key_idx if pos == new_key_idx else next(it)
    return perm


def letter_map(perm):
    """old letter -> new letter for a perm (perm[new] = old)."""
    return {'ABCD'[old]: 'ABCD'[new] for new, old in enumerate(perm)}


ANCHOR = re.compile(r'^(Both|Neither|All|None)\b[^.]{0,22}$', re.I)


def anchored_positions(texts):
    return tuple(i for i, t in enumerate(texts) if ANCHOR.match(t.strip()))
