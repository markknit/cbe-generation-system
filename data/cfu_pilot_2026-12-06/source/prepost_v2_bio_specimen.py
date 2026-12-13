#!/usr/bin/env python3
"""Build Biology_Specimen_Collection_and_Preservation_v2 (bio_specimen) from the finished Biology_Animal_Gaseous_Exchange_and_Respiration_v2 set by in-place text swaps.
Run: venv/bin/python data/cfu_pilot_2026-12-06/source/prepost_v2_bio_specimen.py   (needs python-docx from the venv; node for the lesson list)
Template: Animal Gaseous Exchange v2 (7 questions, 31 circled lines, 34 points, one calculation Q5, one argument Q7). ALL question, key, code and log text is new.
Method copied from prepost_v2_chem_1_1.py / prepost_v2_bio_1_3.py (same template as bio_1_3, so the element indices are the same).
No earlier set exists for this unit (new unit, 2026-12-13 brief). The template set is never touched. Also writes prepost_v2_bio_specimen_codes.json next to this script."""
import sys as _s, os as _o; _s.path.insert(0, _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), "..", "..", "..", "scripts")); import normalise_office; normalise_office.install()  # fixed build date, issue #30
import copy, glob, json, os, re, subprocess, sys
import docx
from docx.table import Table
from docx.text.paragraph import Paragraph

ROOT = "/home/markk/ares/cbe-generation-system/"
R = ROOT + "data/pre_post_assessments/"
SRC = R + "Biology_Animal_Gaseous_Exchange_and_Respiration_v2/"
OUTNAME = "Biology_Specimen_Collection_and_Preservation_v2"
DST = R + OUTNAME + "/"
HERE = os.path.dirname(os.path.abspath(__file__)) + "/"
MOD = "bio_specimen"
UNIT_ID = "ARES-U-YCRXKRAJ"
OLD_UNIT_ID = "ARES-U-D184MV8J"
UNIT = "Specimen Collection and Preservation"
PFX = "Biology_Specimen_Collection_and_Preservation_PrePost_"

# ---------------------------------------------------------------- helpers (as prepost_v2_bio_1_3.py)
def set_text(p, new):
    rs = p.runs
    if not rs: p.add_run(new); return
    if len(rs) >= 2 and rs[0].bold and rs[0].text.strip() and not rs[1].bold:   # bold label + normal text
        if not new.startswith(rs[0].text): sys.exit(f"bold prefix {rs[0].text!r} missing in {new[:50]!r}")
        rs[1].text = new[len(rs[0].text):]
        for r in rs[2:]: r.text = ""
        return
    rs[0].text = new
    for r in rs[1:]: r.text = ""
def elems(d):
    out = []
    for el in d.element.body:
        if el.tag.endswith("}p"): out.append(Paragraph(el, d))
        elif el.tag.endswith("}tbl"): out.append(Table(el, d))
    return out
def setp(E, i, new, old_prefix=None):
    p = E[i]
    if not isinstance(p, Paragraph): sys.exit(f"element {i} is not a paragraph")
    if old_prefix is not None and not p.text.startswith(old_prefix): sys.exit(f"element {i}: expected {old_prefix!r}, found {p.text[:60]!r}")
    set_text(p, new)
def cell_set(c, text):
    set_text(c.paragraphs[0], text)
    for p in c.paragraphs[1:]: set_text(p, "")
def row_cells(r):
    seen, out = set(), []
    for c in r.cells:
        if id(c._tc) not in seen: seen.add(id(c._tc)); out.append(c)
    return out
def resize(t, n):
    while len(t.rows) < n: t.rows[-1]._tr.addnext(copy.deepcopy(t.rows[-1]._tr))
    while len(t.rows) > n: t._tbl.remove(t.rows[-1]._tr)
def fill(t, data, first=1):
    resize(t, first + len(data))
    for k, row in enumerate(data):
        cs = row_cells(t.rows[first + k])
        if len(cs) != len(row): sys.exit(f"row width {len(cs)} != {len(row)}: {row[:1]}")
        for c, txt in zip(cs, row): cell_set(c, txt)
def block(E, i0, i1, texts):
    ps = E[i0:i1 + 1]
    assert all(isinstance(p, Paragraph) for p in ps)
    last = ps[-1]
    for k, t in enumerate(texts):
        if k < len(ps): set_text(ps[k], t); tail = ps[k]
        else:
            new = copy.deepcopy(last._p); tail._p.addnext(new)
            tail = Paragraph(new, last._parent); set_text(tail, t)
    for p in ps[len(texts):]: p._p.getparent().remove(p._p)
def lessons():
    js = f"const m=require('{ROOT}generators/data/{MOD}_data.js');console.log(JSON.stringify(m.LESSONS.map(l=>[l.lessonId,l.title])))"
    return json.loads(subprocess.check_output(["node", "-e", js]))
LES = lessons()
assert len(LES) == 14
LID = {k + 1: v[0] for k, v in enumerate(LES)}

# ---------------------------------------------------------------- the item bank (single source for booklet, key, codes json)
KEY = {
 "1a": ("i F   ii T   iii F", "i: M1   ii: M1   iii: M2"),
 "1b": ("B", "A: M1   C: M2   D: SF"),
 "1c": ("D", "A: M1   B: M2   C: SF"),
 "2a": ("i T   ii T   iii F", "i: M4   ii: M3   iii: M3"),
 "2b": ("A", "B: M3   C: M3   D: M4"),
 "2c": ("C", "A: M4   B: M3   D: SF"),
 "3a": ("i T   ii F   iii T", "i: M2   ii: M6   iii: M6"),
 "3b": ("C", "A: M2   B: M6   D: M2"),
 "3c": ("A", "B: M2   C: M6   D: SF"),
 "4a": ("i F   ii T   iii F", "i: M5   ii: M9   iii: M8"),
 "4b": ("D", "A: M5   B: M5   C: M9"),
 "4c": ("B", "A: M9   C: M5   D: SF"),
 "5a": ("C  (KES 60)", "A: calc: did not multiply the net price by 2   B: calc: gave the total cost, not the money left   D: calc: added the cost to KES 500"),
 "5b": ("A", "B: calc: did not multiply the net price by 2   C: calc: stopped at the total cost   D: calc: added instead of subtracting"),
 "6a": ("i T   ii F   iii F", "i: M7   ii: M8   iii: M7"),
 "6b": ("B", "A: M7   C: M7   D: M8"),
 "6c": ("D", "A: M7   B: M8   C: SF"),
 "7a": ("i Agree   ii Disagree   iii Disagree", "i: M1   ii: M2   iii: M2"),
 "7b": ("A", "B: M2   C: M2"),
 "7c": ("Written: see Section 7", "—"),
}

