"""CFU drafts for gensci_1_1 (General Science, Introduction to General Science, unit ARES-U-8P9V4DHN). Codes from prepost_v2_gensci_1_1_codes.json.
40-minute rule (Mark, 2026-12-09): at most ONE CFU per 40-minute lesson. Every lesson here is 40 minutes.
No CFU in the Predict phase (P0 decision 2026-12-13): each CFU is in the Explain phase, after the Observe task.
No CFU in Lesson 7 (independent task). Numbers work out by hand; every record is supplied data (GS rule set, batch 5).
Answer letters: the unit's own order from balance_answers.seeded_order (P0 brief 20261213T220051Z-P1).
Run from the repo root:  venv/bin/python -I data/cfu_pilot_2026-12-06/source/cfu_gensci_1_1.py
Writes substrands/gensci_1_1.json (MANIFEST.json not touched), stamps the unitId, rebalances letters, then runs cfu_gensci_check.check."""
import sys
sys.path.insert(0, '/home/markk/ares/cbe-generation-system/data/cfu_pilot_2026-12-06/source')
from mkjson_nomanifest import make
from cfu_math_common import coverage
from cfu_common_v2 import C
from cfu_gensci_check import finish

MOD, UID = 'gensci_1_1', 'ARES-U-8P9V4DHN'
PP = 'General_Science_Introduction_to_General_Science_v2'
DATA = "Answered from supplied data; no apparatus is used for this check."
DQB = "the Driving Question Board step"
cfus = [
 C(1, 'EXPLAIN', "After pairs complete the GS11 case table, during the Explain phase when the class builds a definition of General Science and links the cases to living things, materials and physical processes, before the Driving Question Board step.", DQB + " (questions about knowing what happened)",
   "General Science asks evidence-seeking questions about living things, materials and physical processes, and links them.",
   "M1", "does not see everyday questions as ones evidence can answer",
   "Why does yeast dough rise? Why does an iron gate rust? Why does a spoon in hot tea warm? What do these show?",
   ("Science spans living things, matter and processes", "Yeast (living), rusting iron (a material) and heat flow (a physical process) are all science questions."),
   [("They are home questions, so they are not science", "M1", "thinks everyday questions are not science.", '"science is not about the kitchen" (M1).'),
    ("Each one belongs to a different school subject only", "M1", "does not see the areas of science as connected.", '"they are separate subjects" (M1).'),
    ("Dough, gates and spoons are found in most homes", "SF", "a true fact that does not answer the question.", '"they are common" (SF).')],
   "each question can be answered with evidence, and together they cover living things, materials and physical processes.",
   "Write three headings: living things, materials, physical processes. Ask: \"Where does each question go? What could we observe or measure to answer it?\" Then ask one similar question: why does milk go sour?",
   "Pre/post 1a i, 1b and 1c test the meaning of General Science with the notice board. This asks how the areas connect.",
   DATA),
 C(2, 'EXPLAIN', "After pairs classify the six GS12 statements and propose two explanations, during the Explain phase when the class contrasts “consistent with” and “proves”, before the Driving Question Board step.", DQB + " (what would tell rain from a spill)",
   "Several explanations can fit the same observations; one that fits is not proven until other checks rule out the rest.",
   "M3", "takes one explanation that fits as proven",
   "A desk by an open window is wet, and an open water bottle lies on it. What do these observations support?",
   ("More than one cause fits; check further", "Rain, a spill or condensation could fit; a further observation (such as a wet sill) could tell them apart."),
   [("The open bottle proves that water was spilt", "M3", "takes one fitting explanation as proven.", '"the bottle proves it" (M3).'),
    ("The open window proves that rain came in", "M3", "takes the other explanation as proven.", '"the window proves it" (M3).'),
    ("“A spill wet the desk” is an observation", "M2", "calls an inference an observation.", '"we can see it was spilt" (M2).')],
   "rain, a spill or condensation could fit what was seen, so more evidence is needed before choosing.",
   "Draw two columns: observed, inferred. Ask: \"Which explanation does each observation fit? Which one observation would tell them apart?\" Then ask one similar question about a wet floor by a door.",
   "Pre/post 3a i (thread observation and inference) and 3c C test this idea with the cloth test. This uses a new wet-desk case.",
   DATA),
 C(3, 'EXPLAIN', "After learners complete the GS13 table and the two means, during the Explain phase when they use means and variation to support a conditional inference, before the Driving Question Board step.", DQB + " (fair comparisons and other paper properties)",
   "A mean of repeated readings, not one reading or a total, supports a comparison for the conditions of the test.",
   "M4", "does not use the repeated readings and their mean",
   "In 2 minutes, water rose 12, 14 and 10 mm in paper P and 6, 8 and 7 mm in paper Q. Which conclusion is best?",
   ("P rose more here: means 12 mm and 7 mm", "Means 36 ÷ 3 = 12 mm and 21 ÷ 3 = 7 mm, for this test only."),
   [("P rose more: its top strip reached 14 mm", "M4", "uses one reading, not the means.", '"the highest strip decides" (M4).'),
    ("P had the greater mean rise: 36 mm to 21 mm", "M4", "gives totals as means (wrong figures, though P did rise more).", '"the totals are the means" (M4).'),
    ("Nothing can be said, as the readings vary", "M4", "does not use the means.", '"the numbers are all different" (M4).')],
   "the means are 12 mm and 7 mm, so P had the greater rise in this test; other uses need other tests.",
   "Work both means on the board. Ask: \"What did we measure? Does that tell us which paper is best for writing on?\" Then ask one similar question: 9, 11 and 10 mm against 5, 5 and 8 mm.",
   "Pre/post 3a ii works one mean and 3b and 3c test the “always best” claim. This asks for both means and rejects a single reading and a total (reviewer fix: the first draft repeated the “every use” option).",
   DATA),
 C(4, 'EXPLAIN', "After learners extract the GS14 counts and draft a comparison plan, during the Explain phase when they defend or revise the claim that less water alone caused the difference, before the Driving Question Board step.", DQB + " (what the plan would and would not establish)",
   "When two factors change together, the records cannot show which one caused the difference.",
   "M6", "puts a difference down to one factor when another also changed",
   "Tray A, watered daily by a window, lost 1 seedling. Tray B, watered weekly in the dark, lost 4. Is the cause known?",
   ("Water and light both differed; not known", "Two factors changed together, so the records cannot separate them."),
   [("Less water alone killed the seedlings in B", "M6", "misses the change in light.", '"it was the water" (M6).'),
    ("The darkness alone killed the seedlings in B", "M6", "misses the change in water.", '"it was the dark" (M6).'),
    ("Seedlings need water and light to grow well", "SF", "a true fact that does not answer the question.", '"plants need water" (SF).')],
   "both water and light changed, so the records cannot show which one caused the losses.",
   "List what differed between the trays. Ask: \"If two things changed, which one caused it? How could we change only one?\" Then ask one similar question: trays with different soil and different seeds.",
   "Pre/post 4a, 4b and 4c test confounds with bean plots (three factors). This uses two factors and seedling losses.",
   DATA),
 C(5, 'EXPLAIN', "After learners read both GS15 summaries and build their career charts, during the Explain phase when they explain how evidence and community benefit connect in each direction, before the Driving Question Board step.", DQB + " (training and reliable sources)",
   "Science careers use evidence for decisions that help a community; for example, weather records help farmers plan.",
   "M8", "does not link scientific evidence to a use in daily life",
   "How could a weather scientist’s evidence help a farming community?",
   ("Rain records and forecasts help plan planting", "Evidence (records, forecasts) informs a decision (when to plant)."),
   [("Farmers know the weather already, so it cannot", "M8", "sees no use for the evidence.", '"farmers already know" (M8).'),
    ("Weather science is used only at airports", "M8", "thinks the use is narrow.", '"forecasts are for planes" (M8).'),
    ("Forecasters are sure of jobs, so all gain", "M7", "reads a sure job into the career.", '"science jobs are guaranteed" (M7).')],
   "rainfall records and forecasts are evidence that can help farmers decide when to plant.",
   "Draw an arrow: evidence → decision → benefit. Ask: \"What is the evidence? Who decides what?\" Then ask one similar question about a health researcher’s data and a clinic.",
   "Pre/post 2a, 2b and 2c test what each source supports. This asks how the evidence helps a community.",
   "Do not rank careers or ask for personal choices aloud (Lesson 5)."),
 C(6, 'EXPLAIN', "After learners draft and critique the GS16 message, during the Explain phase when they compare a well-supported limited claim with an “always” claim, before the Driving Question Board step.", DQB + " (auditing the original question board)",
   "A defensible message links evidence to a use and states its limit; an “always” claim goes beyond the evidence.",
   "M5", "makes a claim that goes beyond the evidence",
   "Which poster line is the most defensible?",
   ("Our rain records guided garden watering this term", "It names the evidence and the use, and claims only this term, with no “every”."),
   [("Science makes every school garden grow well", "M5", "makes an “every” claim.", '"science always works" (M5).'),
    ("Science matters because it is in the examination", "M8", "gives no use outside school.", '"it is for exams" (M8).'),
    ("Our seedlings died, which proves water was the cause", "M3", "takes one possible cause as proven.", '"it proves the cause" (M3).')],
   "it names the evidence (rain records) and its use (watering), and claims only this term, with no “every” claim.",
   "Underline \"every\", \"proves\" and \"because it is in the examination\". Ask: \"What evidence backs this? Where does it stop?\" Then ask one similar question about a poster line on boiling water.",
   "Pre/post 1a iii and 3b test usefulness and the “always best” claim. This asks the learner to choose a message line, the Lesson 6 task.",
   "The poster is a class draft; nothing is shared outside the class without approval."),
]
none = {
 7: "Independent transfer task (the unit's summative task): individual work only; the task itself is the check.",
}
findings = [
 "6 CFUs for 7 lessons, one per 40-minute lesson (Lessons 1 to 6). Lesson 7 (independent task) has none.",
 coverage(cfus),
 "No CFU is in the Predict phase (P0 decision 2026-12-13): all 6 are in the Explain phase, after each lesson's Observe task.",
 "The only arithmetic (Lesson 3) is two means of three whole numbers, worked by hand; every record is supplied data.",
 "The unit's companion cards (GS11 to GS17) are not in generators/data; 'when' lines name them as the lesson does, but their contents were not checked.",
]
make(MOD, 'General Science', 'Introduction to General Science', PP, none, cfus, findings)
finish(MOD, UID)
