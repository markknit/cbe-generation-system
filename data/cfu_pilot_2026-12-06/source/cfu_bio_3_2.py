import sys, json; sys.path.insert(0, '/home/markk/ares/cbe-generation-system/data/cfu_pilot_2026-12-06/source')
from mkjson import make
H='/home/markk/ares/cbe-generation-system/data/cfu_pilot_2026-12-06/'
old = json.load(open('/tmp/claude-1001/s/533675135542/scratchpad/bio_3_2_old.json'))
def conv(c):
    return dict(n=c['lesson'], tag=c['phaseTag'], when=c['when'], next=c['nextActivity'], big=c['bigIdea'], code=c['code'], codeText=c['codeText'], q=c['question'], opts=c['options'], ans=c['answer'],
      correct=c['correctNote'], wrong=[(w['opt'], w['code'], w['text']) for w in c['wrong']], reasons=c['reasonLooks'], ifs=c['ifs'], pre=c['prepostCheck'], teacher=c['teacherCheck'])
base = {c['lesson']: conv(c) for c in old['cfus']}
CT = {2:"thinks diffusion is enough for a big body, or that transport carries only oxygen",3:"thinks every animal has blood like ours (also M1)",4:"mixes up single and double circulation",
 5:"thinks the frog heart separates blood completely, or that mixing does no harm",6:"gets the sides of the mammalian heart wrong",7:"gets the way the heart pumps wrong (sucks, all squeeze, order)",
 8:"gets lymph wrong (pumped by the heart, carried to a cut, a kind of blood)",9:"gets clotting and defence wrong (air, red or white cells make the plug)",10:"gets blood groups wrong (antigens and antibodies, Rhesus)"}