# ---------------------------------------------------------------- QUESTION BOOKLET (indices are body elements of the template booklet)
BOOK = {
 0: (f"{UNIT}: Unit Test", "Animal Gaseous"),
 # Q1
 3: ("Question 1.  The Two Beetle Boxes", "Question 1."),
 4: ("In the biology store of a school in Embu, learners find two boxes of beetles. Box P is 8 years old: its beetles were dried for two weeks, then kept in an airtight box with a silica gel sachet. All 10 are whole. Box Q is only 2 months old: its beetles were put in a plastic tub while still moist, and the lid was closed. 7 of its 10 beetles are covered in grey mould.", "At Kisumu"),
 5: ("1a  Decide whether each statement is True or False. About why specimens decay…", "1a"),
 6: ("i.  Box P is older, so its beetles should be in worse condition than the beetles in Box Q.", "i."),
 7: ("ii.  Moulds are microbes, and they grow well on a specimen that is still moist.", "ii."),
 8: ("iii.  Closing the lid of the tub was enough to stop the beetles in Box Q from decaying.", "iii."),
 9: ("1b  Which ONE explains BEST why the beetles in Box P lasted but the beetles in Box Q decayed?", "1b"),
 10: ("A.  Box Q is newer, and new specimens always decay first, before they settle down.", "A."),
 11: ("B.  The beetles in Box P were dried and kept dry, so moulds could not grow on them.", "B."),
 12: ("C.  The lid of Box Q was not tight enough; a tighter lid would have kept the beetles whole.", "C."),
 13: ("D.  The beetles in Box Q were caught with the wrong kind of net, and that made them rot.", "D."),
 14: ("1c  Which reason BEST supports your answer to 1b?", "1c"),
 15: ("A.  Every specimen decays as time passes, whatever is done to it after collecting.", "A."),
 16: ("B.  A sealed box keeps out the air, and with no air nothing at all can decay.", "B."),
 17: ("C.  Silica gel sachets are packed in many new shoe boxes sold in Kenyan shops.", "C."),
 18: ("D.  Moulds and bacteria need water to grow, and drying takes the water away.", "D."),
 # Q2
 19: ("Question 2.  Catching Small Animals in Kakamega", "Question 2."),
 20: ("Learners at a school in Kakamega must collect ground beetles that walk on the soil, grasshoppers on tall Kikuyu grass, and tiny mites that live in leaf litter. The school has no conventional pitfall trap, so the learners have cut a plastic bottle in half to make one.", "Before a race"),
 21: ("2a  Decide whether each statement is True or False. About apparatus for collecting small animals…", "2a"),
 22: ("i.  A sweep net made from a mosquito net, a wire hoop and a stick can do the job of a bought sweep net.", "i."),
 23: ("ii.  A Tullgren funnel has a lamp above the leaf litter, so the small animals move down, away from the heat and drying.", "ii."),
 24: ("iii.  A pitfall trap is a good choice for collecting butterflies that are flying over flowers.", "iii."),
 25: ("2b  Which ONE is the BEST way for the learners to collect the ground beetles?", "2b"),
 26: ("A.  Bury the cut plastic bottle so that its rim is level with the soil.", "A."),
 27: ("B.  Swing the sweep net slowly over the bare soil where the beetles are walking.", "B."),
 28: ("C.  Look closely at the soil with a hand lens until a beetle comes into view.", "C."),
 29: ("D.  Wait until the school can buy a conventional pitfall trap from a supplier.", "D."),
 30: ("2c  Which reason BEST supports your answer to 2b?", "2c"),
 31: ("A.  Only bought apparatus collects specimens that are good enough to keep for study.", "A."),
 32: ("B.  Ground beetles fly well, so a net swung through the air is the best way to catch them.", "B."),
 33: ("C.  Beetles walking on the soil fall into an opening that is level with it.", "C."),
 34: ("D.  Empty plastic bottles are thrown away at many markets in western Kenya.", "D."),
 # Q3
 35: ("Question 3.  Wanjiku’s Herbarium Sheet", "Question 3."),
 36: ("Wanjiku, a learner in Murang’a, cuts a healthy shoot of Lantana camara (mukenia) with secateurs. She wants to make a herbarium sheet that will still show the leaves and flowers clearly in 40 years, like an old sheet in her school store.", "During a race"),
 37: ("3a  Decide whether each statement is True or False. About making a herbarium sheet…", "3a"),
 38: ("i.  The newspaper around the shoot is changed often at first, because it takes up water from the leaves.", "i."),
 39: ("ii.  The label can be written a few months later, because the name of the plant is easy to remember.", "ii."),
 40: ("iii.  The label should give the locality, the date and the collector, as well as the plant’s names.", "iii."),
 41: ("3b  Which ONE shows BEST the order of Wanjiku’s steps after she cuts the shoot?", "3b"),
 42: ("A.  Mount on stiff card, write the label, press and dry, store in a dry cabinet", "A."),
 43: ("B.  Press and dry, mount on stiff card, store in a dry cabinet, write the label later", "B."),
 44: ("C.  Record field notes, press and dry, mount on card, label, store dry", "C."),
 45: ("D.  Seal in a plastic bag, store in a dry cabinet, then press and dry it", "D."),
 46: ("3c  Which reason BEST supports your answer to 3b?", "3c"),
 47: ("A.  Water must leave the shoot before it is mounted and stored; the label uses the field notes.", "A."),
 48: ("B.  A dry cabinet dries a fresh shoot just as well as pressing it between sheets of newspaper does.", "B."),
 49: ("C.  A label is needed only when the herbarium sheet is shown to visitors on a school open day.", "C."),
 50: ("D.  Lantana camara grows along many roadsides and fences in central Kenya.", "D."),
 # Q4
 51: ("Question 4.  Soft and Hard Animals in Kisumu", "Question 4."),
 52: ("In the biology room of a school in Kisumu, a group sorts the small animals it collected: two beetles, a grasshopper, three caterpillars and a spider. The cupboard holds 70% ethanol, methylated spirit and salt. The learners wear gloves.", "At the end"),
 53: ("4a  Decide whether each statement is True or False. About preserving animal specimens…", "4a"),
 54: ("i.  Formalin is the best preservative for learners to use in school, because it works so well.", "i."),
 55: ("ii.  The caterpillars and the spider are kept fully covered in 70% ethanol, in a labelled jar.", "ii."),
 56: ("iii.  A learner may sniff the methylated spirit to check what is in the jar.", "iii."),
 57: ("4b  Which ONE explains BEST how 70% ethanol keeps a caterpillar from decaying?", "4b"),
 58: ("A.  It adds water to the caterpillar, which keeps the body soft and fresh for longer.", "A."),
 59: ("B.  It only covers up the bad smell, while the caterpillar goes on decaying inside.", "B."),
 60: ("C.  It makes the caterpillar hard enough to be pinned on a soft board to dry.", "C."),
 61: ("D.  It kills moulds and bacteria, so they cannot break down the body.", "D."),
 62: ("4c  Which reason BEST supports your answer to 4b?", "4c"),
 63: ("A.  Soft-bodied animals should be pinned and dried in the same way as butterflies are.", "A."),
 64: ("B.  Decay is caused by microbes, and microbes cannot grow in 70% ethanol.", "B."),
 65: ("C.  Water is the best preservative, so the more water there is in the jar, the better.", "C."),
 66: ("D.  Ethanol and methylated spirit are sold in many pharmacies and shops in Kenya.", "D."),
 # Q5
 67: ("Question 5.  The Group Budget", "Question 5."),
 68: ("A group of five learners in Machakos has KES 500 for its specimen project. It plans to buy 2 metres of mosquito net at KES 45 per metre, 100 ml of methylated spirit for KES 150, newspapers for KES 40, stiff card for KES 90, and labels and tape for KES 70. Plastic bottles are recycled, so they cost nothing (sample prices). Money left = KES 500 − total cost.", "A clinical"),
 69: ("5a  How much money will the group have left?", "5a"),
 70: ("A.  KES 105", "A."),
 71: ("B.  KES 440", "B."),
 72: ("C.  KES 60", "C."),
 73: ("D.  KES 940", "D."),
 74: ("5b  Which working gives the correct answer?", "5b"),
 75: ("A.  45 × 2 = 90;  90 + 150 + 40 + 90 + 70 = 440;  500 − 440 = 60", "A."),
 76: ("B.  45 + 150 + 40 + 90 + 70 = 395;  500 − 395 = 105, so KES 105 is left", "B."),
 77: ("C.  45 × 2 = 90;  90 + 150 + 40 + 90 + 70 = 440, so KES 440 is left", "C."),
 78: ("D.  45 × 2 = 90;  90 + 150 + 40 + 90 + 70 = 440;  500 + 440 = 940", "D."),
 # Q6
 79: ("Question 6.  The Field Trip to the Tea Estate", "Question 6."),
 80: ("A Grade 10 class in Nandi Hills plans a field trip to collect grasshoppers and plants at the edge of a tea estate. On the way, the class must cross a busy road. There is a zebra crossing at the school gate.", "Odhiambo"),
 81: ("6a  Decide whether each statement is True or False. About collecting responsibly and safely…", "6a"),
 82: ("i.  The class should collect only as many specimens as it can dry, mount and label.", "i."),
 83: ("ii.  If the road looks empty, learners may cross it at any point, not only at the zebra crossing.", "ii."),
 84: ("iii.  A plant that the class finds only once in the whole area is a good one to collect, because it is special.", "iii."),
 85: ("6b  Which ONE is the BEST plan for collecting grasshoppers for the class display?", "6b"),
 86: ("A.  Catch as many grasshoppers as possible, in case some of them rot later.", "A."),
 87: ("B.  Catch three whole grasshoppers with a sweep net and release the others.", "B."),
 88: ("C.  Collect on the tea estate without asking, because grasshoppers are pests.", "C."),
 89: ("D.  Go alone at dusk, when the grasshoppers move slowly and are easy to catch.", "D."),
 90: ("6c  Which reason BEST supports your answer to 6b?", "6c"),
 91: ("A.  Grasshoppers are common, so it does not matter how many of them are taken.", "A."),
 92: ("B.  Safety rules matter only when a teacher is close enough to watch the class.", "B."),
 93: ("C.  Grasshoppers feed on the leaves of maize on many farms in Kenya.", "C."),
 94: ("D.  Taking only what can be processed avoids waste and protects the animals.", "D."),
 # Q7
 95: ("Question 7.  Four Ways to Keep Sukuma Wiki Leaves", "Question 7."),
 96: ("Learners at a school in Meru kept 10 fresh sukuma wiki (kale) leaves in each of four ways for 3 weeks, then counted the leaves with mould. Three learners make claims.", "A class"),
 97: ("Barasa: “Leaves last when their water is removed quickly, whether they are pressed or not.”", "Akinyi:"),
 98: ("Achieng: “Pressing is what keeps a leaf. Any leaf that is pressed will last.”", "Kiprop:"),
 99: ("Chebet: “Sealing a leaf away from the air is the best way to keep it.”", "Zawadi:"),
 101: ("i.  Barasa", "i."),
 102: ("ii.  Achieng", "ii."),
 103: ("iii.  Chebet", "iii."),
 104: ("7b  The learners counted the mouldy leaves (sample data in the table). Which claim do the data support BEST?", "7b"),
 107: ("A.  Barasa’s claim", "A."),
 108: ("B.  Achieng’s claim", "B."),
 109: ("C.  Chebet’s claim", "C."),
 110: ("7c  On your answer sheet: (i) Explain how the data support the claim you chose. (ii) Name ONE more piece of evidence you would collect to test that claim.", "7c"),
}
Q7TABLE = [["How the 10 leaves were kept for 3 weeks", "Leaves with mould (out of 10)"],
           ["Pressed; newspaper changed every day for 3 days, then every 2 days; dry cupboard", "0"],
           ["Pressed; newspaper never changed; dry cupboard", "7"],
           ["Not pressed; sealed in a plastic bag", "10"],
           ["Not pressed; spread out on a wire rack in a dry, airy room", "1"]]

