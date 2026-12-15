#!/usr/bin/env python3
"""Build Biology_Animal_Gaseous_Exchange_and_Respiration_v2 from v1 (method of prepost_v2_phys_2_1.py; helpers in prepost_v2_common.py).
v1 had 12 codes (over the cap of 9): merged to 9, one new code (exercise response), two lines swapped.
Run: python3 -I data/cfu_pilot_2026-12-06/source/prepost_v2_bio_3_3.py   (from repo root; venv for python-docx)"""
import sys; sys.path.insert(0, "/home/markk/ares/cbe-generation-system/data/cfu_pilot_2026-12-06/source")
from prepost_v2_common import *
EDITS = {"QuestionBooklet": [
  ("iii.  Yeast in dough makes ethanol and carbon dioxide when it respires without oxygen.",
   "iii.  Breathing and pulse rise in exercise to cool the body, not to bring oxygen to the muscles."),
  ("C.  The air at Nyando is hotter than the air in the bank, so he breathes faster.",
   "C.  The air at Nyando is hotter than the air in the bank, so he breathes faster to cool his body."),
  # BIO-N-24 (r2; Mark 2026-12-14): print the fuel RQ values in the Q5 stem; the key keeps 5a A (0.7) and 5b C (fat). No line added.
  ("A clinical officer at a hospital in Kisumu measures the gases for a patient who is resting and has not eaten since yesterday. In one minute the patient uses 300 mL of oxygen and produces 210 mL of carbon dioxide (sample figures). The respiratory quotient is found with RQ = carbon dioxide produced ÷ oxygen used. RQ has no unit.",
   "A clinical officer at a hospital in Kisumu measures the gases for a patient who is resting and has not eaten since yesterday. In one minute the patient uses 300 mL of oxygen and produces 210 mL of carbon dioxide (sample figures). The respiratory quotient is found with RQ = carbon dioxide produced ÷ oxygen used. RQ has no unit. The RQ of each fuel: carbohydrate 1.0, protein about 0.9, fat 0.7."),
], "TeacherGuide": [("DRAFT v1 FOR REVIEW", "DRAFT v2 FOR REVIEW")]}

# v1 code -> v2 code: M1,M2->M1; M3,M4->M2; M5->M3; M6->M4; M7,M8,M9->M5; M10->M6; M11->M7; M12->M8; new M9
NEW = {
 "M1": ("Respiratory surface or organ wrong: a thick, dry or small surface is as good for gas exchange as a thin, moist, large one (or a thick wall holds oxygen in); or gills store or pump oxygen; or an insect breathes through its mouth and the blood carries the air.",
        "Characteristics and adaptations of respiratory surfaces: large area, thin wall, moist, blood supply; respiratory surfaces of the earthworm, fish, insect and mammal; air tubes reach insect cells (L2, L3). The unit's flat plastic sheet against crumpled sponge prediction.",
        "Wrong features or job for a respiratory surface or organ"),
 "M2": ("Breathing movements or pressure are wrong: the lungs pull air in by themselves, the diaphragm moves up or the ribs move down when we breathe in; or a bigger chest gives a higher pressure, or air moves from low to high pressure.",
        "Mechanism of breathing in humans: pressure and volume changes; the bottle model (L4). The unit names 'the lungs pull air in' and 'the diaphragm moves up during inhalation'.",
        "Breathing movements, or pressure and volume, wrong"),
 "M3": ("Gas moves by being pumped or pushed, from less to more, or the wrong way; red blood cells play no part.",
        "The Oxygen Journey: diffusion gradient, haemoglobin, heart as pump only (L5).", "Gas pumped, or moves from less to more"),
 "M4": ("Oxygen is itself the energy or the fuel, so energy comes straight from breathing.",
        "Oxygen enables glucose to release energy (L6); burning legs (L7).", "Oxygen is the energy or the fuel"),
 "M5": ("Anaerobic respiration or oxygen debt is wrong: muscles make ethanol, or no energy can be released without oxygen; or anaerobic respiration releases as much energy as aerobic respiration, or more; or oxygen debt is a store of oxygen that is breathed out, or a tired set of lungs.",
        "Comparison of aerobic, lactic acid and ethanol routes; energy released: high for aerobic, low for anaerobic; oxygen debt = the extra oxygen needed after exercise to clear lactic acid (L6, L7).",
        "Anaerobic respiration or oxygen debt wrong (ethanol, no energy, as much energy, stored oxygen)"),
 "M6": ("RQ shows how much energy is used, or the fuels are matched to the wrong RQ values.",
        "RQ = CO2 produced ÷ O2 used; RQ shows the fuel, not the amount of energy (L8).", "RQ shows how much energy is used"),
 "M7": ("The rate of respiration keeps rising with temperature, or temperature makes no difference.",
        "Temperature investigation with yeast; best temperature; enzymes damaged by heat (L9).", "Rate keeps rising, or temperature does not matter"),
 "M8": ("Energy requirement depends on one thing only (age or size), or is the same for people who eat the same food.",
        "Age, activity, body size and physiological state (L8).", "Energy need depends on one thing only"),
 "M9": ("Breathing and pulse rise in exercise for the wrong reason (to cool the body, or because the lungs are short of air), not to bring oxygen to the muscles so that they can release energy.",
        "The anchoring step-up data: breathing and pulse rise because working muscle cells need more oxygen to release energy (L1); the oxygen journey and the heart as pump (L5); the Final Explanation of the body's response to exercise (L12).",
        "Breathing and pulse rise only to cool the body, not to bring oxygen to muscles"),
}
def code_tables(d):
    for t in d.tables:
        if t.rows[0].cells[0].text == "Code" and len(t.columns) == 3 and len(t.rows) > 9:
            which = 1 if t.rows[0].cells[1].text.startswith("What") else 2
            if which == 1: which = "what"
            else: which = "short"
            rows = [r for r in t.rows if re.fullmatch(r"M\d+", r.cells[0].text.strip())]
            assert len(rows) == 12, len(rows)
            for i, r in enumerate(rows):
                if i < 9:
                    k = f"M{i+1}"
                    if which == "what": set_text(r.cells[1].paragraphs[0], NEW[k][0]); set_text(r.cells[2].paragraphs[0], NEW[k][1])
                    else: set_text(r.cells[1].paragraphs[0], NEW[k][2])
                else: t._tbl.remove(r._tr)
