"""P1 CFU placement fix, 2026-12-09 (Mark's rules: 40-minute lesson = 1 CFU, none right after a scored CER).
Run AFTER the normal pipeline for a module (source/cfu_<module>.py via mkjson_nomanifest, then balance_answers.py):
    python3 -I cfu_fix_2026-12-09.py bio_2_1 ...        (no args = all modules listed below)
Moves the CFUs listed in RESERVE from 'cfus' to a new top-level 'reserveCfus' list (same fields + 'reserveReason'),
so decks build only 'cfus'. Idempotent. Answer letters are NOT rebalanced: the kept CFUs keep the letters they had.
The re-placements (when / nextActivity / phaseTag) are edited directly in the cfu_<module>.py sources.
Never touches MANIFEST.json."""
import sys, json
H = '/home/markk/ares/cbe-generation-system/data/cfu_pilot_2026-12-06/'
# module: [(lesson, code, text that starts the CFU's 'when', reason)]
RESERVE = {
 'chem_3_1': [(4, 'M3', 'After groups finish the data card and th', "RESERVED 2026-12-09 on Mark's decision (P1 recommendation): the CFU asks why lemon juice has the lower pH than vinegar, which is the answer to the pairs' CER prompt, and costs 5 of 40 minutes while Observe is already cut. The CER is the check. If wanted later, swap in a transfer item (for example pH 3.5 against pH 5).")],
 'bio_3_1': [(3, 'M3', 'After Explain Phase Part A (th', "HELD 2026-12-09 (issue #31): teacherCheck says the Biology lead must confirm the aphid and surface-poison claim before release; no confirmation on file. Not built into decks until confirmed.")],
 'bio_2_1': [(4, 'M8', 'After the evidence reading', "40-minute lesson allows 1 CFU. M1 (water is a raw material) is kept: the guided discussion that builds the equation depends on it. M8 (chlorophyll is not used up) also clashes with the lesson plan, which lists chlorophyll among the four raw materials; teacher check before any use.")],
 'bio_2_3': [(2, 'M2', 'After the guided reading', "40-minute lesson allows 1 CFU. M1 (stomata, the main site of gas exchange) is kept: the label cards and the connect-back questions depend on it. Pneumatophores are a side example.")],
 'bio_3_2': [(6, 'M4', 'After learners find the septum', "40-minute lesson allows 1 CFU. M5 (the path of blood through the heart) is kept: the three-sentence circuit summary depends on it. M4 (the septum) came only about 8 minutes before M5.")],
 'bio_3_3': [(5, 'M9', 'After the Molecule Narration', "40-minute lesson allows 1 CFU. M3 (gases move by diffusion) is kept: the Oxygen Journey diagram depends on it. M9 also sat right after the Driving Question Board question, which is not allowed.")],
 'chem_1_1': [(6, 'M6', 'After groups explain one label item', "Added 2026-12-12 when chem_1_1 was restored (Mark: 'It should be included'). 40-minute lesson allows 1 CFU, and this one sat right after the CER statement (rule 4: no CFU right after a CER; the CER is the check). M5 (a label's caution or dose message is a safety instruction) is kept: the CER on one label item depends on it."),
              (7, 'M7', 'After groups sort the six Kenyan scenario', "Added 2026-12-12 when chem_1_1 was restored. 40-minute lesson allows 1 CFU. M4 (antacid and paracetamol behave differently, shown by the vinegar demo and data card) is kept: the group explanation of Wanjiru's puzzle depends on it. The scenario sort already has learners explain each 'correct use' or 'misuse' choice aloud.")],
 'chem_1_3': [(5, 'M4', 'After groups fill the Electron Counter table', "40-minute lesson allows 1 CFU. M5 (the smaller change to a full outer level) is kept: the CER on why sodium loses one electron rather than gains seven depends on it."),
              (6, 'M5', 'After the Na', "40-minute lesson allows 1 CFU. M6 (a cation keeps its protons, loses electrons) is kept: the rule writing and the Na+ and Ne CER depend on it. M5 sat during the Li, Be, N and S prediction task, not after an activity, and under 15 minutes after M6.")],
 'phys_1_1': [(4, 'calc', 'After the dam-base calculation', "80-minute lesson allows 2 CFUs, but the two L4 CFUs cannot sit 15 minutes apart: on the SoW clock the end of Part A (about minute 23) and the end of Part B (about minute 33) are 10 minutes apart, and the Explain Task 2 slot (minute 44) is 11 minutes after Part B. The M1 CFU (pressure depends on depth, not on how much water or how wide the lake is) is kept: the area cancels in the Part A derivation and Part B and the Explain tasks depend on it. The calculation CFU (diver at 25 m) repeats the L4 exit ticket, which asks the pressure at 25 m in Lake Victoria."),
              (3, 'M2', 'After learners meet the same stream', "40-minute lesson allows 1 CFU. M3 (a denser liquid gives more pressure at the same depth) is kept: the explanations and the CER depend on it. Direction is the easiest of the three ideas and M2 sat only minutes from M3."),
              (5, 'M6', 'After the altitude data', "40-minute lesson allows 1 CFU. M5 (air presses on every surface; suction does not pull) is kept: all of the Explain steps depend on it. M6 (pressure falls with height) is built on M5 and sat in the Explain phase, close to M5.")],
 'phys_1_2': [(3, 'M2', 'After the teacher shades the triangle', "40-minute lesson allows 1 CFU. M8 (stored energy is the area under the graph, Ep = 1/2 kx squared) is kept: Worked example A depends on it. M2 (straight line to the limit of proportionality, then a curve) came only a few minutes earlier.")],
 'phys_1_3': [(5, 'M5', 'After Card B', "40-minute lesson allows 1 CFU. The Card A CFU (longer structure, bigger gap) is kept: the whole-class steel beam example depends on it. The bimetallic strip is an application that nothing later in the lesson depends on, and each group studies only one card.")],
 'phys_2_1': [(10, 'M7', 'After learners record what they hear', "40-minute lesson allows 1 CFU. M8 (the siren sends the same note; waves arrive closer together or further apart) is kept: the CER on why the pitch changes depends on it. M7 (loudness versus pitch) is a separate idea that the data table does not depend on.")],
 'phys_3_3': [(3, 'M5', 'After pairs explain', "40-minute lesson allows 1 CFU. M4 (warming frees more electrons) is kept: the energy band diagram depends on it. M5 came right after pairs explained (partner talk) and under 10 minutes after M4.")],
 'phys_4_2': [(5, 'M6', 'After Component 2', "40-minute lesson allows 1 CFU. M7 (Hubble is a reflecting telescope) is kept: the comparison table of telescope types depends on it. M6 (JWST finds gases without a visit) rests on spectra that were only shown in a video, not taught; teacher check before any use.")],
}
for m in (sys.argv[1:] or RESERVE):
    f = H + f'substrands/{m}.json'; j = json.load(open(f)); rs = j.setdefault('reserveCfus', [])
    for lesson, code, w, why in RESERVE.get(m, []):
        hit = [c for c in j['cfus'] if c['lesson'] == lesson and c['code'] == code and c['when'].startswith(w)]
        if not hit:
            assert any(c['lesson'] == lesson and c['code'] == code for c in rs), (m, lesson, code, 'not found')
            continue
        assert len(hit) == 1, (m, lesson, code)
        c = hit[0]; j['cfus'].remove(c); c['reserveReason'] = why; rs.append(c)
    if not rs: del j['reserveCfus']
    # lessons table: a lesson with no remaining CFU must say so (the docx builder reads it)
    have = {c['lessonId'] for c in j['cfus']}
    for l in j.get('lessons', []):
        if l.get('cfu') and l.get('lessonId') not in have and l.get('lesson') not in {c['lesson'] for c in j['cfus']}:
            l['cfu'] = False; l['reason'] = l.get('reason') or 'Its only CFU is held in reserveCfus (see reserveReason).'
    # keep key order: reserveCfus right after cfus
    out = {}
    for k, v in j.items():
        if k == 'reserveCfus': continue
        out[k] = v
        if k == 'cfus' and rs: out['reserveCfus'] = rs
    json.dump(out, open(f, 'w'), indent=1, ensure_ascii=False)
    print(m, 'cfus', len(out['cfus']), 'reserve', len(out.get('reserveCfus', [])))
