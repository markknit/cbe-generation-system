> SUPERSEDED 2026-12-06: kept only because coordination issue 22 links here. Current source: substrands/bio_3_1.json; readable copies: outputs/Biology_Animal_Nutrition_CFUs.docx and .pptx.

# CFU pilot: Biology 3.1 Animal Nutrition, Lesson 3 (draft, 2026-12-06)

Status: DRAFT for Mark. Not in the lesson data (the contract has no CFU field yet). Source of the format: `Lesson_Sequence_Package_Guide_for_Mark.docx` (4 Dec 2026) and `SeaVuria_CFU_TwoPart_Mockup_v3.pptx`.

## Finding 1: the mockup question repeats a pre/post item
The mockup asks why a butterfly cannot chew a leaf (options: too small / tube for liquid / prefers nectar / weak jaws).
Pre/post Question 3b in `Biology_Animal_Nutrition_v1` asks the same thing (options: too small and weak / coiled tube for sucking liquid / same as grasshopper / only eats bright colours). Same idea, same context, same correct answer, same distractors (M1, M2, M4).
Build manual rule 7 forbids this. The mockup is a layout example only; its question must not be used in a deck.
Mockup option C ("prefers nectar because it tastes sweeter") matches no pre/post code (M1-M8, SF). A new code would be needed, or the option reworded.

## Finding 2: the code format differs
Our sets use M1-M8 and SF (per unit). The guide's example uses MC1 and MB7. Proposal: keep our unit codes, and quote them as `Animal Nutrition M3` where a deck covers more than one unit.

## Draft CFU for Lesson 3 (80 minutes; one big idea completed; one CFU)

| Field | Content |
|---|---|
| Label | CHECK FOR UNDERSTANDING |
| When | After Explain Phase Part A (the straw stylet model) and its group demonstration, before the Driving Question Board notes. |
| Big idea checked | A piercing-sucking mouthpart is a thin stylet that slides through the surface into the sap or blood. It does not chew, so it leaves no holes. |
| Misconception targeted | Unit M3: thinks piercing-sucking insects chew or tear the plant, so the damage must show. (Distractors also touch M1 and M2.) |
| Question | Mukami sprays poison on her bean leaves. Chewing grasshoppers die, but aphids on the stems keep feeding. Why? |
| A | Aphids are too small for the poison to harm them. |
| B | Aphids chew tiny pieces from the stem, too small for the poison to reach. |
| C | Aphids push a stylet through the surface into the sap, so they do not eat the surface. |
| D | Aphids have the same mouthparts as grasshoppers, so the poison should work on them. |
| Answer | C |
| What each wrong answer means | A: M1 (size, not structure). B: M3 (thinks aphids chew). D: M2 (all insects feed the same way). |
| Reasoning prompt | I chose ___ because ___. |
| If many miss it | Return to the straw model. Push the stylet into the foam and ask: "Did the surface tear? What did the stylet reach?" Then ask one similar question about a mosquito and human skin before moving on. |

Why this is not a pre/post repeat: pre/post 2b/2c ask why the maize wilts with no holes. This asks a new situation (a surface poison) that uses the same idea, so a learner who memorised the pre/post answer gains nothing.
Vocabulary check: stylet, mandible, aphid, grasshopper are all taught in Lessons 2-3. "Poison" is plain English. Kenyan context (beans, farm).
Needs a teacher check: the claim that a surface poison reaches chewing insects but not aphids is true in general, but a science teacher should confirm it suits Grade 10.

## Proposed lesson-data field (for the proposal issue)
Optional, per lesson, array of 0-2 objects (not part of the strict contract until agreed):
```
checksForUnderstanding: [{
  afterPhase: "Explain Phase", afterStep: "text",
  bigIdea: "...", misconceptionCode: "M3", misconceptionText: "...",
  question: "...", options: {A:"",B:"",C:"",D:""}, answer: "C",
  wrongAnswerCodes: {A:"M1",B:"M3",D:"M2"},
  reasoningPrompt: "I chose ___ because ___.",
  ifManyMiss: "..."
}]
```
Schema change needs: CONTRACT_CHANGELOG entry, schema version bump (1.3.0, optional field), validator support, PARTNER notice, and P2/P3 acknowledgement.