def build_booklet():
    d = docx.Document(glob.glob(SRC + "*QuestionBooklet_v2.docx")[0]); E = elems(d)
    for i, (t, pre) in BOOK.items():
        if i in (97, 98, 99):   # claim lines: bold name run + normal text; the template names are replaced, so swap the bold run too
            p = E[i]; assert p.text.startswith(pre) and p.runs[0].bold
            name, rest = t.split(": ", 1)
            p.runs[0].text = name + ": "
            p.runs[1].text = rest
            for r in p.runs[2:]: r.text = ""
            continue
        setp(E, i, t, pre)
    fill(E[105], Q7TABLE, first=0)
    d.save(DST + PFX + "QuestionBooklet_v2.docx")

def build_sheet():
    d = docx.Document(glob.glob(SRC + "*AnswerSheet_v2.docx")[0]); E = elems(d)
    setp(E, 0, f"ANSWER SHEET · {UNIT} (Biology Grade 10)", "ANSWER SHEET")
    setp(E, 4, "7c (i) How do the data support the claim you chose?  (ii) What ONE more piece of evidence would you collect?", "7c")
    d.save(DST + PFX + "AnswerSheet_v2.docx")

# ---------------------------------------------------------------- codes
# (id, wording, where the unit addresses it, short line for the json, tally text, lessons)
CODES = [
 ("M1", "Decay just comes with time or age: an old specimen must look worse than a new one, and moisture, microbes (moulds and bacteria) and pests do not decide how long a specimen lasts.",
  "The store shelf: sheet D (40 years) and box A (10 years) are excellent, while box B (12 weeks) and pile C (3 weeks) decayed; the class model 'decay = moisture + microbes + pests' (L1). The unit names 'old things rot' as an idea to revisit (L1). Revisited in the herbarium lesson (L8) and the Final Explanation (L14).",
  "Decay depends on age or time alone", "Decay comes with time alone", [1, 8, 14]),
 ("M2", "A specimen is kept safe by closing it in or pressing it, without first removing its water: a closed tub, a sealed bag, a press whose newspaper is never changed, or a dry cabinet will stop decay on its own.",
  "Box B (moist grasshoppers in a closed plastic container, 15 of 15 unusable) and pile C (newspaper never changed, damp corner, 8 of 8 rotten) (L1, L3); pressing with newspaper changed daily for 3 days, then every 2 days, and testing dryness (L8); drying on a soft board before storage (L11). L8 asks 'If a specimen like C is placed in a dry cabinet but never dried first, what will happen?'.",
  "Closing in, sealing or pressing is enough; water need not be removed", "Closing in or pressing is enough without drying", [1, 3, 8, 11]),
 ("M3", "Apparatus is matched to an animal by a surface feature, not by where the animal lives and how it moves: a pitfall trap for flying butterflies, a sweep net over bare soil, a hand lens to collect, or the Tullgren funnel's lamp only lights the animals up.",
  "Conventional apparatus cards and the three-column sorting table (L2); the Right Apparatus Chart and the four stations: pitfall trap, sweep net, pooter, Tullgren funnel, with the bait trap and light trap demonstrated (L9).",
  "Apparatus chosen by a surface feature, not by habitat and movement", "Wrong apparatus for the animal", [2, 9]),
 ("M4", "Only bought (conventional) apparatus can collect good specimens; improvised apparatus cannot do the same job, so a school without the conventional apparatus cannot collect.",
  "Improvised pitfall trap, sweep net, Tullgren funnel and pooter built from bottles, mosquito net, wire and soapy water to solve the shortage in the Kericho school store (L4); fair test and improvement of the improvised apparatus (L5).",
  "Only bought apparatus works", "Improvised apparatus cannot do the job", [4, 5]),
 ("M5", "Has a wrong idea of what a preservative does or which is safe: formalin is the best choice for learners, water keeps a specimen fresh, or a preservative only hides the smell.",
  "Preservative cards: drying with silica gel and neem, salt (draws water out), 70% ethanol or methylated spirit (kills and blocks microbes), formalin (toxic: avoid; use ethanol, salt or drying) (L10); wet preservation of soft-bodied animals in 70% ethanol, fully covered (L11).",
  "Formalin is best; water preserves; preservatives only hide smell", "Wrong idea of what a preservative does or which is safe", [10, 11]),
 ("M6", "Treats the label as optional, or as something to add later from memory; leaves out the locality, date or collector; or uses writing that runs when wet.",
  "Pencil and pen tested on wetted labels (L3); sheet D's label (local name, scientific name, locality, date, collector) against pile C with no label, and field notes written at once (L7); draft label in pencil (L8); labelling every animal specimen (L11).",
  "Label optional, added later, or missing locality/date/collector", "Label optional or incomplete", [3, 7, 8, 11]),
 ("M7", "Collecting more is better, and any species may be taken: collects as many as possible in case some rot, takes a plant because it is rare or special, or collects without permission.",
  "Ethics Rules Sheet: take only what is needed, protect habitats, leave rare species, get permission, record honestly; the store losses (B and C: 23 items wasted) (L6); keep at most 3 specimens per type and release the rest unharmed (L9); the collection plan in the project (L12).",
  "Collect as many as possible; rare is special; no permission needed", "Over-collecting or taking rare species", [6, 9, 12]),
 ("M8", "Treats field and laboratory safety rules as optional: crosses the road away from the zebra crossing when it looks empty, goes collecting alone, sniffs or tastes spirit, or keeps it near a flame.",
  "Class safety rules: gloves, spirit capped and away from flames and the Tullgren funnel lamp, never taste or sniff spirit, wash hands, avoid formalin, take an adult (L3); field-trip rules and the zebra crossing at the school gate on the Kericho-Nakuru road (L5); formalin hazards (L10).",
  "Safety rules optional (road, alone, sniffing spirit)", "Safety rules treated as optional", [3, 5, 10]),
 ("M9", "Mixes up how animal specimens are processed: soft-bodied animals (caterpillars, spiders) are pinned and dried like butterflies, or a preservative is used to harden them for pinning.",
  "Sorting into hard-bodied insects for dry mounting and soft-bodied animals for wet preservation; pinning on a soft board; 70% ethanol (methylated spirit as the local substitute) (L11).",
  "Soft-bodied animals pinned and dried like butterflies", "Hard- and soft-bodied processing mixed up", [11]),
 ("SF", "Does not link the idea to the situation (a true or everyday idea that does not answer the question).",
  "The driving question and the Final Explanation (L1, L14).", "An idea unrelated to the situation", "Does not link the idea to the situation", [1, 14]),
 ("calc", "Calculation error in a project budget: does not multiply a price per metre by the number of metres, stops at the total cost, or adds the cost to the money available.",
  "The Example Project Budget card: items add to KES 450, balance KES 500 − 450 = KES 50 (L12); costs against the KES 500 limit (L4, L10, L13).",
  "Calculation error", "Calculation error", [12]),
]
def lines_for(code):
    out = []
    for part, (cor, why) in KEY.items():
        if part == "7c": continue
        if re.match(r"^[A-D]\b", cor):
            for m in re.finditer(r"\b([A-D])\s*:\s*(.*?)(?=\s{3,}[A-D]\s*:|$)", why):
                if re.search(r"\b" + code + r"\b", m.group(2)): out.append(part + " " + m.group(1))
        else:
            for m in re.finditer(r"\b(i{1,3}|iv):\s*(\S+)", why):
                if m.group(2) == code: out.append(part + " " + m.group(1))
    return out