def key(d, part, old, new, col=2, ): edit_key(d, part, col, old, new)
def extra_guide(d):
    sub(d, "The formula is given; the numbers divide exactly. The RQ values of the fuels are not given.",
        "The formula is given; the numbers divide exactly. The RQ values of the fuels are printed in the stem (carbohydrate 1.0, protein about 0.9, fat 0.7; BIO-N-24, 14 December 2026), so 5b checks that learners use the RQ to name the fuel; 0.7 is accepted as fat.", 1)
    code_tables(d)
    key(d, "1a", "i: M1   ii: M1   iii: M2", "i: M1   ii: M1   iii: M1")
    key(d, "1b", "A: SF   B: M1   D: M2", "A: SF   B: M1   D: M1")
    key(d, "1c", "B: M1   C: M2   D: SF", "B: M1   C: M1   D: SF")
    key(d, "2a", "i: M3   ii: M3   iii: M4", "i: M2   ii: M2   iii: M2")
    key(d, "2b", "A: M3   C: M3   D: M4", "A: M2   C: M2   D: M2")
    key(d, "2c", "A: M4   B: M3   C: SF", "A: M2   B: M2   C: SF")
    key(d, "3a", "i: M5   ii: M5   iii: M5", "i: M3   ii: M3   iii: M3")
    key(d, "3b", "A: M5   B: M5   C: M6", "A: M3   B: M3   C: M4")
    key(d, "3c", "A: M5   C: M6   D: SF", "A: M3   C: M4   D: SF")
    key(d, "4a", "i T   ii F   iii T", "i T   ii F   iii F", col=1)
    key(d, "4a", "i: M6   ii: M7   iii: M7", "i: M4   ii: M5   iii: M9")
    key(d, "4b", "B: M9   C: M7   D: M6", "B: M5   C: M5   D: M4")
    key(d, "4c", "A: M8   C: M7   D: SF", "A: M5   C: M5   D: SF")
    key(d, "5b", "A: M10   B: M10   D: M10", "A: M6   B: M6   D: M6")
    key(d, "6a", "i: M12   ii: M12   iii: M12", "i: M8   ii: M8   iii: M8")
    key(d, "6b", "A: M12   B: M6   C: SF", "A: M8   B: M4   C: M9")
    key(d, "6c", "B: M12   C: M10   D: SF", "B: M8   C: M6   D: SF")
    key(d, "7a", "i: M11   ii: M11   iii: M11", "i: M7   ii: M7   iii: M7")
    key(d, "7b", "A: M11   C: M11", "A: M7   C: M7")
    # KICD / lesson table
    edit_row(d, "Question", "4  The Burning Legs", 1, "d) describe the process of aerobic and anaerobic respiration; KICD content: oxygen debt; link to f) (breathing and pulse rise in exercise to bring oxygen to the muscles, line 4a iii)", head1="KICD")
    edit_row(d, "Question", "4  The Burning Legs", 2, "L1, L6, L7, L12", head1="KICD")
    edit_row(d, "Question", "6  Two Workers", 2, "L1, L8", head1="KICD")
    # Q-by-Q notes
    sub(d, "with the blood carrying the air (M2).", "with the blood carrying the air (also M1).", 1)
    sub(d, "(M3; the unit names both), or that a bigger chest gives a higher pressure (M4).", "(M2; the unit names both), or that a bigger chest gives a higher pressure (also M2).", 1)
    sub(d, "play no part (M5), or that oxygen is itself the energy or the fuel (M6;", "play no part (M3), or that oxygen is itself the energy or the fuel (M4;", 1)
    sub(d, "and keep the muscle route (lactic acid) apart from the yeast route (ethanol and carbon dioxide) (Lessons 6 and 7).",
        "and keep the muscle route (lactic acid) apart from the ethanol route, and know that breathing and pulse rise in exercise to bring more oxygen to the muscles for energy release (line 4a iii) (Lessons 1, 6, 7 and 12).", 1)
    sub(d, "Learners may think muscles make ethanol, or that no energy is released without oxygen (M7), that anaerobic respiration gives a lot of energy (M8), that oxygen debt is a store of oxygen (M9), or that oxygen is energy (M6).",
        "Learners may think muscles make ethanol, that no energy is released without oxygen, that anaerobic respiration gives a lot of energy, or that oxygen debt is a store of oxygen (all M5), that oxygen is energy (M4), or that breathing and pulse rise in exercise only to cool the body (M9, line 4a iii).", 1)
    sub(d, "Ask: 'What builds up in the muscle, and what does the extra breathing do about it?'",
        "Ask: 'What builds up in the muscle, and what does the extra breathing do about it?' For line 4a iii go back to Lesson 1 and Lesson 12 (the step-up data) and ask: 'Why do breathing and pulse rise when the muscles work harder?'", 1)
    sub(d, "or think RQ measures how much energy is used (M10).", "or think RQ measures how much energy is used (M6).", 1)
    sub(d, "and that more energy means more oxygen used and more carbon dioxide made (Lessons 8 and 10).",
        "and that more energy means more oxygen used and more carbon dioxide made; learners also need to see that he breathes faster to bring that oxygen, not to cool his body (line 6b C) (Lessons 1, 8 and 10).", 1)
    sub(d, "(M12), that oxygen is the energy (M6), or that RQ shows how much energy is used (M10).",
        "(M8), that oxygen is the energy (M4), that RQ shows how much energy is used (M6), or that he breathes faster only to cool his body (M9).", 1)
    sub(d, "to stay the same (M11).", "to stay the same (M7).", 1)
    sub(d, "so they are not tested either.",
        "so they are not tested either. Taught in the unit but not tested here (the 28 to 32 line limit leaves no room): substrate concentration, oxygen availability and surface area as factors on the rate of respiration (Lesson 10; only temperature is tested), the yeast ethanol route as a line of its own (Lesson 7; the muscle route is tested) and the model-building project (Lesson 11). The exercise response, why breathing and pulse rise (Lessons 1 and 12), is tested by lines 4a iii and 6b C.", 1)
