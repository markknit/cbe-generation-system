"""Helper for v2 CFU drafts: C(...) builds one cfu dict with the correct option first (letter A; balance_answers.py rebalances)."""
def C(n, tag, when, nxt, big, code, codeText, q, right, wrongs, rc, reteach, pre, teacher=''):
    # right=(option text, note); wrongs=[(option text, code, what the learner thinks, reasoning quote)] x3
    L = 'BCD'
    opts = [right[0]] + [w[0] for w in wrongs]
    wrong = [(L[i], w[1], w[2]) for i, w in enumerate(wrongs)]
    reasons = ['A reasoning: "%s"' % rc] + ['%s reasoning: %s' % (L[i], w[3]) for i, w in enumerate(wrongs)]
    ifs = ['About 8 in 10 show A with a reason: say the answer and reason in one sentence, then move on.',
           'Many choose B, C or D: 3-minute reteach. ' + reteach]
    if len(q) > 115: print('LONG Q', n, len(q), q)
    for o in opts:
        if len(o) > 85: print('LONG OPT', n, len(o), o)
    return dict(n=n, tag=tag, when=when, next=nxt, big=big, code=code, codeText=codeText, q=q, opts=opts, ans='A',
                correct='A. ' + right[1], wrong=wrong, reasons=reasons, ifs=ifs, pre=pre, teacher=teacher)


def R(reason, c):
    """Mark a C() entry as a reserve CFU: not built into decks, written to the JSON list 'reserveCfus' with 'reserveReason'."""
    c['reserveReason'] = reason
    return c


def split_reserve(cfus, spec, adjust=None):
    """Mark's 40-minute rule (2026-12-09): a 40-minute lesson allows ONE CFU. spec={(lesson n, unique substring of the question): reserveReason} moves those CFUs out of the build list.
    adjust={(n, question substring): {'when':..., 'next':...}} re-places a kept CFU. Returns (kept, reserve); 'cfus' holds only what decks build, 'reserveCfus' keeps the rest."""
    def hit(c, key): return c['n'] == key[0] and key[1] in c['q']
    for key in list(spec) + list(adjust or {}):
        assert sum(hit(c, key) for c in cfus) == 1, ('no unique match', key)
    reserve = [dict(c, reserveReason=spec[k]) for c in cfus for k in spec if hit(c, k)]
    kept = [c for c in cfus if not any(hit(c, k) for k in spec)]
    for c in kept:
        for k, v in (adjust or {}).items():
            if hit(c, k): c['when'] = v['when']; c['next'] = v['next']
    return kept, reserve