def items():
    """booklet text per question part, so the CFU rule-7 check can compare against it"""
    def txt(i): return re.sub(r"^(?:[A-D]|i{1,3})\.\s+", "", BOOK[i][0])
    out = {}
    for q, (stem_i, parts) in {1: (4, [(5, [6, 7, 8]), (9, [10, 11, 12, 13]), (14, [15, 16, 17, 18])]),
                               2: (20, [(21, [22, 23, 24]), (25, [26, 27, 28, 29]), (30, [31, 32, 33, 34])]),
                               3: (36, [(37, [38, 39, 40]), (41, [42, 43, 44, 45]), (46, [47, 48, 49, 50])]),
                               4: (52, [(53, [54, 55, 56]), (57, [58, 59, 60, 61]), (62, [63, 64, 65, 66])]),
                               5: (68, [(69, [70, 71, 72, 73]), (74, [75, 76, 77, 78])]),
                               6: (80, [(81, [82, 83, 84]), (85, [86, 87, 88, 89]), (90, [91, 92, 93, 94])]),
                               7: (96, [(104, [97, 98, 99, 107, 108, 109]), (110, [])])}.items():
        for k, (si, ls) in enumerate(parts):
            part = f"{q}{'abc'[k]}"
            it = {"stem": BOOK[stem_i][0] + " " + BOOK[si][0][4:]}
            if part.endswith("a") and q != 5: it["lines"] = [txt(i) for i in ls]
            else: it["options"] = [txt(i) for i in ls]
            out[part] = it
    return out
def write_codes_json():
    out = []
    for cid, wording, where, short, tally, les in CODES:
        out.append({"id": cid, "wording": wording, "short": short, "lessons": [f"L{n}" for n in les], "lesson_ids": [LID[n] for n in les],
                    "addressed_in_unit": where, "question_lines": lines_for(cid)})
    with open(HERE + "prepost_v2_bio_specimen_codes.json", "w", encoding="utf-8") as f:
        json.dump({"unit": UNIT, "module": MOD, "unitId": UNIT_ID, "template": "Biology_Animal_Gaseous_Exchange_and_Respiration_v2",
                   "lessons": {f"L{k}": v for k, v in LID.items()}, "codes": out, "items": items()}, f, indent=1, ensure_ascii=False)

# ---------------------------------------------------------------- TEACHER GUIDE
NOTES = [  # (checks, watch, ifmiss) per question
 ("Whether learners can explain why one set of specimens lasts and another decays using the class idea 'decay = moisture + microbes + pests' rather than age: the older, dried box lasted and the newer, moist, closed tub went mouldy (Lesson 1, the store shelf; Lesson 8 and the Final Explanation, Lesson 14). The two beetle boxes are a new pair; the reasoning is the unit's.",
  "Learners may think the older box must be worse, or that new specimens decay first (M1; the unit names 'old things rot'), or that a closed lid alone keeps a specimen (M2). Option D in 1b blames the net (SF): collecting alone cannot explain decay, as Lesson 2 shows. Option C in 1c is a true but unrelated fact (SF).",
  "Lesson 1 (the summary table of A to D and the Same / Different chart). Ask: 'Which is older, D or C? Which looks better? So does age decide?' Then Lesson 8: 'What did the newspaper changes do that C never had?'"),
 ("Whether learners can choose apparatus by where an animal lives and how it moves (ground beetles: a pitfall trap level with the soil; the Tullgren funnel's lamp drives soil animals down; butterflies are not caught in a pitfall trap) and know that an improvised version can do the job of a conventional one (Lessons 2, 4, 5 and 9).",
  "Learners may pick a tool from a surface feature, for example a net for any insect or a hand lens to 'collect' (M3), or think that nothing can be done until conventional apparatus is bought (M4). Option D in 2c is a true but unrelated fact (SF).",
  "Lesson 9 (the four stations and the Right Apparatus Chart) and Lesson 4 (design cards for the bottle pitfall trap and the mosquito-net sweep net). Ask: 'Where does this animal live? Does it walk, fly or hide? So which apparatus meets it there?'"),
 ("Whether learners know the steps of making a herbarium sheet in order (field notes, press and dry with the newspaper changed, mount on stiff card, label, store dry) and why each matters: water must leave the plant before it is mounted and stored, and the label (local name, scientific name, locality, date, collector) keeps the sheet useful (Lessons 7 and 8).",
  "Learners may think pressing or a dry cabinet alone removes the water, or seal the shoot in a bag first (M2), or treat the label as something to write later from memory or only for visitors (M6).",
  "Lesson 8 (the D and C comparison table, the press and the dryness test: soft, leathery, crisp) and Lesson 7 (the label card of sheet D and the field notebook). Ask: 'What did the person who made D do that C never had? When was D's label information written down?'"),
 ("Whether learners can explain how 70% ethanol preserves a soft-bodied animal (it kills and blocks moulds and bacteria), know that soft-bodied animals go in ethanol while hard-bodied insects are pinned and dried, and know the safety rules (formalin is toxic and not used; spirit is never sniffed or tasted) (Lessons 3, 10 and 11).",
  "Learners may think formalin is the best choice for school, that water preserves, or that a preservative only hides the smell (M5); may pin soft-bodied animals like butterflies (M9); or may sniff spirit to check it (M8). Option D in 4c is a true but unrelated fact (SF).",
  "Lesson 10 (the four preservative cards and the jigsaw table) and Lesson 11 (the sort into hard-bodied and soft-bodied animals). Ask: 'What does a mould need to grow? Which preservative takes it away or kills it? Why do we not use formalin?'"),
 ("Whether learners can work out the money left in a project budget: price per metre × number of metres, add all the costs, subtract from KES 500 (Lesson 12, project budgeting). The rule 'money left = KES 500 − total cost' is given and the numbers work by hand.",
  "Learners may forget to multiply the net price by 2 (KES 105), give the total cost instead of the money left (KES 440), or add the cost to KES 500 (KES 940); all calc.",
  "Lesson 12 (the Example Project Budget card: 50 + 40 + 120 + 30 + 60 + 80 + 70 = KES 450; 500 − 450 = KES 50). Ask: 'How many metres? What is the total? Is the money left more or less than KES 500?'"),
 ("Whether learners can plan a collecting trip that is responsible (take only what can be processed, leave rare species, ask permission) and safe (cross only at the zebra crossing, never alone) (Lessons 5 and 6; the project plan, Lesson 12).",
  "Learners may think collecting more is safer in case some rot, that a rare plant is a good one to take, or that pests may be collected anywhere without asking (M7), or treat safety rules as optional when the road looks empty or no teacher is near (M8). Option C in 6c is a true but unrelated fact (SF).",
  "Lesson 6 (the Ethics Rules Sheet and the store losses: B and C wasted 23 items) and Lesson 5 (field-trip rules and the zebra crossing at the school gate). Ask: 'How many can our group dry, mount and label this week? Who must say yes before we collect?'"),
 ("Whether learners can use a table of mould counts for leaves kept in four ways (a situation the unit never shows side by side) to judge three claims, and plan further evidence. It tests the central idea of the unit: removing water stops microbes, so pressing alone or sealing alone does not keep a specimen (Lessons 1, 8 and 14).",
  "Learners may agree with Achieng because the unit presses plants (M2), or with Chebet because a closed box sounds safe (M2), and may disagree with Barasa because they think time or chance decides (M1). Some ignore the table and pick the claim that sounds familiar.",
  "Lesson 8 (sheet D against pile C: the same pressing, different drying) and Lesson 1 (box B: closed, moist, mouldy). Ask: 'Which leaves lost their water? Which went mouldy? Were all the pressed leaves safe?'"),
]
QTAB = [
 ["1  The Two Beetle Boxes", "c) appreciate the importance of collecting, processing and preserving specimens; KIQ: how are specimens collected and preserved? (why some specimens last and others decay)", "L1, L8, L14"],
 ["2  Catching Small Animals in Kakamega", "a) identify apparatus used for collecting specimens; b) collect specimens using improvised and conventional apparatus (pitfall trap, sweep net, Tullgren funnel)", "L2, L4, L5, L9"],
 ["3  Wanjiku’s Herbarium Sheet", "b) collect, process and preserve specimens (KICD: herbarium: pressing, drying, mounting, labelling to include common/local name and locality, storage)", "L7, L8"],
 ["4  Soft and Hard Animals in Kisumu", "a) identify materials used for preserving specimens (preservatives); b) process and preserve animal specimens (sorting, ethanol/wet preservation); PCI safety", "L3, L10, L11"],
 ["5  The Group Budget", "Project: money planning and budgeting in the project on collecting, processing and preserving specimens", "L12"],
 ["6  The Field Trip to the Tea Estate", "b) collect specimens (KICD: observe the designated road crossing points); PCIs: safety and security, environmental conservation", "L5, L6, L12"],
 ["7  Four Ways to Keep Sukuma Wiki Leaves", "b) process and preserve specimens (drying, pressing); KIQ: how are specimens preserved? (argument item)", "L1, L8, L14"],
]
TALLY = {c[0]: c[4] for c in CODES}
PTS = [(r[0], f"{r[0][0]}a: 1 per line (3);  {r[0][0]}b: 1;  {r[0][0]}c: 1", "5") for r in QTAB]
PTS[4] = (QTAB[4][0], "5a: 1;  5b: 1", "2")
PTS[6] = (QTAB[6][0], "7a: 1 per line (3);  7b: 1;  7c: rubric below (3)", "7")