def extra_log(d):
    sub(d, "It does not give the RQ values of the fuels (1.0, 0.9, 0.7); Q5b asks learners to recall which fuel gives 0.7.",
        "v2 (14 December 2026, BIO-N-24, teachers and Mark): the stem prints the RQ values of the fuels (carbohydrate 1.0, protein about 0.9, fat 0.7), so Q5b asks learners to use them; an RQ of 0.7 is read as fat.", 1)
    sub(d, "Q5 gives the formula but not the fuel RQ values. Is it fair to expect learners to recall that about 0.7 means fat? If not, the values could be printed in the stem, which would make 5b easier.",
        "Answered 14 December 2026 (BIO-N-24): the fuel RQ values are printed in the Q5 stem, and an RQ of 0.7 is taken as fat.", 1)
    sub(d, "Build Log: Animal Gaseous Exchange and Respiration Pre/Post Assessment (v1)", "Build Log: Animal Gaseous Exchange and Respiration Pre/Post Assessment (v2)", 1)
    sub(d, "Built by Claude (P1), 5 December 2026", "Built by Claude (P1), 5 December 2026; v2 edit 6 December 2026", 1)
    sub(d, "Not scored (an attitude). The ideas appear in Q4 and Q6.", "Not scored (an attitude). The ideas appear in Q4 and Q6; v2 adds why breathing and pulse rise in exercise (lines 4a iii and 6b C).", 1)
    sub(d, "Twelve misconception codes (M1 to M12), SF and calc.",
        "Nine misconception codes (M1 to M9), SF and calc. v2: the 12 codes of v1 were merged down to the guide's cap of 9 and one new code was added (see 'Code changes' below).", 1)
    sub(d, "The codes M1, M2, M5, M9, M11 and M12 are built from", "In v2 the codes M1, M3, M7 and M8, the oxygen-debt part of M5, and the new M9 are built from", 1)
    sub(d, "RQ appears only as a distractor (M10).", "RQ appears only as a distractor (M6).", 1)
    sub(d, "Q4a statement iii (yeast respires without oxygen and makes ethanol and carbon dioxide) is correct either way.",
        "The v1 statement Q4a iii (yeast respires without oxygen and makes ethanol and carbon dioxide) was correct either way; v2 replaced it (see 'v2 changes').", 1)
    sub(d, "4a (L6, L7)", "4a (L1, L6, L7, L12)", 1)
    add_para_after(d, "Seven questions:",
        "v2 changes (two lines swapped; the count stays 31 lines and 34 points): 4a iii (was: yeast in dough makes ethanol and carbon dioxide without oxygen, True, code M7) is now 'breathing and pulse rise in exercise to cool the body, not to bring oxygen to the muscles' (False; a wrong answer is M9; Lessons 1 and 12). The yeast line repeated the ethanol route that 4a ii and 4b C already test. 6b C (was: the air at Nyando is hotter, so he breathes faster, coded SF) now ends 'to cool his body' and is coded M9. Key for 4a is now i T, ii F, iii F. M5 (anaerobic respiration and oxygen debt) is held by 4a ii, 4b B, 4b C, 4c A and 4c C, so no code now rests on a single option.")
    add_para_after(d, "v2 changes",
        "Code changes (v1 to v2): v1 had 12 codes, over the cap of 9, so they were merged. New M1 = v1 M1 + M2 (respiratory surface and organ); new M2 = v1 M3 + M4 (breathing movements, pressure and volume); new M3 = v1 M5; new M4 = v1 M6; new M5 = v1 M7 + M8 + M9 (anaerobic respiration and oxygen debt; v1 M8 and M9 each rested on one option); new M6 = v1 M10; new M7 = v1 M11; new M8 = v1 M12; new M9 = exercise response (breathing and pulse rise for the wrong reason). The numbers are renumbered, so v1 and v2 tallies are not comparable for renumbered codes: a v1 M7 is not a v2 M7. Compare v1 and v2 by the tally of the merged group, not by number. Every wrong option still carries exactly one code.")
    add_para_after(d, "Code changes",
        "Lesson coverage in v2, by lessonId: ARES-L-TCTDVJQX (L1, step-up anchor): lines 4a iii and 6b C (M9). ARES-L-KJFAS3C9 (L2) and ARES-L-457P6AEM (L3): Q1. ARES-L-2X59GK3Z (L4): Q2. ARES-L-GH6RN3GT (L5): Q3. ARES-L-K3ZPCP3Y (L6): Q3 b and c, 4a i, 4b D. ARES-L-KB48PGDG (L7): 4a ii, 4b, 4c. ARES-L-3V9TSRF3 (L8): Q5 and Q6. ARES-L-12D6H3YH (L9): Q7. ARES-L-P0QP49ZW (L10): no line (energy requirement is taught in Lesson 8, not Lesson 10); substrate concentration, oxygen availability and surface area are not tested. ARES-L-T3ATJ62Z (L11, project): not on paper. ARES-L-90YJ63PX (L12, summative): its core idea, why breathing and pulse rise in exercise, by lines 4a iii and 6b C; the end-to-end written explanation is the Final Explanation, not this test.")
    add_para_after(d, "• Q6 tests energy requirement",
        "• v2: lines 4a iii and 6b C test 'breathing and pulse rise to cool the body' as the wrong idea. Does the unit's wording (Lessons 1 and 12: oxygen for energy release) make 'to cool the body' a fair wrong answer, or would the teacher prefer another common idea (for example 'the lungs are short of air')?")
    add_para_after(d, "• v2: lines 4a iii",
        "• v2: merging 12 codes into 9 loses some detail: M1 now joins the surface idea and the organ-job idea, and M2 joins breathing movements with pressure and volume. The class tally cannot tell them apart. If the teacher wants the split back, one code would have to be dropped or an item removed.")
    add_para_after(d, "• v2: merging 12",
        "• v2: Lesson 10's other factors (substrate concentration, oxygen availability, surface area) still have no line. Is temperature alone enough for the rate of respiration, or should a line swap be made for them?")
build("Biology_Animal_Gaseous_Exchange_and_Respiration_v1", "Biology_Animal_Gaseous_Exchange_and_Respiration_v2", EDITS, {"TeacherGuide": extra_guide, "BuildLog": extra_log})
