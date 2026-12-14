"""Shared helpers for the re-lettering scripts (P0 brief 20261214T035603Z-P1)."""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
RULES = os.path.join(HERE, 'letter_rules.json')
LET = 'ABCD'


def cfu_dir(root): return os.path.join(root, 'data/cfu_pilot_2026-12-06/')


def load_json_keep(path):
    raw = open(path, encoding='utf-8').read()
    return json.loads(raw), raw.endswith('\n')


def dump_json_keep(obj, path, newline):
    s = json.dumps(obj, indent=1, ensure_ascii=False)
    open(path, 'w', encoding='utf-8').write(s + ('\n' if newline else ''))


def apply_perm(lst, perm):
    """perm[new] = old"""
    return [lst[o] for o in perm]


def add_args(ap):
    ap.add_argument('--root', default=DEFAULT_ROOT)
    ap.add_argument('--plan', required=True)
    ap.add_argument('--units', help='comma list (default: every unit in the plan for this step)')
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument('--dry-run', action='store_true')
    g.add_argument('--apply', action='store_true')
    ap.add_argument('--rules', default=RULES)


def fail(msgs):
    for m in msgs: print('ERROR', m)
    print(f'{len(msgs)} error(s): nothing written.')
    sys.exit(2)