def build_guide():
    d = docx.Document(glob.glob(SRC + "*TeacherGuide_v2.docx")[0]); E = elems(d)
    setp(E, 1, f"Teacher Guide: {UNIT} Pre/Post Assessment", "Teacher Guide")
    setp(E, 2, f"Biology Grade 10  ·  KICD Sub-Strand 1.2 {UNIT}  ·  Use with the Question Booklet and Answer Sheet", "Biology Grade 10")
    setp(E, 3, f"Unit ID: {UNIT_ID}  (permanent identifier of the lesson sequence this test was built from)", "Unit ID")
    setp(E, 6, "The pretest and the posttest are the SAME test. Learners take it before Lesson 1 and again after Lesson 14. Because the test does not change, any difference in scores shows growth in understanding. Do not change, add or skip questions.", "The pretest")
    setp(E, 11, "Posttest: one session AFTER Lesson 14. It does not replace the Final Explanation or the project presentations, which are the unit's summative tasks.", "Posttest")
    setp(E, 14, "Not tested on paper: the hands-on and project work (handling the apparatus, building and testing the improvised apparatus, the field collecting, pressing and mounting, pinning, wet preservation, the project, the portfolio and the presentations). Assess these by observation and with the KICD rubric for this sub-strand during Lessons 4, 5, 7, 8, 9, 11, 13 and 14. The paper items test the reasoning behind them. No item asks learners to handle a preservative, to taste or smell anything, or to go near a road; formalin appears only as a statement to reject.", "Not tested on paper")
    setp(E, 15, "Learners do not need a calculator. In Question 5 the rule 'money left = KES 500 − total cost' is given and the numbers add by hand, but learners may need working space; they can use the margin of the answer sheet.", "Learners do not need")
    setp(E, 16, "Items test ideas that were taught in a named lesson and are in the KICD design. Not tested here (the 28 to 32 line limit leaves no room): the light trap, bait trap, envelopes for butterflies and tracing paper as named items; neem leaves and silica gel by name; how to kill an insect; the honesty of the portfolio (assessed in Lessons 13 and 14). Lists of apparatus are not asked for as recall; each item asks why an apparatus, step or rule fits a situation.", "Items test only")
    setp(E, 22, "Question 5 is a calculation (the money left in a project budget). Question 7 is an argument from data (Agree/Disagree, one choice from the data, and one short written answer in two parts).", "Question 5 is a calculation")
    fill(E[24], QTAB); cell_set(E[24].rows[0].cells[1], "KICD Sub-Strand 1.2 learning outcome")
    setp(E, 26, "Outcome c) (“appreciate the importance of collecting, processing and preserving specimens in Biology”) is partly an attitude; only its reasoning (why a well-made specimen lasts and stays useful) is scored, in Questions 1, 3 and 7. The project itself (planning, collecting, portfolio, presentation) is assessed with the KICD rubric, not on paper.", "Outcome f)")
    titles = [r[0] for r in QTAB]
    for k, i in enumerate((29, 31, 33, 35, 37, 39, 41)):
        setp(E, i - 1, f"Question {titles[k][0]}.  {titles[k][3:]}", "Question")
        t = E[i]
        for r, txt in zip(t.rows, NOTES[k]): cell_set(r.cells[1], txt)
    kt = E[44]; assert kt.rows[1].cells[0].text.strip() == "1a" and len(kt.rows) == 21
    for r, (part, (cor, why)) in zip(kt.rows[1:], KEY.items()):
        assert r.cells[0].text.strip() == part, (r.cells[0].text, part)
        cell_set(r.cells[1], cor); cell_set(r.cells[2], why)
    setp(E, 46, "Question 5 working: net 45 × 2 = KES 90; total cost 90 + 150 + 40 + 90 + 70 = KES 440; money left 500 − 440 = KES 60. Wrong values: KES 105 (net counted once: 45 + 150 + 40 + 90 + 70 = 395; 500 − 395 = 105), KES 440 (the total cost, not the money left), KES 940 (500 + 440, added instead of subtracting).", "Question 5 working")
    ct = E[50]; assert len(ct.rows) == 1 + len(CODES)
    for r, (cid, wording, where, short, tally, les) in zip(ct.rows[1:], CODES):
        cell_set(r.cells[0], cid); cell_set(r.cells[1], wording); cell_set(r.cells[2], where)
    tt = E[53]; assert len(tt.rows) == 1 + len(CODES)
    for r, (cid, *_rest) in zip(tt.rows[1:], CODES):
        cell_set(r.cells[0], cid); cell_set(r.cells[1], TALLY[cid]); cell_set(r.cells[2], "")
    lt = E[56]
    cell_set(lt.rows[4].cells[1], "Both the answer and the reason are wrong. The learner uses everyday ideas (for example: old things rot; a closed box keeps anything; only bought apparatus works; more specimens are better).")
    pt = E[61]; assert len(pt.rows) == 9
    for r, (q, how, pts) in zip(pt.rows[1:8], PTS):
        cell_set(r.cells[0], q); cell_set(r.cells[1], how); cell_set(r.cells[2], pts)
    setp(E, 62, "Question 7c rubric (3 points)", "Question 7c")
    rb = E[63]
    cell_set(rb.rows[1].cells[1], "Quotes or describes the numbers: for example the leaves pressed with the newspaper changed (0 of 10) and the leaves on the wire rack (1 of 10) had little or no mould, while the pressed leaves whose newspaper was never changed (7 of 10) and the sealed leaves (10 of 10) went mouldy.")
    cell_set(rb.rows[2].cells[0], "1 point: draws the conclusion")
    cell_set(rb.rows[2].cells[1], "Removing the water is what stops the mould (microbes): pressing alone (newspaper never changed) and sealing alone did not keep the leaves. Barasa’s claim is the one the data support.")
    cell_set(rb.rows[3].cells[0], "1 point: names valid extra evidence")
    cell_set(rb.rows[3].cells[1], "For example: repeat with more leaves or another plant (Lantana camara, a maize leaf); weigh the leaves before and after to show how much water left them; look again after 6 weeks; keep pressed, dried leaves in a damp corner and in a dry cupboard. Any idea that would genuinely test a claim.")
    setp(E, 64, "A learner who chose Achieng or Chebet cannot earn the conclusion point, but can still earn the data point and the evidence point if the evidence would genuinely test a claim.", "A learner who chose")
    d.save(DST + PFX + "TeacherGuide_v2.docx")

