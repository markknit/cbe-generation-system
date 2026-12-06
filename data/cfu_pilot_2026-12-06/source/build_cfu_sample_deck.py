"""Build a sample deck of the Biology 3.1 draft CFUs on the approved two-part template (SeaVuria_CFU_TwoPart_Mockup_v3.pptx).
Text only is changed; layout, banner, timers and routine steps are copied from the template. DRAFT SAMPLE, not for teachers' decks."""
import sys, copy
sys.path.insert(0, '/tmp/claude-1001/s/533675135542/scratchpad/pylib')
from pptx import Presentation
from pptx.util import Pt, Emu
from pptx.dml.color import RGBColor

ROOT = '/home/markk/ares/cbe-generation-system/'
TEMPLATE = ROOT + 'SeaVuria_CFU_TwoPart_Mockup_v3.pptx'
OUT = ROOT + 'data/cfu_pilot_2026-12-06/Biology_3_1_CFU_Sample_Slides.pptx'

CFUS = [
 dict(lesson='L2', tag='OBSERVE', nxt='the written explanation (Explain phase)',
  q='An insect has hard, toothed mandibles that move sideways. Which food can it handle best?',
  opts=['Only liquid nectar, because all insect mouthparts are tubes.',
        'Solid plant tissue such as leaves.',
        'Any food, including blood through skin, because any mouthpart can do any job.',
        'Only food smaller than itself, because size decides what it can eat.'], ans='B',
  big='Hard, toothed mandibles that move sideways cut and grind solid food. The structure shows what the insect can eat.',
  correct='B. Toothed mandibles cut and grind, so they suit solid plant tissue.',
  wrong=['A: Targets M2: thinks all insect mouthparts are tubes.','C: Targets M2: thinks any mouthpart can do any job.','D: Targets M1: size, not structure, decides what an insect can eat.'],
  reasons=['B reasoning: "the mandibles are toothed and hard, so they cut and grind solid food."','A reasoning: "insects only drink" (M2).','C reasoning: "all insects can eat everything" (M2).','D reasoning: "it can only eat small things" (M1).'],
  ifs=['About 8 in 10 show B with a structure reason: say "B: the mandibles fit solid food" and move on.','Many choose A or C: 3-minute reteach. Put the labelled mandible diagram next to a drinking straw. Ask: "Which could cut a leaf? Which could only draw up liquid?" Then ask one similar question about a termite and a wooden post.','Many choose D: ask "Could a big insect with a tube for a mouthpart cut a leaf?"']),
 dict(lesson='L3', tag='EXPLAIN', nxt='the Driving Question Board notes',
  q="Mukami sprays poison on her bean leaves. Chewing grasshoppers die, but aphids on the stems keep feeding. Why?",
  opts=['Aphids are too small for the poison to harm them.','Aphids chew tiny pieces from the stem, too small for the poison to reach.','Aphids push a stylet through the surface into the sap, so they do not eat the surface.','Aphids have the same mouthparts as grasshoppers, so the poison should work on them.'], ans='C',
  big='A piercing-sucking mouthpart is a thin stylet that slides through the surface into sap or blood. It does not chew, so it leaves no holes.',
  correct='C. The stylet goes through the surface into the sap; the surface is not eaten.',
  wrong=['A: Targets M1: size, not structure.','B: Targets M3: thinks aphids chew.','D: Targets M2: thinks all insects feed the same way.'],
  reasons=['C reasoning: "the stylet slides in under the surface and takes sap."','A reasoning: "they are tiny" (M1).','B reasoning: "they chew, just very small pieces" (M3).','D reasoning: "all insects have the same mouthparts" (M2).'],
  ifs=['About 8 in 10 show C with a stylet reason: say "C: the stylet reaches the sap under the surface" and move on.','Many choose B or D: 3-minute reteach. Push the straw stylet model into the foam. Ask: "Did the surface tear? What did the stylet reach?" Then ask one similar question about a mosquito and human skin.']),
 dict(lesson='L4', tag='OBSERVE', nxt='the CER statements (Explain phase)',
  q='A pied crow (straight beak, slight hook) eats grain, insects and scraps. Why can it eat such different foods?',
  opts=['It is bigger than a fish eagle, so it can eat anything.','Its straight beak with a slight hook can pick up, grip and pull apart small foods.','Beak shape does not matter, so any bird can eat these foods.','Its long, thin beak can reach deep inside flowers for nectar.'], ans='B',
  big='Beak features (hook, sharp edge, wide gape) match what the bird handles. A straight, general-purpose beak handles many small foods but is not best at any one.',
  correct='B. A straight beak with a slight hook can pick, grip and pull apart small foods.',
  wrong=['A: Targets M1: size decides what a bird can eat.','C: Targets M6: beak shape does not matter.','D: Targets M7: mixes up which beak suits which food.'],
  reasons=['B reasoning: "the beak shape fits small foods it can pick up and grip."','A reasoning: "it is big" (M1).','C reasoning: "any bird can eat anything" (M6).','D reasoning: "it has a probing beak" (M7).'],
  ifs=['About 8 in 10 show B with a shape reason: say "B: the beak fits small foods" and move on.','Many choose A, C or D: 3-minute reteach. Show the four beak diagrams again. Ask learners to point to the feature that grips and the feature that tears, then say which the crow has.']),
 dict(lesson='L5', tag='EXPLAIN', nxt='the CER writing',
  q="Pollution damages a flamingo's lamellae so they are far apart. What happens when it sweeps its beak through water?",
  opts=['It will catch fish instead.','Nothing will change, because the beak works without special structures.','Tiny food will pass through, so it will trap less.','It will pierce the algae with the sharp tip of its beak.'], ans='C',
  big='A flamingo sweeps its beak through water and the lamellae trap tiny food. The lamellae are the structure that does the job.',
  correct='C. Lamellae far apart let tiny food pass through, so less is trapped.',
  wrong=['A: Targets M8: thinks a flamingo catches fish.','B: Targets M8: thinks no special structure is needed.','D: Targets M7: mixes up which beak suits which food.'],
  reasons=['C reasoning: "the lamellae work like a sieve; wide gaps let food through."','A reasoning: "flamingos eat fish" (M8).','B reasoning: "the beak just works" (M8).','D reasoning: "the tip pierces food" (M7).'],
  ifs=['About 8 in 10 show C with a sieve reason: say "C: the lamellae sieve the food" and move on.','Many choose A, B or D: 3-minute reteach. Use a tea strainer and a cup of water with sand. Spread the wires apart and ask what stays in the strainer. Link to the lamellae.']),
 dict(lesson='L7', tag='EXPLAIN', nxt='the ugali observation (Part B)',
  q='A goat eats only grass and leaves. Which teeth would you expect it to have?',
  opts=['Long pointed canines and sharp carnassials, like a lion.','Flat, ridged molars for grinding, and a hard pad at the front.','The same mixed set as a human, because all mammals have the same teeth.','No special teeth, because the size of the animal decides what it can eat.'], ans='B',
  big='The four tooth types have different jobs, and an animal\'s set of teeth matches its diet (lion: meat; cow: grass; human: mixed).',
  correct='B. Flat, ridged molars grind grass; the hard pad helps grip it.',
  wrong=['A: Targets M9 (proposed, not yet in the pre/post set): mixes up tooth type and food.','C: Targets M9 (proposed): thinks all mammals have the same teeth.','D: Targets M1: size decides what an animal can eat.'],
  reasons=['B reasoning: "the cow eats grass and has flat molars; grass needs grinding."','A reasoning: "pointed teeth for any food" (M9).','C reasoning: "all mammals have the same teeth" (M9).','D reasoning: "it is small" (M1).'],
  ifs=['About 8 in 10 show B with a grinding reason: say "B: flat molars grind grass" and move on to the ugali.','Many choose A, C or D: 3-minute reteach. Show the lion, cow and human tooth tables. Ask learners to find the tooth type a goat needs to grind grass, and which animal in the table has it.']),
]

