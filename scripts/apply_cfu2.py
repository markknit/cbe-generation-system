#!/usr/bin/env python3
"""Apply the CFU steps (Build Manual: Finding, counting and placing CFUs) to the sample specs.
Removes every CFU slide (minutes go back to the slide before it), then inserts the planned one(s).
Usage: apply_cfu2.py SPEC_ROOT"""
import json, sys, copy, glob, os

PLAN = {
 'SS1.1_Cell_Structure': dict(
   big=["Each specialised plant cell has features that suit its job (shape and structure fit function)."],
   cfus=[dict(after='Defend one match', about='how a cell\'s features fit its job',
     reteach="Re-show the xylem vessel and the root hair cell side by side. Ask: which feature lets it do its job (hollow tube for carrying water; long thin extension for absorbing)? Students point to the feature on their card, then match one new feature to a job before moving on.")]),
 'SS1.2_Chemicals_of_Life': dict(
   big=["After lunch, blood glucose falls because cells take glucose out of the blood and use it (respiration) or store it (glycogen)."],
   cfus=[dict(after='How did the cards move?', about='where glucose goes after it enters the blood',
     reteach="Re-run the card loop slowly with one volunteer holding the glucose card: blood to cell, then respiration or glycogen. Pause at each step and ask 'is glucose still in the blood now?' Then ask one similar question about a different time point.")]),
 'SS2.1_Plant_Nutrition': dict(
   big=["A leaf is built in layers, with stomata that let gases in and out, so that it can capture light and exchange gases."],
   cfus=[dict(after='Your turn: Look for one stoma', about='what the leaf layers and stomata do',
     reteach="Hold up the cross-section sketch. Trace one path: air enters through a stoma, spreads in the air spaces, reaches the cells that make food. Students label the stoma and air space on their own sketch, then answer one similar question before moving on.")]),
 'SS2.2_Plant_Transport': dict(
   big=["Water enters the root passively by osmosis, but mineral ions are taken in by active transport against their concentration gradient."],
   cfus=[dict(after='Do mineral ions enter the same way?', about='osmosis vs active transport in roots',
     reteach="Use the potato-strip result: water moved without energy, from high to low water concentration. Contrast with a mineral ion moving from low to high concentration, which needs energy from the cell. Students sort three statements into 'osmosis' or 'active transport' before moving on.")]),
 'SS2.3_Plant_Gaseous_Exchange_and_Respiration': dict(
   big=["The bubbles come from the leaf itself, so what we see is evidence about what the leaf does, not about the water."],
   cfus=[dict(after='What We Observed', about='where the bubbles come from',
     reteach="Return to the two beakers. Ask students to point to where each bubble starts on the leaf, then say what that location tells us. Keep observation (what we see) separate from explanation (what we think). Ask one similar question about a different beaker.")]),
 'SS3.2_Animal_Transport': dict(
   big=["A transfusion is safe only if the recipient has no antibodies against the donor's red-cell antigens (ABO and Rhesus)."],
   cfus=[dict(after='Extend the grid to Rh+ and Rh−', about='ABO and Rh compatibility',
     reteach="Use two students as donor and recipient with antigen and antibody cards. Check: does the recipient's plasma carry an antibody against the donor's red-cell antigen? Repeat for one safe and one unsafe pair, then ask one similar question about a different pair.")]),
 'SS3.3_Animal_Gaseous_Exchange_and_Respiration': dict(
   big=["RQ is carbon dioxide produced divided by oxygen used, and its value tells which fuel the muscles used most (about 1.0 carbohydrate, about 0.7 fat)."],
   cfus=[dict(after='Explain the ratio, then name the fuel', about='what an RQ value tells us',
     reteach="Rework one gas pair on the board: divide CO2 by O2, then place the answer on the 0.7 to 1.0 line. Students calculate a second pair and say which fuel it points to before moving on.")]),
}
LEN = {}

def fix_notes(cf, prev_title, next_title, about, reteach, big):
    return {
     'do': ["Show the slide. Give 30 seconds of silent thinking. Say 'show me.' Scan the cards; count roughly how many are correct."],
     'say': ["MISCONCEPTIONS: what each wrong answer reveals. Targets Misconception #__: to be assigned from the unit's misconception list after the pre/post is finished."],
     'wait_time': '',
     'look_for': ["The correct answer and reason for the big idea: " + big[0] + " (Question, options and reasons are written after the pre/post is finished.)"],
     'if_then': ["Most students (about 8 in 10) are correct: say the right answer and why in one sentence, then move on to '%s'." % next_title,
                 "Many are wrong: do a 3-5 minute reteach. %s" % reteach,
                 "The class is split: pair a correct student with an incorrect one for 1 minute to convince each other, then show again."],
     'why_this_works': 'A whole-class response shows the teacher, not just the confident few, whether the big idea has landed before the next activity builds on it.',
     'answer_key': [], 'science_note': ''}

def main(root):
    for key, plan in PLAN.items():
        f = glob.glob(os.path.join(root, 'Biology', key, 'L*.spec.json'))[0]
        s = json.load(open(f)); sl = s['slides']
        if s['glance'].get('big_ideas'): print(key, 'already done'); continue
        tpl = copy.deepcopy([x for x in sl if x['check_for_understanding']][0])
        # 1. remove all CFU slides, minutes back to the slide before
        out = []
        for x in sl:
            if x['check_for_understanding']:
                out[-1]['minutes'] += x['minutes']
            else: out.append(x)
        sl = out
        # 2. insert planned CFUs; minutes come from the largest slide in the same phase
        for c in plan['cfus']:
            i = next(j for j, x in enumerate(sl) if x['title'] == c['after'])
            ph = sl[i]['phase']
            for _ in range(3):  # take one minute at a time from the longest slide of the same phase
                d = max((x for x in sl if x['phase'] == ph and not x['check_for_understanding']), key=lambda x: x['minutes'])
                assert d['minutes'] > 1, (key, 'no minutes to give')
                d['minutes'] -= 1
                for t in d['timers']:
                    m, ss = map(int, t['time'].split(':'))
                    if m > d['minutes']: t['time'] = '%d:00' % d['minutes']
            nxt = sl[i + 1]['title'] if i + 1 < len(sl) else 'the next slide'
            n = copy.deepcopy(tpl); n['phase'] = ph; n['minutes'] = 3; n['cfu_about'] = c['about']
            n['notes'] = fix_notes(n, c['after'], nxt, c['about'], c['reteach'], plan['big'])
            n['time_note'] = '2-3 minutes; whole class answers at once.'
            n['timers'] = [{'label': 'Answer and reason', 'time': '3:00'}]
            sl.insert(i + 1, n)
        s['slides'] = sl
        s['glance']['big_ideas'] = plan['big']
        json.dump(s, open(f, 'w'), indent=1, ensure_ascii=False)
        at = 0; st = []
        for x in sl:
            if x['check_for_understanding']: st.append(at)
            at += x['minutes']
        print(key, 'CFU at slide-minute', st, 'min slide minutes', min(x['minutes'] for x in sl))

if __name__ == '__main__': main(sys.argv[1])