# ---------------------------------------------------------------- BUILD LOG
COVER = [
 ["a) identify apparatus and materials used for collecting, processing and preserving specimens", "L2, L3 (L4, L9, L10)", "Apparatus cards and real items (pooter, pitfall trap, sweep net, Tullgren funnel, light trap, bait trap, forceps, hand lens, secateurs, digger, collecting bags, envelopes, labels, gloves) sorted by job (L2); materials table by stage with costs and safety notes (L3); preservatives (L10).", "Yes: Q2 (apparatus by habitat and movement), Q4 (preservatives), Q3 (materials for a herbarium). Recall of the list is not tested."],
 ["b) collect, process and preserve specimens for biological studies using improvised and conventional apparatus", "L4, L5, L7, L8, L9, L11, L13", "Improvised apparatus built and tested (L4, L5); plant collecting and field notes (L7); herbarium (L8); small animals (L9); sorting, mounting, wet preservation, labelling (L11); project (L13).", "Yes, the reasoning: Q1, Q2, Q3, Q4, Q7. The practical skills are assessed by observation and the KICD rubric."],
 ["c) appreciate the importance of collecting, processing and preserving specimens in Biology", "L1, L14", "Store shelf phenomenon: why some specimens last and still 'tell us about the living things around us' (L1); presentations and the Final Explanation (L14).", "Partly (an attitude): the reasoning in Q1, Q3 (label keeps the sheet useful) and Q7. The attitude itself is not scored."],
 ["KIQ: How are specimens collected and preserved?", "L1 to L14", "The DQB and the class model 'collect, process, preserve, store, label' (later 'plan, collect, ...').", "Yes: the whole test."],
 ["Experience: search for information on apparatus and materials for collecting specimens", "L2, L3", "As (a).", "Yes: Q2, Q3, Q4 (the search itself is practical)."],
 ["Experience: improvise apparatus from locally available materials and use them", "L4, L5", "Bottle pitfall trap, mosquito-net sweep net, bottle Tullgren funnel, bottle pooter; fair test and improvement.", "Yes: Q2 (2a i, 2b, 2c, M4)."],
 ["Experience: observe the designated road crossing points while collecting specimens", "L5 (L6, L12)", "The zebra crossing at the school gate on the Kericho-Nakuru road, observed from the pavement; field-trip rules.", "Yes: Q6 (6a ii, 6b D, 6c B; M8). No learner is asked to go to a road."],
 ["Experience: make a herbarium (pressing, drying, mounting, labelling with common/local name and locality, storage and protection)", "L7, L8", "Field notes; press with newspaper changed daily for 3 days, then every 2 days; stiff card; label; dry cabinet; neem leaves and silica gel.", "Yes: Q3 and Q7. Protection from pests (neem, silica gel) is not tested by name."],
 ["Experience: collect small animals using appropriate apparatus (pooter, pitfall trap, forceps, sweep net, light traps, Tullgren funnel, bait trap)", "L9", "Four stations; bait and light traps demonstrated; at most 3 specimens per type, extras released.", "Yes: Q2. The light trap, bait trap and pooter are not in a test line (room)."],
 ["Experience: search for information on preservatives and discuss with peers", "L10", "Drying with silica gel and neem, salt, 70% ethanol / methylated spirit, formalin (toxic, avoided).", "Yes: Q4 (4a i, 4b, 4c). Salt is not tested."],
 ["Experience: process and preserve animal specimens (sorting, mounting on soft boards, ethanol/wet preservation, labelling)", "L11", "Sort hard-bodied and soft-bodied; pin on a soft board; 100 ml of 70% ethanol; label.", "Yes: Q4 (4a ii, 4b C, 4c A; M9)."],
 ["Project: collecting, processing and preserving with financial literacy (planning, budgeting, collection, recording); portfolio; presentations", "L12, L13, L14", "KES 500 budget for a group of 5 (example total KES 450, balance KES 50); honest portfolio; presentations with the rubric.", "Budgeting only: Q5 (calculation). Planning reasoning in Q6. The project, portfolio and presentation are assessed with the rubric."],
 ["PCIs: safety and security; environmental conservation. Values: unity, integrity", "L3, L5, L6, L10, L13", "Safety rules; ethics of collecting; honest portfolio.", "Safety: Q4 (4a i, 4a iii), Q6. Conservation: Q6 (M7). Unity and integrity are values: not scored."],
]
PARAS_S3 = [
 "Nine misconception codes (M1 to M9), SF and calc. They are listed with the unit lessons in the Teacher Guide, Section 5, and in prepost_v2_bio_specimen_codes.json (with the lines that carry each code, and the booklet text, for writing the check-for-understanding items). The unit names two of them itself: 'old things rot' as a Lesson 1 idea to revisit (M1), and 'If a specimen like C is placed in a dry cabinet but never dried first, what will happen?' (M2, Lesson 8). The others (M3 to M9) come from the unit's content and rules (for example 'do not use formalin', 'take only what is needed', 'never taste or sniff spirit') and from common learner ideas; the unit does not name them as misconceptions.",
 "Seven questions: 1 The Two Beetle Boxes (c, KIQ), 2 Catching Small Animals in Kakamega (a, b), 3 Wanjiku’s Herbarium Sheet (b, herbarium), 4 Soft and Hard Animals in Kisumu (a, b, safety), 5 The Group Budget (project budgeting; the calculation item), 6 The Field Trip to the Tea Estate (road crossing, conservation, safety), 7 Four Ways to Keep Sukuma Wiki Leaves (the argument item). 31 circled lines, one written item, 34 points. Template used: Biology_Animal_Gaseous_Exchange_and_Respiration_v2 (7 questions with a calculation slot at Q5 and the argument item at Q7), the same template as Cell Structure v2. A calculation slot fits because KICD names budgeting in the project and Lesson 12 teaches the sum. The Plant Nutrition v2 set (6 questions, no calculation) was the other candidate and was not used because it has no calculation slot.",
 "First build for this unit: no earlier pre/post set exists. Every question, option, code, key entry and data table was written from the lesson plans (generators/data/bio_specimen_data.js) and the KICD design; nothing was copied from another set.",
 "Lesson coverage, by lessonId: " + "; ".join([
   f"{LID[1]} (L1, the store shelf): Q1 and Q7 (M1, M2)", f"{LID[2]} (L2): Q2 (M3)", f"{LID[3]} (L3): Q3 (labels that do not run, M6), Q4 4a iii (never sniff spirit, M8)",
   f"{LID[4]} (L4): Q2 2a i, 2b D, 2c A (M4)", f"{LID[5]} (L5): Q2 (M4), Q6 6a ii (zebra crossing, M8)", f"{LID[6]} (L6): Q6 (M7)",
   f"{LID[7]} (L7): Q3 (field notes and label, M6)", f"{LID[8]} (L8): Q3 and Q7 (M2, M6)", f"{LID[9]} (L9): Q2 (M3), Q6 6b (keep few, release the rest, M7)",
   f"{LID[10]} (L10): Q4 (formalin, ethanol, M5)", f"{LID[11]} (L11): Q4 (sorting and wet preservation, M9)", f"{LID[12]} (L12): Q5 (budget, calc)",
   f"{LID[13]} (L13): no line of its own (implementation and the honest portfolio are practical)", f"{LID[14]} (L14): Q1 and Q7 (the Final Explanation's reasoning; the presentations are practical)"]) + ". Weakest links: Lesson 13 has no line; Lessons 4 and 5 share M4; Lesson 12 has only the calculation.",
 "Anchoring phenomenon (the shelf in the Kericho school store: butterflies A and herbarium sheet D last for years, grasshoppers B and leaves C decay within weeks): its reasoning is used in Q1 (a new pair of beetle boxes) and Q7, and sheet D stands behind Q3. The unit's own numbers (15 of 15, 8 of 8, 40 years, 10 years) are not reused. Supporting situations used: improvised apparatus (Q2), the field trip and the zebra crossing (Q6), the project budget (Q5). Transfer situation never taught: Q7 (four ways to keep sukuma wiki leaves, counted side by side; the unit compares D with C but never a wire rack or a sealed bag).",
]
PARAS_S4 = [
 "• Lesson count and time. KICD: '1.2 Specimen Collection and Preservation (14 lessons)'. The unit has 14 lessons, but by its own durations: 8 lessons of 40 minutes (L1, 2, 3, 5, 6, 9, 10, 12), 4 of 80 minutes (L4, 7, 8, 11) and 2 of 120 minutes (L13, 14): 320 + 320 + 240 = 880 minutes, 22 periods. UNIT.totalDuration says '14 lessons × 40 minutes = 560 minutes total', and the coverage note (data/new_units_2026-12-13/kicd_coverage_bio_specimen.md) says 840 minutes. The test refers to the unit's Lessons 1 to 14.",
 "• Methylated spirit and the Tullgren funnel lamp. Lesson 3's safety rule 2 says 'keep methylated spirit capped and away from flames and the Tullgren funnel lamp', but Lesson 9 Station 4 collected the soil animals 'into a container of ethanol-substitute (methylated spirit)' under the funnel with the lamp above it. Fixed 2026-12-13 (P0 brief 20261213T070127Z): Station 4 now collects into a covered jar of 70% ethanol below the funnel, away from the lamp's heat, with a low-wattage bulb (about 25 W); methylated spirit is not used at the station. The test is unchanged (4a iii is about sniffing spirit, not about the lamp).",
 "• Formalin is named in Lessons 3 and 10 only as a hazard ('toxic ... avoid; use ethanol, salt or drying instead'). The test uses it only as a False statement (4a i). No learner handles it.",
 "• Lesson 11 Part 1 says butterflies A were 'killed by pinching the thorax'. Killing methods are not tested.",
 "• Lesson 9 fits four 6-minute stations, two teacher demonstrations, the Explain questions, the DQB and the model into 40 minutes, with field practice at 'the edge of the tea estate road'. This looks tight; it does not affect the test.",
 "• Lesson 3's safety rules and Lesson 5's field-trip rules use the zebra crossing on the Kericho-Nakuru road; Q6 uses a different school (Nandi Hills) so that the item does not depend on one road.",
 "• The light trap ('a lamp over a white cloth at dusk') and the bait trap are teacher demonstrations only. They are not tested.",
 "• The teacher's original scheme of work was not read; the lesson sequence decides what is taught. ARES resource links in the unit were not used.",
]
PARAS_S5 = [
 "• Pretest and posttest are identical, and the test refers to Lesson 14 as the end of the unit.",
 f"• KICD numbering is used in all labels: 'KICD Sub-Strand 1.2 {UNIT}'. The module ID is bio_specimen (not bio_1_2, which in this repository is Chemicals of Life); META.substrand_id is 1.2 and the output folder is SS1.2_Specimen_Collection_and_Preservation. File names use the repository title.",
 f"• Permanent ID rule (coordination issue 23): the unit's unitId {UNIT_ID} is printed in the Teacher Guide header and in this log. It was read from META.unitId in generators/data/bio_specimen_data.js.",
 "• The answer sheet follows the layout of the other v2 Biology sheets (name, admission number, class, PRE/POST, circling grid, one written box with two parts for 7c). The guide's keys are by line, so they will carry over to a redesigned sheet.",
 "• Q5 (calculation) is in a Biology set because KICD names budgeting in the project and Lesson 12 teaches the sum (KES 450 total, KES 50 left). The rule 'money left = KES 500 − total cost' is given. Each wrong value comes from one error, so each carries the code calc. Prices are labelled 'sample prices' and are not the unit's card prices.",
 "• Q1 uses a new pair (beetle boxes in Embu) and new numbers so that it does not repeat the unit's shelf; the reasoning ('decay = moisture + microbes + pests') is the unit's.",
 "• Q2 asks for the BEST apparatus for ground beetles. Other apparatus (forceps, a pooter) could pick up a beetle seen on the soil; the item asks about collecting the beetles that walk on the soil, which the unit gives to the pitfall trap (L9: 'Why does a pitfall trap catch beetles and ants but not butterflies?').",
 "• Q3b: the correct order starts with field notes, because Lesson 7 says recording starts in the field ('label' is linked to 'collect'). The label written on the sheet is the neat copy of those notes.",
 "• Q4: the cupboard in the stem holds only 70% ethanol, methylated spirit and salt. Formalin is named only in line 4a i, which is False. Line 4a iii (sniffing spirit) is False by Lesson 3 rule 3 ('never taste or sniff spirit').",
 "• Q6: no learner is asked to go to or near a road; 6a ii is a False statement about crossing away from the zebra crossing. 6b B (catch three whole grasshoppers and release the others) follows Lesson 9 ('keeping at most 3 specimens per type').",
 "• Q7 asks 'name ONE more piece of evidence' as the guide's Pattern B says. The claims use no number that is not in the table. Barasa's claim is supported; the wire-rack leaves (1 of 10 mouldy) show that drying without pressing also keeps leaves, and the 7 of 10 pressed leaves with unchanged newspaper show that pressing alone does not.",
 "• Words outside KICD and the unit, used only in the situations: beetle boxes, tub, shoe boxes, wire rack, airy room, supplier, open day. All other terms (specimen, decay, moulds, microbes, silica gel, pitfall trap, sweep net, Tullgren funnel, leaf litter, hand lens, secateurs, herbarium, mount, stiff card, locality, collector, preservative, formalin, 70% ethanol, methylated spirit, soft board, zebra crossing, KES) come from KICD or the unit.",
 "• Kenyan places: Embu, Kakamega, Murang’a, Kisumu, Machakos, Nandi Hills, Meru. Names: Wanjiku, Barasa, Achieng, Chebet. Plants and animals are the unit's own (Lantana camara or mukenia, sukuma wiki, Kikuyu grass, grasshoppers, beetles, caterpillars, mites).",
 "• KICD levels are given for the five bundle questions (1, 2, 3, 4, 6). Q5 and Q7 are points only; no level rule was invented for them. Overall cut-offs are the exemplars' (80, 60, 40 per cent): with 34 points, Exceeds 28 to 34, Meets 21 to 27, Approaches 14 to 20, Below 0 to 13.",
]
INVENT = [
 ["Q1 (situation)", "Box P: 8 years, dried two weeks, airtight box with silica gel, 10 of 10 whole. Box Q: 2 months, moist in a closed tub, 7 of 10 mouldy", "Chosen to mirror the unit's boxes A and B without reusing their numbers (A: 10 years, 0 of 12 damaged; B: 12 weeks, 6 of 15 mouldy, 15 of 15 unusable)."],
 ["Q5 (sample prices)", "Mosquito net KES 45 per metre × 2; methylated spirit 100 ml KES 150; newspapers KES 40; stiff card KES 90; labels and tape KES 70; bottles KES 0. Total KES 440; left KES 60", "Close to the unit's Example Project Budget (net 1 m KES 50, spirit 100 ml KES 120, newspapers KES 30, card KES 80, tape and labels KES 60, gloves KES 70; total KES 450) but different, so the item is not the lesson's sum. Labelled 'sample prices'. 45 × 2 = 90; 90 + 150 + 40 + 90 + 70 = 440; 500 − 440 = 60. Wrong: 395 → 105; 440; 940."],
 ["Q7 table (sample data)", "Mould after 3 weeks, out of 10 leaves: pressed with newspaper changed 0; pressed, newspaper never changed 7; sealed in a plastic bag 10; wire rack in a dry, airy room 1", "Chosen to follow the unit: sheet D (newspaper changed) lasted, pile C (never changed) rotted, box B (closed and moist) went mouldy. The wire-rack result is an assumption that air drying of single leaves in a dry room mostly works; thick sukuma wiki leaves may need longer. Not checked against a measured source. Labelled 'sample data'."],
 ["Q2, Q3, Q4, Q6 contexts", "No numbers except 70% ethanol (the unit's figure) and 'three' grasshoppers (Lesson 9: at most 3 specimens per type)", "Situations only."],
]
SELFCHECK = {
 "Every question tests a KICD outcome; nothing beyond KICD is tested.": "Done. Map in Section 2 and the Teacher Guide. Every item maps to outcome a, b or c, the KIQ, a learning experience or the project. Two judgement calls: the calculation Q5 in Biology (budgeting) and Q7's wire-rack data (Section 6).",
 "Every term used appears in the KICD design or the unit.": "Done, with the everyday words listed in Section 5.",
 "28–32 circled lines, one written item, 35 points or fewer, at least 85% auto-scorable.": "Done. 31 circled lines; one written item (7c, 3 points); 34 points; 91.2% auto-scorable (31 of 34). Confirmed by scripts/prepost_check.py.",
 "Answer sheet fits on ONE A4 page.": "Checked by the checker script (converted to PDF).",
 "Correct answers spread across A–D (no letter above 40%).": "Done. Sequence for the 13 lettered lines (1b, 1c, 2b, 2c, 3b, 3c, 4b, 4c, 5a, 5b, 6b, 6c, 7b): BDACCADBCABDA. Shares: A 4/13 = 31%, B 3/13 = 23%, C 3/13 = 23%, D 3/13 = 23%. The 'BEST' answers are in different positions (1b B, 2b A, 3b C, 4b D, 6b B). The correct option is not the longest in any lettered item (checked by script).",
 "Every wrong option has exactly one misconception code.": "Done. Each wrong option and each True/False line has exactly one code in the key; none was left uncoded.",
 "No answer-giving stems; each BEST-REASON item follows from the item before it.": "Done. 1c, 2c, 3c, 4c and 6c each support the idea chosen in the item above. The Q4 stem names the cupboard's preservatives but not formalin, so it does not answer 4a i.",
 "No homework item tested verbatim.": "Done. The unit's numbers (12 butterflies, 15 grasshoppers, 8 leaves, 40 and 10 years, KES 450 and 50) are not used; Q5 uses its own sample prices.",
 "All contexts Kenyan; British spelling; SI units; constants stated.": "Done. Units: KES, ml, metres, per cent. The rule for money left is stated in Q5; no constant is needed.",
 "Every calculation re-worked by hand; every answer key entry double-checked.": "Q5: 45 × 2 = 90; 90 + 150 + 40 + 90 + 70 = 440; 500 − 440 = 60. Wrong: 45 + 150 + 40 + 90 + 70 = 395 and 500 − 395 = 105; 440; 500 + 440 = 940. Key entries were read back from the item bank used to build the booklet and checked against the unit: 1a (L1), 2a (L4, L9), 3a (L3, L7, L8), 4a (L3, L10, L11), 6a (L5, L6). Q7 rows checked against the three claims by hand.",
 "Data tables realistic and labelled 'sample data'.": "Done (Q7b); see Section 6. Q5 prices are labelled 'sample prices'.",
 "No item depends on a practice KICD advises against.": "Done. No item asks learners to handle formalin or spirit, to taste or sniff anything, to kill an animal, or to go near a road. Formalin and sniffing appear only in False lines.",
 "Build log lists all unit problems, assumptions and invented numbers.": "Done (Sections 4, 5, 6).",
}
JUDGE = [
 "• Q5 is a calculation in a Biology set. KICD names budgeting in the project and Lesson 12 teaches the sum. Keep it, or replace it with a seventh bundle (it is 2 of 34 points)?",
 "• Q7 uses a wire-rack result (1 of 10 mouldy) that is an assumption, not a measurement. Is it realistic for thick sukuma wiki leaves in your area, or should the number be higher?",
 "• Q2 2a ii says the Tullgren funnel's lamp makes the animals move down, away from the heat and drying. Lesson 9 asks 'Why does a Tullgren funnel need a lamp above leaf litter?' Is the wording fair for Grade 10?",
 "• Q4 4a i and 4a iii are safety lines (formalin, sniffing spirit). Is a False statement about formalin appropriate, given that the school will not use it?",
 "• Q6 uses a road and a zebra crossing near a tea estate. Does it fit your school, or should the setting be changed?",
 "• The light trap, bait trap, pooter, neem leaves and silica gel have no line of their own (room). Is that acceptable?",
 "• The unit's time (880 minutes by its own lesson lengths) is far above KICD's 14 lessons (560 minutes). This does not change the test, but the posttest date depends on it.",
 "• Lesson 13 (implementation and the honest portfolio) has no line of its own. Is that acceptable?",
 "• Time check: take the test yourself. On first use, record how long learners actually took (the guide expects well under 40 minutes). Q5 needs four additions and a subtraction and Q7 needs reading a table and writing, so they are the slowest.",
]