prs = Presentation(TEMPLATE)
src1, src2 = prs.slides[0], prs.slides[1]

def clone(src):
    s = prs.slides.add_slide(prs.slide_layouts[0])
    for sh in list(s.shapes): sh._element.getparent().remove(sh._element)
    for el in src.shapes._spTree:
        if el.tag.endswith('}nvGrpSpPr') or el.tag.endswith('}grpSpPr'): continue
        new = copy.deepcopy(el); s.shapes._spTree.append(new)
    for rel in src.part.rels.values():
        if 'image' in rel.reltype:
            nrid = s.part.relate_to(rel.target_part, rel.reltype)
            for blip in s.shapes._spTree.iter('{http://schemas.openxmlformats.org/drawingml/2006/main}blip'):
                if blip.get('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}embed') == rel.rId:
                    blip.set('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}embed', nrid)
    bg = src._element.cSld.find('{http://schemas.openxmlformats.org/presentationml/2006/main}bg')
    if bg is not None: s._element.cSld.insert(0, copy.deepcopy(bg))
    return s

def settext(slide, name, text):
    for sh in slide.shapes:
        if sh.name == name:
            sh.text_frame.paragraphs[0].runs[0].text = text
            for r in sh.text_frame.paragraphs[0].runs[1:]: r.text = ''
            return
    raise KeyError(name)

