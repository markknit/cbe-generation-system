"""Shared helper for the Physics v2 CFU drafting scripts: mk(...) builds one cfu dict for mkjson.make (correct option is A before balance_answers.py)."""
def mk(n, tag, when, nxt, big, code, ct, q, good, gnote, greason, wrongs, reteach, pre, teacher=''):
    opts = [good] + [w[0] for w in wrongs]
    wrong = [(L, w[1], w[2]) for L, w in zip('BCD', wrongs)]
    reasons = ['A reasoning: "%s"' % greason] + ['%s reasoning: "%s" (%s).' % (L, w[3], w[1]) for L, w in zip('BCD', wrongs)]
    ifs = ['About 8 in 10 show A with a reason: say the answer and reason in one sentence, then move on.',
           'Many choose B, C or D: 3-minute reteach. ' + reteach]
    return dict(n=n, tag=tag, when=when, next=nxt, big=big, code=code, codeText=ct, q=q, opts=opts, ans='A', correct='A. ' + gnote,
                wrong=wrong, reasons=reasons, ifs=ifs, pre=pre, teacher=teacher)