def build_log():
    d = docx.Document(glob.glob(SRC + "*BuildLog_v2.docx")[0]); E = elems(d)
    setp(E, 1, f"Build Log: {UNIT} Pre/Post Assessment (v2)", "Build Log")
    setp(E, 2, f"Biology Grade 10  ·  KICD Sub-Strand 1.2 {UNIT}  ·  Built by Claude (P1), 12 December 2026 (a new set: no earlier version exists)", "Biology Grade 10")
    setp(E, 3, f"Unit ID (META.unitId in {MOD}_data.js): {UNIT_ID}", "Unit ID")
    t = E[5]
    rows = [
     ("Build Guide", "PrePost_Assessment_Build_Guide_v2.0.docx (repo root; version 2.0, approved 3 December 2026) as applied in the existing v2 sets, and scripts/prepost_check.py. Method copied from the Chemistry 1.1 set (prepost_v2_chem_1_1.py) and the Cell Structure set (prepost_v2_bio_1_3.py): in-place text swaps on a finished v2 set."),
     ("Unit (lesson sequence)", f"generators/data/{MOD}_data.js (module {MOD}; META.unitId as above), read in full: 14 lessons with their lessonIds, titles, durations, phases, the store-shelf phenomenon and the safety rules. The unit's own title line reads 'Sub-Strand 1.2 (14 Lessons)'. The LessonSequence docx, quiz JSON and Final Explanation document were not opened."),
     ("KICD", "data/new_units_2026-12-13/kicd/bio_specimen_kicd.txt (extract of data/raw/curriculum_text/g10_biology_kicd_layout.txt lines 441-531, PDF pp. 21-24, and the strand 1.0 rubric) and data/new_units_2026-12-13/kicd_coverage_bio_specimen.md. Strand 1.0 Cell Biology and Biodiversity, Sub-Strand 1.2 Specimen Collection and Preservation (14 lessons): outcomes a) to c), KIQ 'How are specimens collected and preserved?'. KICD gives no 'include' or 'avoid' limits for this sub-strand."),
     ("Template set", "data/pre_post_assessments/Biology_Animal_Gaseous_Exchange_and_Respiration_v2/ (7 questions, 31 circled lines, 34 points, calculation at Q5, argument at Q7). Layout, headings and tables were kept and ALL question, key, code and log text was replaced by the script prepost_v2_bio_specimen.py. The template is never modified."),
     ("Style models", "The Carbon TIME PDFs were not read in this build; the bundle pattern (True/False, choose, give the reason, written reasoning) was taken from the template set."),
    ]
    assert len(t.rows) == 6
    for r, (a, b) in zip(t.rows[1:], rows): cell_set(r.cells[0], a); cell_set(r.cells[1], b)
    fill(E[7], COVER)
    block(E, 9, 14, PARAS_S3)
    E = elems(d)
    def idx(prefix):
        return [k for k, e in enumerate(E) if isinstance(e, Paragraph) and e.text.startswith(prefix)][0]
    i4, i5 = idx("4 Unit problems"), idx("5 Assumptions")
    block(E, i4 + 1, i5 - 1, PARAS_S4)
    E = elems(d)
    i5, i6 = idx("5 Assumptions"), idx("6 Invented")
    block(E, i5 + 1, i6 - 1, PARAS_S5)
    E = elems(d)
    i6 = idx("6 Invented")
    fill(E[i6 + 1], INVENT)
    setp(E, i6 + 2, "No other number or data set was invented. There are no measurements or constants other than those in Q1, Q5 and Q7.", "No other number")
    i7 = idx("7 Step 7")
    sc = E[i7 + 1]
    for r in sc.rows[1:]:
        k = r.cells[0].text.strip()
        if k not in SELFCHECK: sys.exit("self-check row not mapped: " + k)
        cell_set(r.cells[1], SELFCHECK[k])
    i8, i9 = idx("8 For the teacher"), idx("9 Hand-over")
    block(E, i8 + 1, i9 - 1, JUDGE)
    E = elems(d)
    i9 = idx("9 Hand-over")
    setp(E, i9 + 1, f"Built: Biology KICD Sub-Strand 1.2 {UNIT}, module {MOD} (this set; a new unit). Skipped: all other units. The set is a draft for teacher review and sign-off; it has not been uploaded to Drive.", "Built:")
    i10 = idx("10 Lesson IDs")
    lt = E[i10 + 2]; assert isinstance(lt, Table)
    resize(lt, 1 + len(LES))
    for k, (lid, title) in enumerate(LES, 1):
        cs = row_cells(lt.rows[k])
        for c, txt in zip(cs, (str(k), lid, title)): cell_set(c, txt)
    setp(E, i10 + 1, f"Permanent identifiers read from generators/data/{MOD}_data.js (unit {UNIT_ID}). Each lesson number is the number in the current sequence on the date of this build; the lessonId is permanent.", "Each lesson number")
    d.save(DST + PFX + "BuildLog_v2.docx")