def footer(c): return f'© 2026 SeaVuria and ARES Education · CC BY-NC 4.0 · Biology G10 · Animal Nutrition · DRAFT SAMPLE {c["lesson"]}'

for c in CFUS:
    a = clone(src1); b = clone(src2)
    settext(a, 'Text 2', c['tag']); settext(a, 'Text 5', c['q'])
    settext(a, 'Text 8', f'PART 1 OF 2: ANSWER  ·  Draft question – Grade 10 Biology, Animal Nutrition, {c["lesson"]}')
    for n, o in zip(('Text 12', 'Text 16', 'Text 20', 'Text 24'), c['opts']): settext(a, n, o)
    settext(a, 'Text 26', footer(c))
    settext(b, 'Text 2', c['tag']); settext(b, 'Text 7', c['q']); settext(b, 'Text 29', footer(c))
    notes_a = ('TIME: 2 minutes\n\nBIG IDEA BEING CHECKED: ' + c['big'] + '\n\nDO\n'
      '• Show the slide. Give 30 seconds of silent thinking.\n• Say "show me." Every student holds up a letter card (A–D) or 1–4 fingers at the same time.\n• Scan the room and roughly count each answer.\n\n'
      'LOOK FOR\n• Correct answer: ' + c['correct'] + '\n\nWHAT EACH WRONG ANSWER MEANS\n' + '\n'.join('• ' + w for w in c['wrong']) +
      '\n\nNEXT\n• Do NOT say the answer yet. Go straight to the next slide (Part 2: Why did you choose that?).')
    notes_b = ('TIME: 3 minutes (follows straight on from Part 1)\n\nPURPOSE\n• Part 1 showed WHAT students think. Part 2 shows WHY. A right letter can be a lucky guess; the reasons tell you what to reteach.\n\n'
      'DO\n• Keep the answer secret.\n• 1 minute: partners use the sentence frame "I chose __ because __."\n• 1 minute: ask ONE student from each answer group to read their sentence. Start with the wrong-answer groups.\n• 30 seconds: "If you changed your mind, show me your new answer." Everyone shows again at once.\n\n'
      'LOOK FOR\n' + '\n'.join('• ' + r for r in c['reasons']) + '\n• A student who chose the right letter but gives a size, taste or guess reason counts as NOT YET.\n\n'
      'IF… (after the second show)\n' + '\n'.join('• ' + i for i in c['ifs']) + '\n• Then continue with ' + c['nxt'] + '.')
    a.notes_slide.notes_text_frame.text = notes_a; b.notes_slide.notes_text_frame.text = notes_b

# remove the two original template slides
lst = prs.slides._sldIdLst
for sid in list(lst)[:2]:
    prs.part.drop_rel(sid.rId); lst.remove(sid)
prs.save(OUT); print('saved', OUT, len(prs.slides))
