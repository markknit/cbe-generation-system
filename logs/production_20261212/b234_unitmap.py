"""Shared unit-map titles for the named units only (same rule as unitmap_titles.py: per lesson the short title most decks use; ties ->
the lesson's own deck, else the shortest), then rebuild the changed decks from spec (no model call).
  python3 logs/production_20261212/b234_unitmap.py PLAN.json [--apply] 'Essential Mathematics/SS2.2_Reflection' ..."""
import json, glob, collections, sys, os
sys.path.insert(0, 'src'); sys.path.insert(0, 'scripts')
args = [a for a in sys.argv[1:] if not a.startswith('--')]
apply = '--apply' in sys.argv
plan_out, units = args[0], args[1:]
root = 'data/presentations_specs_grade10'
out = {}
for unit in units:
    ud = os.path.join(root, unit)
    specs = sorted(glob.glob(ud + '/L*.spec.json'), key=lambda p: int(os.path.basename(p)[1:].split('.')[0]))
    S = {p: json.load(open(p, encoding='utf8')) for p in specs}
    lens = collections.Counter(len(s.get('unit_map_titles') or []) for s in S.values())
    N = lens.most_common(1)[0][0]
    assert N == len(S), (unit, N, len(S))
    shared, ties = [], []
    for i in range(N):
        c = collections.Counter(s['unit_map_titles'][i] for s in S.values() if len(s.get('unit_map_titles') or []) == N)
        top = c.most_common(); best = top[0][1]
        tied = [t for t, k in top if k == best]
        if len(tied) > 1:
            own = specs[i]
            ownt = S[own]['unit_map_titles'][i] if len(S[own].get('unit_map_titles') or []) == N else None
            pick = ownt if ownt in tied else sorted(tied, key=lambda t: (len(t), t))[0]
            ties.append((i + 1, top[:3], pick)); shared.append(pick)
        else:
            shared.append(top[0][0])
    diff = [os.path.basename(p) for p, s in S.items() if s.get('unit_map_titles') != shared]
    out[unit] = {'n': N, 'length_counts': dict(lens), 'shared': shared, 'ties': ties, 'decks_changing': diff}
    print(f"{unit}: {len(S)} decks, map length {dict(lens)}, change {len(diff)}, ties {len(ties)}")
json.dump(out, open(plan_out, 'w'), indent=1, ensure_ascii=False)
if apply:
    import generate_deck as gd, stamp_ids
    bad = n = 0
    for unit, v in out.items():
        subj, sub = unit.split('/')
        dp = os.path.abspath(stamp_ids.data_for(subj, sub))
        for f in v['decks_changing']:
            p = os.path.join(root, unit, f); s = json.load(open(p, encoding='utf8'))
            s['unit_map_titles'] = list(v['shared']); json.dump(s, open(p, 'w', encoding='utf8'), indent=1, ensure_ascii=False)
            ln = int(f[1:].split('.')[0])
            decks = glob.glob(os.path.join('data/outputs/presentations_grade10/Grade10', subj, sub, f'*_L{ln}_*.pptx'))
            assert len(decks) == 1, (unit, ln, decks)
            pr, _ = gd.build_and_validate(dp, ln, p, decks[0]); n += 1; bad += bool(pr)
            print(('OK  ' if not pr else 'FAIL'), unit, f'L{ln}', '; '.join(pr)[:300], flush=True)
    print(f'rebuilt {n}, with problems {bad}')