def stale_scan():
    bad = ["tilapia", "respir", "Gaseous", "yeast", "Yeast", "RQ", "Odhiambo", "Iten", "Eldoret", "bubbles", OLD_UNIT_ID, "Naivasha", "Kisumu fish",
           "3.3", "ARES-L-TCTDVJQX", "lactic", "Akinyi", "Kiprop", "Zawadi", "gills", "lungs", "oxygen"]
    n = 0
    for f in glob.glob(DST + "*.docx"):
        d = docx.Document(f)
        txt = "\n".join(p.text for p in (list(d.paragraphs) + [p for t in d.tables for r in t.rows for c in r.cells for p in c.paragraphs]))
        for s in d.sections: txt += "\n" + "\n".join(p.text for p in s.header.paragraphs + s.footer.paragraphs)
        for b in bad:
            if b in txt.replace("Biology_Animal_Gaseous_Exchange_and_Respiration_v2", "TEMPLATE"):
                n += 1; print("STALE", os.path.basename(f), b, [l[:90] for l in txt.split("\n") if b in l][:2])
    return n

def option_check():
    """correct option never strictly the longest; report lengths"""
    bad = 0
    groups = {"1b": [10, 11, 12, 13], "1c": [15, 16, 17, 18], "2b": [26, 27, 28, 29], "2c": [31, 32, 33, 34], "3b": [42, 43, 44, 45], "3c": [47, 48, 49, 50],
              "4b": [58, 59, 60, 61], "4c": [63, 64, 65, 66], "5a": [70, 71, 72, 73], "5b": [75, 76, 77, 78], "6b": [86, 87, 88, 89], "6c": [91, 92, 93, 94]}
    for part, ix in groups.items():
        L = [len(BOOK[i][0]) for i in ix]; a = "ABCD".index(KEY[part][0][0])
        if L[a] == max(L) and sorted(L)[-1] > sorted(L)[-2]: bad += 1; print("LONGEST", part, L)
    return bad

if __name__ == "__main__":
    os.makedirs(DST, exist_ok=True)
    print("correct-is-longest:", option_check())
    build_booklet(); build_sheet(); build_guide(); build_log(); write_codes_json()
    print("stale hits:", stale_scan())
    print("wrote", DST)
