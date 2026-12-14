"""AST helpers: find the multiple-choice option lists in a pre/post builder source and reorder them in place.
An option list is a list literal of 3 or 4 tuples whose second element is a code string or None, with exactly one None (the key).
It is labelled by the item code: mcq("<code>", ...) first argument, or dict(p="<part>", ..., opts=[...])."""
import ast


def _is_optlist(node):
    if not isinstance(node, ast.List) or len(node.elts) not in (3, 4): return False
    if not all(isinstance(e, ast.Tuple) and len(e.elts) >= 2 for e in node.elts): return False
    nones = [isinstance(e.elts[1], ast.Constant) and e.elts[1].value is None for e in node.elts]
    return sum(nones) == 1


def _const(n):
    return n.value if isinstance(n, ast.Constant) else None


def find_option_lists(src):
    """-> (labelled, unlabelled). labelled: list of dict(label, node, key, n, lineno). unlabelled: option-like lists not tied to a label."""
    tree = ast.parse(src)
    labelled, seen = [], set()
    for node in ast.walk(tree):
        if not isinstance(node, ast.Call): continue
        fn = node.func.id if isinstance(node.func, ast.Name) else (node.func.attr if isinstance(node.func, ast.Attribute) else None)
        lst, label = None, None
        if fn == 'mcq' and len(node.args) >= 4 and _is_optlist(node.args[3]):
            lst, label = node.args[3], _const(node.args[0])
        elif fn == 'dict':
            kw = {k.arg: k.value for k in node.keywords if k.arg}
            if 'opts' in kw and _is_optlist(kw['opts']):
                lst, label = kw['opts'], _const(kw.get('p')) or _const(kw.get('code'))
        if lst is None: continue
        if label is None: raise SystemExit(f'line {lst.lineno}: option list without a constant label')
        key = [i for i, e in enumerate(lst.elts) if isinstance(e.elts[1], ast.Constant) and e.elts[1].value is None][0]
        labelled.append(dict(label=label, node=lst, key=key, n=len(lst.elts), lineno=lst.lineno))
        seen.add(id(lst))
    unl = [n for n in ast.walk(tree) if _is_optlist(n) and id(n) not in seen]
    return labelled, unl


def _offsets(b):
    starts = [0]
    for i, ch in enumerate(b):
        if ch == 0x0A: starts.append(i + 1)
    return starts


def find_parallel_lists(src, sizes):
    """Lists that hold one value per option, keyed by item label, in a dict assigned to NUM (the maths builders' numeric option
    values, used by their rank check). -> {label: ast.List}. Any other dict keyed by item labels with lists of option length is an
    error (an unknown parallel structure would silently go out of step)."""
    out = {}
    for n in ast.walk(ast.parse(src)):
        if not isinstance(n, ast.Dict): continue
        hits = [(k.value, v) for k, v in zip(n.keys, n.values) if isinstance(k, ast.Constant) and k.value in sizes
                and isinstance(v, (ast.List, ast.Tuple)) and len(v.elts) == sizes[k.value]]
        if not hits: continue
        out.setdefault('_dicts', []).append(n)
        for k, v in hits:
            if k in out: raise SystemExit(f'two parallel lists for {k}')
            out[k] = v
    names = set()
    for n in ast.walk(ast.parse(src)):
        if isinstance(n, ast.Assign) and isinstance(n.value, ast.Dict) and isinstance(n.targets[0], ast.Name): names.add((n.value.lineno, n.targets[0].id))
        if isinstance(n, ast.keyword) and isinstance(n.value, ast.Dict): names.add((n.value.lineno, n.arg))
    for d in out.pop('_dicts', []):
        nm = [x for l, x in names if l == d.lineno]
        if nm != ['NUM']: raise SystemExit(f'line {d.lineno}: dict {nm} keyed by item labels with one value per option; only NUM is known')
    return out


def reorder_source(src, perms):
    """perms: {label: perm} where perm[new_index] = old_index. Rewrites only the element slices of each option list and of its
    NUM list (find_parallel_lists); returns new source."""
    labelled, _ = find_option_lists(src)
    by = {}
    for x in labelled:
        if x['label'] in by: raise SystemExit(f'label {x["label"]} appears twice')
        by[x['label']] = x
    par = find_parallel_lists(src, {x['label']: x['n'] for x in labelled})
    b = src.encode('utf-8'); st = _offsets(b); edits = []
    for label, perm in perms.items():
        if label in par:
            pl = par[label]
            spans = [(st[e.lineno - 1] + e.col_offset, st[e.end_lineno - 1] + e.end_col_offset) for e in pl.elts]
            texts = [b[s:e] for s, e in spans]
            for i, (s, e) in enumerate(spans): edits.append((s, e, texts[perm[i]]))
        if label not in by: raise SystemExit(f'label {label} not found in source')
        x = by[label]
        if sorted(perm) != list(range(x['n'])): raise SystemExit(f'{label}: bad permutation {perm} for {x["n"]} options')
        spans = [(st[e.lineno - 1] + e.col_offset, st[e.end_lineno - 1] + e.end_col_offset) for e in x['node'].elts]
        texts = [b[s:e] for s, e in spans]
        for i, (s, e) in enumerate(spans): edits.append((s, e, texts[perm[i]]))
    for s, e, t in sorted(edits, reverse=True): b = b[:s] + t + b[e:]
    out = b.decode('utf-8'); ast.parse(out)
    return out
