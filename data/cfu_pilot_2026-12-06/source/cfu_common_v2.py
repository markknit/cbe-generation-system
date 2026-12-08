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