for k, v in CT.items(): base[k]['codeText'] = v
# L3: A option 'diffusion alone' coded M1 stays; fix prepost wording
base[3]['pre'] = "Pre/post item 2 (2a i, 2c B) is about whether haemolymph carries oxygen. This asks where the haemolymph flows after the heart, a different facet (open or closed system)."
base[7]['when'] = "After the cardiac cycle timeline is drawn in the Explain phase, before the SAN is introduced."
base[7]['next'] = "the SAN introduction"
base[7]['teacher'] = ""
base[7]['pre'] = "Pre/post item 4 (4a i, 4a iii, 4b) has True/False lines on the chambers relaxing and filling and on suction, and asks why blood goes forward. This asks for the order of events in one heartbeat."
base[4]['pre'] = "Pre/post item 2 (2a ii, 2b) gives the number of chambers and asks why the pressure is lower. This asks how often blood passes through the heart on one circuit."
base[8]['pre'] = "Pre/post item 5 (5a ii, 5a iii, 5b B) has True/False lines on lymph and a wrong option about lymph at a cut. This asks for the cause of swelling when a lymph vessel is blocked."
base[10]['pre'] = "Pre/post item 6 (6a to 6b) gives three learner claims and a results table. This asks directly what is on the cells and in the plasma for a named group, with no table."
extra = [
 dict(n=3, tag='OBSERVE', when="After the evidence table (colour of haemolymph recorded), before the whole-class discussion.", next="the whole-class discussion",
  big="Haemolymph is pale yellow-green and has no haemoglobin. It does not carry oxygen; the tracheae do that job.",
  code="M2", codeText="thinks an insect's haemolymph carries oxygen like human blood (also M1)",
  q="A grasshopper's haemolymph is pale yellow-green, not red like our blood. What does this suggest?",
  opts=["It has no haemoglobin, so it does not carry oxygen as our blood does.", "It carries oxygen like our blood; only the colour is different.", "It carries only oxygen, and the pale colour means very little is carried.", "The colour shows the insect is young; older insects have red haemolymph."],
  ans='A', correct="A. No haemoglobin, so the haemolymph does not carry oxygen; the tracheae do that job.",
  wrong=[('B','M2',"thinks insect blood carries oxygen like ours."),('C','M1',"thinks transport carries only oxygen."),('D','SF',"an idea unrelated to the colour evidence.")],
  reasons=["A reasoning: \"red colour comes from haemoglobin, and this has none.\"","B reasoning: \"all blood carries oxygen\" (M2).","C reasoning: \"transport is only for oxygen, so pale means little\" (M1).","D reasoning: a reason about age (SF)."],
  ifs=["About 8 in 10 show A with a haemoglobin reason: say the answer and reason in one sentence and move on.","Many choose B or C: 3-minute reteach. Point to the model annotation \"Does NOT carry oxygen; no haemoglobin\". Ask: \"What carries oxygen in a grasshopper? What does the haemolymph carry instead?\" Then ask one similar question about human blood."],
  pre="Pre/post item 2 (2a i) is a True/False line that haemolymph carries oxygen as human blood does. This uses a different clue (the pale colour and no haemoglobin) and asks what the colour suggests.",
  teacher="Confirm the lesson plan says the haemolymph has no haemoglobin (it does, in the model annotations)."),
 dict(n=6, tag='OBSERVE', when="After learners find the septum in Step 2 of the dissection, before they probe the valves.", next="probing the valves (Step 3)",
  big="The septum is a solid muscular wall between the left and right sides. It keeps oxygen-rich and oxygen-poor blood apart.",
  code="M4", codeText="thinks the septum lets blood mix, or that mixing does no harm (also M5)",
  q="In a dissected goat heart the septum is a thick wall of muscle. What does it do?",
  opts=["It keeps oxygen-rich blood on the left apart from oxygen-poor blood on the right.", "It has small holes so that blood can pass freely between the left and right sides.", "It lets the two sides share blood so that the body gets an even mix.", "It is thick so that it can trap blood inside the heart."],
  ans='A', correct="A. The septum is solid, so the two kinds of blood stay apart.",
  wrong=[('B','M4',"thinks the septum lets blood pass between the sides."),('C','M4',"thinks mixing does no harm."),('D','M5',"thinks the thick walls trap blood.")],
  reasons=["A reasoning: \"it is a solid wall, so left and right blood cannot meet.\"","B reasoning: \"it has holes\" (M4).","C reasoning: \"mixing is fine\" (M4).","D reasoning: \"thick walls hold the blood in\" (M5)."],
  ifs=["About 8 in 10 show A with a solid-wall reason: say the answer and reason in one sentence and move on.","Many choose B, C or D: 3-minute reteach. Hold up the heart or model and push a finger against the septum. Ask: \"Can blood pass through? What would happen to the body's oxygen if it could?\" Link to the frog's single ventricle in Lesson 5."],
  pre="Pre/post item 3 (3a i) is a True/False line that the septum lets blood pass freely. This asks what the septum does in a named dissection and gives no True/False statement.",
  teacher=""),
 dict(n=7, tag='OBSERVE', when="After learners draw their recovery curves, before the heart sounds simulation.", next="the heart sounds simulation (Activity 2)",
  big="After exercise the heart beats faster because the muscles need more oxygen. When the muscles need less, the heart slows back towards its resting rate.",
  code="M6", codeText="thinks a pounding heart after exercise is a tired heart, not a response to the muscles' need for oxygen",
  q="Njeri's pulse is 70 at rest, 130 just after star jumps and 80 after five minutes. Why does it fall back?",
  opts=["Her muscles need less oxygen now, so the heart slows down.", "Her heart is tired, so it slows down to rest.", "Her heart now sucks in less blood, so it beats slower.", "The air in the room is cooler, so her pulse drops."],
  ans='A', correct="A. The muscles need less oxygen, so the heart slows towards the resting rate.",
  wrong=[('B','M6',"thinks a pounding heart is a tired heart."),('C','M6',"thinks the heart sucks blood in."),('D','SF',"an idea unrelated to the pulse data.")],
  reasons=["A reasoning: \"after the exercise the muscles need less oxygen, so the heart does not need to beat as fast.\"","B reasoning: \"the heart was tired\" (M6).","C reasoning: \"suction rate\" (M6).","D reasoning: a reason about air temperature (SF)."],
  ifs=["About 8 in 10 show A with an oxygen-need reason: say the answer and reason in one sentence and move on.","Many choose B or C: 3-minute reteach. Ask learners to read their own pulse numbers: \"Which number is highest? When did the muscles need the most oxygen?\" Then ask one similar question about a learner climbing stairs."],
  pre="Pre/post item 4 (4a ii) is a True/False line that a heart pounds after a run because it is tired. This uses pulse numbers and asks why the rate falls back, not why it rises.",
  teacher=""),
 dict(n=9, tag='OBSERVE', when="After the immunity data cards (Card 1 on Amina's thorn), before the immunity explanation card.", next="the immunity explanation card (Explain Part 2)",
  big="Phagocytes are white blood cells that engulf and digest bacteria. Lymphocytes make antibodies. Platelets plug a cut.",
  code="M8", codeText="thinks phagocytes make antibodies, or that red or white cells make the plug",
  q="A thorn pricks Amina's finger and bacteria get in. What does a phagocyte do?",
  opts=["It engulfs and digests the bacteria.", "It makes antibodies that stick to the bacteria.", "It forms the plug that closes the cut.", "It carries lymph to the cut to heal it."],
  ans='A', correct="A. Phagocytes engulf and digest bacteria.",
  wrong=[('B','M8',"thinks phagocytes make antibodies."),('C','M8',"thinks white cells make the plug."),('D','M7',"thinks lymph is carried to a cut.")],
  reasons=["A reasoning: \"phagocytes arrive and engulf the bacteria, as in the card.\"","B reasoning: \"white cells make antibodies\" (M8).","C reasoning: \"white cells make the scab\" (M8).","D reasoning: \"lymph goes to the cut\" (M7)."],
  ifs=["About 8 in 10 show A with an engulfing reason: say the answer and reason in one sentence and move on.","Many choose B, C or D: 3-minute reteach. Re-read Card 1 and Card 2 aloud. Ask: \"Which cells arrived in minutes and engulfed the bacteria? Which cells made antibodies three weeks later?\""],
  pre="Pre/post item 5 (5a iv) is a True/False line that phagocytes make antibodies. This asks what a phagocyte does in Amina's thorn case; it does not ask who makes antibodies.",
  teacher="Immunity is thin in v2 (one line); teachers decide whether this second Lesson 9 CFU is worth the time."),
]
cfus = [base[2], base[3], extra[0], base[4], base[5], extra[1], base[6], base[7], extra[2], base[8], base[9], extra[3], base[10]]
# keep lesson order; within a lesson, order by when it appears
order = {2:0}
cfus.sort(key=lambda c: c['n'])
# lesson 6: septum (step 2) before circuit summary; lesson 7: pulse (observe) before cycle order (explain); lesson 3: base (after dissection) then colour -- put colour first? both at Observe: colour recorded during the dissection
def key(c):
    if c['n']==6: return (6, 0 if 'septum' in c['q'] else 1)
    if c['n']==7: return (7, 0 if 'pulse' in c['q'] else 1)
    if c['n']==3: return (3, 0 if 'pale' in c['q'] else 1)
    return (c['n'], 0)
