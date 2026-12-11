"""CFU drafts for gensci_1_2 (General Science, The Cell, unit ARES-U-F70TQH4K). Codes from prepost_v2_gensci_1_2_codes.json.
40-minute rule (Mark, 2026-12-09): at most ONE CFU per 40-minute lesson. Every lesson here is 40 minutes.
Run from the repo root:  venv/bin/python -I data/cfu_pilot_2026-12-06/source/cfu_gensci_1_2.py
Writes substrands/gensci_1_2.json (MANIFEST.json not touched), stamps the unitId, rebalances letters, then runs the checks below
(codes in the pre/post set, shape, lengths, banned wording, rule 7: difflib ratio < 0.80 against every pre/post stem, line and option)."""
import sys, json, subprocess, difflib, re
sys.path.insert(0, '/home/markk/ares/cbe-generation-system/data/cfu_pilot_2026-12-06/source')
from mkjson_nomanifest import make, H
from cfu_math_common import coverage
from cfu_common_v2 import C

MOD, UID = 'gensci_1_2', 'ARES-U-F70TQH4K'
PP = 'General_Science_The_Cell_v2'
cfus = [
 C(1, 'OBSERVE', "After learners complete the CL1 instrument comparison and the CL2 cases, before the Explain phase on how electron preparation differs from light observation.", "the Explain phase (electron preparation and image contrast)",
   "Choose the instrument from the question: a light microscope for living, moving cells; a transmission electron microscope (TEM) for fine detail inside thin, prepared sections.",
   "M2", "mixes up what the light and electron microscopes use or are used for",
   "A scientist wants to see the folds inside a mitochondrion. Which instrument should she use?",
   ("A transmission electron microscope, which shows detail inside thin sections.", "Only electrons resolve detail that small; the section must be thin and prepared."),
   [("A light microscope, with the photo zoomed up on a big screen.", "M1", "thinks enlarging a picture adds detail.", '"just zoom in more" (M1).'),
    ("A light microscope, because it shows living cells moving.", "SF", "gives a true fact that does not answer the question (the folds need fine detail).", '"light microscopes show living cells" (SF).'),
    ("A light microscope fitted with a much brighter lamp, the way an electron one works.", "M2", "thinks an electron microscope is a brighter light microscope.", '"more light shows more" (M2).')],
   "the folds are far too small for light; only a TEM resolves detail inside a thin section.",
   "Return to the CL1 table: \"What does each instrument use? What does each show best?\" Ask: \"Which question needs living movement? Which needs inside detail?\" Then ask one similar question about watching an amoeba move.",
   "Pre/post Question 1 (1a, 1b, 1c) asks why a zoomed photo shows no ribosomes and which microscope is used for living cells. This asks learners to choose an instrument for a new task (folds in a mitochondrion).",
   ""),
 C(2, 'EXPLAIN', "After learners sketch the CL3 onion root image and record supported and uncertain labels, during the Explain phase, before the Driving Question Board step.", "the Driving Question Board step (what an animal light image could show)",
   "Not seen is not the same as absent. A light image shows the cell outline, but the membrane is too thin to be seen as a separate layer.",
   "M3", "thinks a part that cannot be seen in a picture is not there",
   "In a light image of onion root cells, learners cannot see a separate cell membrane. What should they write?",
   ("It is there, but too thin to see as a separate layer with this microscope.", "Every cell has a membrane; light cannot resolve it next to the wall."),
   [("Root cells have no cell membrane, because none can be seen in the light image.", "M3", "thinks not seen means not there.", '"I can\'t see it, so it isn\'t there" (M3).'),
    ("In plant cells the cell wall takes the place of the membrane.", "M4", "thinks the wall replaces the membrane.", '"the wall does the membrane\'s job" (M4).'),
    ("The stain has washed the membrane away from every cell.", "SF", "an idea unrelated to what the image can show.", '"the stain removed it" (SF).')],
   "every cell has a membrane; the light microscope cannot show it apart from the wall.",
   "Write three labels on the board: \"seen\", \"not resolved\", \"absent\". Ask: \"Which one fits the membrane in this image? What would we need to see it?\" Then ask one similar question about ribosomes in the same image.",
   "Pre/post 2a ii (a plant cell has a membrane just inside its wall) and 3a iii (a cell edge outside the picture) are True/False lines. This asks what to write about a part the light image cannot resolve, a different facet (recording evidence).",
   ""),
 C(3, 'OBSERVE', "After learners describe the nucleus, cytoplasm and outline in the CL4 cheek-cell image and compare it with CL3, before the Explain phase.", "the Explain phase (why different tissues are not a controlled comparison)",
   "A light image of a cheek cell shows the nucleus and outline. Small grains cannot be named as mitochondria, because light cannot resolve them.",
   "M2", "thinks a light microscope can show and identify mitochondria",
   "A light image of a cheek cell shows small dark grains in the cytoplasm. Can each grain be labelled a mitochondrion?",
   ("No: this microscope cannot show them clearly enough to tell what they are.", "The image does not resolve their shape or folds."),
   [("Yes: every small grain in an animal cell is a mitochondrion.", "M2", "thinks a light image can identify mitochondria.", '"grains in animal cells are mitochondria" (M2).'),
    ("Yes, after zooming the photo on a big screen until the folds inside them show.", "M1", "thinks zooming adds detail.", '"zoom in and you will see" (M1).'),
    ("No, because animal cells have no mitochondria at all.", "M4", "mixes up plant and animal cell parts.", '"mitochondria are only in plants" (M4).')],
   "the light microscope cannot resolve what the grains are; naming them would go beyond the evidence.",
   "Point to one grain: \"What can we really see: size, shape, folds? Is that enough to name it?\" Then show a TEM of a mitochondrion beside it and ask one similar question about a grain in a leaf cell.",
   "Pre/post 1b and 1c ask why a zoomed cheek-cell photo shows no ribosomes. This asks whether grains can be named mitochondria, a different part and a different facet (labelling from evidence).",
   ""),
 C(4, 'EXPLAIN', "After learners make the labelled CL5 sketch of the leaf TEM and list supported and unresolved features, during the Explain phase, before the Driving Question Board step.", "the Driving Question Board step (should an animal TEM look like a textbook model?)",
   "A still TEM picture shows where chloroplasts are and their shape. Their job, photosynthesis, is known from other evidence; the picture does not show it happening.",
   "M8", "thinks a still picture shows a life process happening",
   "A TEM picture of a leaf cell shows chloroplasts. What does the picture alone show?",
   ("Where the chloroplasts are and their shape, but not food being made.", "A still picture shows structure, not a process or its rate."),
   [("How fast the chloroplasts were making food at that moment.", "M8", "thinks a still picture shows a process and its rate.", '"you can see them working" (M8).'),
    ("That the leaf cell has no mitochondria, since chloroplasts give energy.", "M4", "thinks plant cells have no mitochondria.", '"chloroplasts replace mitochondria" (M4).'),
    ("That the cell was alive and moving when the picture was taken.", "M2", "thinks TEM specimens are living cells.", '"it was photographed alive" (M2).')],
   "a still picture shows structure only; that chloroplasts make food is known from other evidence.",
   "Hold up the CL5 picture: \"Can a photo show speed? What would we need to measure to know food is being made?\" Then ask one similar question about the nucleus in the same picture.",
   "Pre/post 3c B (folds in a still picture show how fast a mitochondrion works) tests the same idea for mitochondria. This uses the chloroplast in the Lesson 4 leaf TEM; the teacher may judge it close.",
   ""),
 C(5, 'EXPLAIN', "After learners annotate the CL6 heart muscle TEM and compare it with the CL4 cheek-cell light image, during the Explain phase, before the Driving Question Board step.", "the Driving Question Board step (how functions belong in a model)",
   "An electron microscope resolves much finer detail than a light microscope, so a TEM shows folds inside mitochondria that a light image cannot.",
   "M2", "mixes up what the two microscopes can show",
   "Why does the heart muscle TEM show folds inside mitochondria, but the cheek-cell light image does not?",
   ("Electrons can show much finer detail than light can.", "Resolving power, not picture size, decides the detail."),
   [("The TEM picture is printed bigger, so it shows more.", "M1", "thinks a bigger picture means more detail.", '"bigger picture, more detail" (M1).'),
    ("Cheek cells have no mitochondria, because none show in the image.", "M3", "thinks not seen means not there.", '"none seen, so none there" (M3).'),
    ("The heart cell was alive, so its mitochondria were moving and easy to see.", "M2", "thinks TEM specimens are living.", '"it was alive in the microscope" (M2).')],
   "electrons resolve much finer detail than light; picture size does not.",
   "Put the two pictures side by side: \"Which instrument made each? Which can separate two points closer together?\" Then ask one similar question about ribosomes.",
   "Pre/post 1b and 1c ask why a zoomed light photo shows no ribosomes. This compares a TEM with a light image of two different cells, the Lesson 5 comparison, and asks for the reason.",
   "Lesson 5 stresses that different tissues are not a controlled comparison; the CFU asks only about detail, not about the tissues."),
 C(6, 'OBSERVE', "After learners build the CL7 structure, function and benefit table, before the Explain phase on two functions.", "the Explain phase (explaining two functions)",
   "Ribosomes make proteins. They are found in both plant and animal cells.",
   "M5", "gives a cell part the wrong job",
   "Which part of a cell makes proteins?",
   ("The ribosomes, found in both plant and animal cells.", "Ribosomes join amino acids into proteins."),
   [("The mitochondria, which also make the cell’s food and energy.", "M5", "gives mitochondria the job of making food.", '"mitochondria make everything" (M5).'),
    ("The cell wall, found only in plant cells.", "M5", "gives the cell wall the wrong job.", '"the wall builds things" (M5).'),
    ("The vacuole, which stores the proteins it makes.", "M5", "gives the vacuole the wrong job.", '"the vacuole is a store, so it makes" (M5).')],
   "ribosomes make proteins in every cell, plant or animal.",
   "Return to the CL7 table: \"Which row says 'makes proteins'? Is that part in plant cells, animal cells or both?\" Then ask one similar question about the nucleus.",
   "Pre/post 3a i and 3a ii test the nucleus and membrane; 3b and 3c test mitochondria. This asks about ribosomes, which no pre/post line tests.",
   ""),
 C(7, 'EXPLAIN', "After learners draw both CL8 models and compare shared and plant-only parts, during the Explain phase, before the Driving Question Board step.", "the Driving Question Board step (how a cell contributes to tissues)",
   "The cell wall supports the plant cell and keeps its shape; the cell membrane, just inside it, controls what enters and leaves.",
   "M4", "thinks the wall and the membrane do the same job, or one replaces the other",
   "A plant cell has a cell wall and a cell membrane. What does each one do?",
   ("The wall supports the cell; the membrane controls what goes in and out.", "Two boundaries, two different jobs."),
   [("The wall controls what goes in and out; the membrane gives the cell support.", "M5", "swaps the jobs of the wall and the membrane.", '"the outside one is the gate" (M5).'),
    ("They do the same job, so a plant cell only needs one of them.", "M4", "thinks the wall replaces the membrane.", '"one is spare" (M4).'),
    ("The wall makes food for the cell; the membrane stores water.", "M5", "gives both parts wrong jobs.", '"the wall feeds the cell" (M5).')],
   "the wall gives support and shape; the membrane controls exchange.",
   "Draw the two boundaries on the board, wall outside, membrane inside. Ask: \"What would happen to a cell with a wall but no membrane? With a membrane but no wall?\" Then ask one similar question about an animal cell.",
   "Pre/post 2a ii says the membrane lies just inside the wall (True/False). This asks what each boundary does, a different facet (function).",
   ""),
 C(8, 'PREDICT', "At the start of the Observe phase, after learners predict where an organelle and a one-celled organism fit, before they construct the CL9 maps.", "constructing the two CL9 organisation maps",
   "An organelle, such as a mitochondrion, is a part inside a cell. It comes below the cell in the levels: organelle, cell, tissue, organ, organ system, organism.",
   "M7", "mixes up the levels of organisation",
   "Where does a mitochondrion fit in the levels of organisation?",
   ("It is a part inside a cell, so it comes below the cell.", "Organelles are parts of cells, not a separate stage above them."),
   [("It is a tissue, made of many cells working together in the body.", "M7", "treats an organelle as a tissue.", '"it has its own job, so it is a tissue" (M7).'),
    ("It is an organ, because it has its own job to do.", "M7", "treats an organelle as an organ.", '"anything with a job is an organ" (M7).'),
    ("It comes between the cell and the tissue.", "M7", "puts the organelle above the cell.", '"cells make organelles, organelles make tissues" (M7).')],
   "a mitochondrion is inside a cell, so it is below the cell level.",
   "Draw nested boxes: organelle inside cell inside tissue inside organ. Ask: \"Which box is inside which?\" Then ask one similar question about a chloroplast in a leaf.",
   "Pre/post Question 4 asks whether every living thing has organs and the order cell, tissue, organ, organ system, organism. This asks where an organelle fits, which no pre/post line asks.",
   "Placed at the start of the Observe phase so the maps can use the answer; the teacher may move it to the Model Building exit."),
 C(9, 'EXPLAIN', "After groups construct the CL10 models and their function keys, during the Explain phase, before the Driving Question Board step.", "the Driving Question Board step (an evidence-based model improvement)",
   "A cell model shows where parts are and what each is for. It does not carry out life processes, and real cells do not all look like it.",
   "M8", "thinks a model or picture can carry out or show a life process",
   "A group makes a cell model from card and beans. What can the model show?",
   ("Where the parts are and what each part is for.", "A model is a representation of structure and function."),
   [("The cell respiring, because its mitochondrion beans are in place.", "M8", "thinks a model carries out a process.", '"it has mitochondria, so it respires" (M8).'),
    ("Exactly what every plant cell looks like inside.", "M6", "thinks every cell matches one model.", '"all plant cells look like this" (M6).'),
    ("How fast food is made in each card chloroplast.", "M8", "thinks a model shows the rate of a process.", '"you can see the speed" (M8).')],
   "a model shows structure and job; it does not respire, and not every cell looks like it.",
   "Hold up one model: \"Is it alive? Does it use energy? Do root cells look like this?\" Then ask one similar question about a drawing in the textbook.",
   "Pre/post 3b C and 3c B test the same idea with a still picture. This uses the Lesson 9 card model, a different object, and adds the 'every cell looks like this' option (M6).",
   "Lesson 9 is a practical lesson (20 minutes of construction); confirm a 3-minute CFU fits before clean-up."),
]
none = {
 10: "Digital source lesson (search, save and credit an image claim): the check is each learner's action log; no new science idea is taught.",
 11: "Claim audit: learners audit all six poster claims, which is itself the check; every idea it audits has a CFU in Lessons 1 to 9.",
 12: "Independent cell-image and organisation audit (the unit's summative task): individual work only; the task itself is the check.",
}
findings = [
 "9 CFUs for 12 lessons, one per 40-minute lesson (Lessons 1 to 9). Lessons 10 (digital sources), 11 (claim audit) and 12 (independent audit) have none.",
 coverage(cfus) + ". Every pre/post code (M1 to M8, SF) appears at least once.",
 "Close to pre/post: the Lesson 4 CFU (a still picture does not show food being made) uses the same idea as pre/post 3c B for chloroplasts instead of mitochondria. The Lesson 9 CFU uses the same idea for a model. Teachers may drop one of them.",
 "The Lesson 8 CFU sits at the start of the Observe phase, not after it, so the maps can use the answer.",
 "The unit's companion cards (CL1 to CL14) are not in generators/data; 'when' lines name them as the lesson does, but their contents were not checked.",
]
make(MOD, 'General Science', 'The Cell', PP, none, cfus, findings)
f = H + f'substrands/{MOD}.json'; j = json.load(open(f))
j = {k: v for kv in [[(k, v)] + ([('unitId', UID)] if k == 'module' else []) for k, v in j.items() if k != 'unitId'] for k, v in kv}
json.dump(j, open(f, 'w'), indent=1, ensure_ascii=False); open(f, 'a').write('\n')
subprocess.run([sys.executable, '-I', H + 'source/balance_answers.py', MOD], check=True)