cfus.sort(key=key)
none = {1:"Launch: predictions and the first explanation are the check; no big idea is finished.",
 11:"The comparative table is collected and no new big idea is introduced; it is the check (v2 tests the comparison in Q2 as a whole).",
 12:"Final model presentations and the gallery walk are the check; capstone with no line of its own."}
find = [
 "Codes with no CFU: none. Every v2 code M1 to M9 tied to a lesson has a CFU in that lesson (M1: L2, L3; M2: L3 x2; M3: L4; M4: L5, L6; M5: L6; M6: L7 x2; M7: L8; M8: L9 x2; M9: L10).",
 "Thirteen CFUs for 12 lessons (nine lessons have one or two): higher than other units because v2 codes each lesson. Teachers may prefer fewer; the second CFUs in L3, L6, L7 and L9 are the first to drop.",
 "v2 Lesson 1 (M6: a fit runner's heart rate stays high for longer, 1a ii) sits in a launch lesson with no CFU. The recovery idea is taught in Lesson 7 (pulse recovery curve), so the Lesson 7 pulse CFU carries M6 for the exercise idea. The lesson plan says Kipchoge recovers faster than we do; the 1a ii line in v2 says the opposite is wrong (a fit runner's recovery is faster, so 'stays high for longer' is False).",
 "v2 unclear point: M1 mixes three different ideas (diffusion enough, surface larger, only oxygen) in one code, and M6 mixes five. A class tally on M6 cannot say which idea (suction, together, tired heart, sounds, recovery) is the problem.",
 "Lesson 7 'when' corrected: in the lesson plan the heart sounds simulation (Observe) comes before the cardiac cycle timeline (Explain), so the order-of-events CFU now follows the timeline, and the pulse CFU follows the recovery curves.",
 "L3 correct answers rely on the lesson plan statement that haemolymph does not carry oxygen (tracheae do); this matches v2 2a i (False).",
]
make('bio_3_2', 'Biology', 'Animal Transport', 'Biology_Animal_Transport_v2', none, cfus, find)
f=H+'substrands/bio_3_2.json'; j=json.load(open(f)); j['status']='DRAFT_V2'; json.dump(j,open(f,'w'),indent=1,ensure_ascii=False)