# ---- checks
j = json.load(open(f)); pp = json.load(open(H + 'source/prepost_v2_gensci_1_2_codes.json'))
codes = {c['id'] for c in pp['codes']}
norm = lambda s: re.sub(r'\s+', ' ', s.lower()).strip()
texts = []
for k, it in pp['items'].items():
    texts.append((k + ' stem', norm(it['stem'])))
    for i, t in enumerate(it.get('lines', []) + it.get('options', [])): texts.append((f'{k} {i}', norm(t)))
fails, worst = [], (0, '')
for c in j['cfus']:
    n = c['lesson']
    if c['code'] not in codes or any(w['code'] not in codes for w in c['wrong']): fails.append(f'L{n}: code not in pre/post set')
    if len(c['options']) != 4 or len({norm(o) for o in c['options']}) != 4 or len(c['wrong']) != 3 or len(c['reasonLooks']) != 4: fails.append(f'L{n}: shape')
    if len(c['question']) > 115 or max(map(len, c['options'])) > 85: fails.append(f'L{n}: too long')
    if re.search(r'all of the above|none of the above|\bNOT\b', c['question'] + ' '.join(c['options'])): fails.append(f'L{n}: banned wording')
    L = [len(o) for o in c['options']]; a = 'ABCD'.index(c['answer'])
    if L[a] == max(L) and sorted(L)[-1] > sorted(L)[-2]: fails.append(f'L{n}: correct option is the longest {L}')
    for x in [c['question']] + c['options']:
        for k, t in texts:
            r = difflib.SequenceMatcher(None, norm(x), t).ratio()
            if r > worst[0]: worst = (r, f'L{n} vs {k}')
            if r >= 0.80: fails.append(f'L{n} vs {k}: ratio {r:.2f}')
lids = [c['lessonId'] for c in j['cfus']]
if len(lids) != len(set(lids)): fails.append('more than one CFU in a 40-minute lesson')
print(f"{MOD}: {len(j['cfus'])} CFUs, answers {''.join(c['answer'] for c in j['cfus'])}, worst ratio {worst[0]:.2f} ({worst[1]}), FAIL {len(fails)}")
for x in fails: print('  FAIL', x)
sys.exit(1 if fails else 0)
