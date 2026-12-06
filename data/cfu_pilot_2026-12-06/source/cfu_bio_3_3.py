"""bio_3_3 CFUs redrafted from the v2 pre/post set (v2 codes M1-M9, SF, calc). Run: python3 -I source/cfu_bio_3_3.py"""
import sys; sys.path.insert(0, '/home/markk/ares/cbe-generation-system/data/cfu_pilot_2026-12-06/source')
from mkjson import make
P = 'Biology_Animal_Gaseous_Exchange_and_Respiration_v2'
def ifs(many, reteach):
    return ["About 8 in 10 show %s with a reason: say the answer and reason in one sentence, then move on." % many[0],
            "Many choose %s: 3-minute reteach. %s" % (many[1], reteach)]
none = {
 1: 'Launch: predictions and the observed changes are the check; no big idea is finished. (The v2 code M9, why breathing and pulse rise in exercise, is checked later in Lesson 5, once the oxygen journey is taught.)',
 10: 'The v2 codes tied to this lesson in the build log are covered elsewhere: energy requirement (M8) is taught in Lesson 8 and checked there. The substrate, oxygen availability and surface area factors have no v2 code or line.',
 11: 'Project models and peer observation are the check.',
 12: 'The Final Explanation is collected; it is the check.'}
c = []
c.append(dict(n=2, tag='OBSERVE', when='After the four-station rotation and comparison tables, before the one-sentence summary of shared features.', next='the one-sentence summary',
 big='A good respiratory surface is thin, moist, large and well supplied with blood or air.', code='M1', codeText='thinks a thick, dry or small surface is as good as a thin, moist, large one, or that the surface pumps oxygen',
 q='An earthworm breathes through its skin. Why must its skin stay thin and moist?',
 opts=['A thick, dry skin would hold more oxygen in.', 'Gases dissolve in the moisture and cross a thin layer quickly.', 'Moist skin pumps oxygen into the worm.', 'Any kind of skin would work equally well.'], ans='B',
 correct='B. Oxygen dissolves in the moisture and diffuses quickly across a thin layer.',
 wrong=[('A', 'M1', 'thinks a thick or dry surface holds oxygen in.'), ('C', 'M1', 'thinks the respiratory surface pumps oxygen.'), ('D', 'M1', 'thinks any surface is as good.')],
 reasons=['B reasoning: "gas dissolves in water and diffuses best across a thin layer."', 'A reasoning: "thick keeps the oxygen" (M1).', 'C reasoning: "the skin pumps" (M1).', 'D reasoning: "skin is skin" (M1).'],
 ifs=ifs(('B', 'A, C or D'), 'Compare a wet and a dry paper towel with a drop of food colour: ask which spreads faster, and why a thin wet layer helps gases. Then ask one similar question about a frog.'),
 pre='Differs from v2 item 1 (tilapia gills; 1a i and ii true/false on plates and thick dry surfaces; 1b and 1c on why gills have many thin plates): this uses a different animal (earthworm skin) and asks why the skin must be thin and moist.',
 teacher='Check the earthworm is among the examples taught at the stations (it is Station A).'))
c.append(dict(n=3, tag='OBSERVE', when='After the three observation stations, before the Structure-Adaptation-Function anchor chart.', next='the Structure, Adaptation, Function anchor chart',
 big='Tracheae, like gills and lungs, are exchange surfaces: air tubes carry air to near the cells, and gases cross by diffusion. Nothing is stored or pumped.', code='M1', codeText='gives the respiratory organ the wrong job or features (mouth, gills, stored oxygen, thick dry cover)',
 q='Air enters a grasshopper through small holes in its body. How does oxygen reach its muscles?',
 opts=['Fine air tubes carry the air to near the muscle cells.', 'It breathes through gills, like a fish.', 'Small lungs inside store the oxygen until it is needed.', 'Its thick, dry outer cover lets oxygen pass in everywhere.'], ans='A',
 correct='A. Air tubes (tracheae) carry air close to the cells, and oxygen diffuses in.',
 wrong=[('B', 'M1', 'gives the insect the wrong organ (gills).'), ('C', 'M1', 'thinks the organ stores oxygen.'), ('D', 'M1', 'thinks a thick, dry cover is as good as a thin, moist surface.')],
 reasons=['A reasoning: "the tubes reach the cells, so the oxygen only has a short way to diffuse."', 'B reasoning: "insects use gills" (M1).', 'C reasoning: "the body keeps a store of oxygen" (M1).', 'D reasoning: "any cover will let the air through" (M1).'],
 ifs=ifs(('A', 'B, C or D'), 'Hold up the tracheal system diagram. Ask: "Where does the air enter? Where does it go? How close do the tubes get to the cells?" Then ask one similar question about a mosquito larva at the water surface.'),
 pre='Differs from v2 item 1 (a fish, its gills, and 1a iii that an insect breathes through its mouth with blood carrying the air): this asks how air reaches a grasshopper\'s cells through tubes, with no gill, mouth or blood-carrying-air option.'))
c.append(dict(n=4, tag='OBSERVE', when='After the diaphragm animation, before the bell-jar model is built.', next='the bell-jar model',
 big='Breathing out: the diaphragm relaxes and domes up, the ribs move down and in, the chest volume falls, pressure rises and air moves out from high to low pressure.', code='M2', codeText='gets the breathing movements, or the pressure and volume link, wrong',
 q='The diaphragm relaxes and returns to a dome shape. What happens next?',
 opts=['The chest gets smaller, pressure rises and air moves out.', 'The chest gets bigger, so air is pushed out.', 'Air moves from low to high pressure, so it goes out.', 'The lungs squeeze themselves; the diaphragm plays no part.'], ans='A',
 correct='A. A smaller chest raises the pressure, and air moves out to lower pressure.',
 wrong=[('B', 'M2', 'links a bigger chest to higher pressure and air going out.'), ('C', 'M2', 'thinks air moves from low to high pressure.'), ('D', 'M2', 'thinks the lungs move air by themselves.')],
 reasons=['A reasoning: "smaller chest, higher pressure, air goes out to the lower pressure."', 'B reasoning: "a bigger chest pushes air out" (M2).', 'C reasoning: "air goes to the higher pressure" (M2).', 'D reasoning: "the lungs squeeze" (M2).'],
 ifs=ifs(('A', 'B, C or D'), 'Squeeze an empty plastic bottle with a small hole: air goes out because the volume gets smaller. Ask: "Where is the pressure higher?" Then ask one similar question about breathing in.'),
 pre='Differs from v2 item 2 (2a lines and 2b/2c on a slow deep breath IN at Iten): this asks about breathing OUT, as the diaphragm relaxes.'))
c.append(dict(n=5, tag='OBSERVE', when='After the reading on alveoli and gas transport, before the Oxygen Journey flow diagram.', next='the Oxygen Journey flow diagram',
 big='Gases move by diffusion from where they are more concentrated to where they are less concentrated. Nothing pumps them across.', code='M3', codeText='thinks gas is pumped or pushed, or moves from less to more, or that red blood cells play no part',
 q='Why does carbon dioxide move from the blood into the alveoli?',
 opts=['It moves from the air with less to the blood with more.', 'Red blood cells pump it into the alveoli.', 'The blood has more carbon dioxide than the air in the alveoli, so it diffuses.', 'Breathing out pushes it across the wall.'], ans='C',
 correct='C. Carbon dioxide diffuses from the higher concentration in the blood to the lower in the alveoli.',
 wrong=[('A', 'M3', 'reverses the direction of diffusion.'), ('B', 'M3', 'thinks red cells pump gases.'), ('D', 'M3', 'thinks gas is pushed across.')],
 reasons=['C reasoning: "diffusion goes from high to low concentration, and the blood has more CO2."', 'A reasoning: "gas goes to where it is crowded" (M3).', 'B reasoning: "red cells pump it" (M3).', 'D reasoning: "breathing out pushes it" (M3).'],
 ifs=ifs(('C', 'A, B or D'), 'Open a bottle of perfume at the front: ask learners to raise a hand when they smell it. Ask: "Who pushed it? Where was it more concentrated?" Then ask one similar question about oxygen into the blood.'),
 pre='Differs from v2 item 3 (oxygen from the alveolus to the blood and a runner\'s muscle cell; 3a i is oxygen going blood to air): this asks about carbon dioxide leaving the blood into the alveoli.'))
c.append(dict(n=5, tag='EXPLAIN', when='After the Molecule Narration and the Driving Question Board question "why does the heart beat faster?", before learners update their models.', next='the model update',
 big='Working muscle cells need more oxygen to release energy, so the heart pumps blood faster to bring it. Breathing and pulse rise to supply oxygen, not to cool the body.', code='M9', codeText='gives the wrong reason why breathing and pulse rise in exercise (to cool the body, or lungs short of air)',
 q='Achieng\'s pulse rose from 74 to 128 after step-ups. Why does her heart beat faster?',
 opts=['To cool her body down after the exercise.', 'Her muscles need more oxygen, so the heart pumps blood faster.', 'Her lungs are short of air, so the heart beats to help them.', 'Each beat pushes oxygen through the wall of her muscle cells.'], ans='B',
 correct='B. Working muscles need more oxygen to release energy, and the heart pumps oxygen-carrying blood faster.',
 wrong=[('A', 'M9', 'thinks the pulse rises to cool the body.'), ('C', 'M9', 'thinks the pulse rises because the lungs are short of air.'), ('D', 'M3', 'thinks the heartbeat pushes oxygen into the cells.')],
 reasons=['B reasoning: "muscles use more oxygen, and the blood carries it to them."', 'A reasoning: "the body is hot, so it cools down" (M9).', 'C reasoning: "the lungs need help" (M9).', 'D reasoning: "the heart pushes the oxygen in" (M3).'],
 ifs=ifs(('B', 'A, C or D'), 'Return to the Oxygen Journey diagram. Ask: "What does the blood carry to the muscle? What does the muscle do with it?" Then ask one similar question about why her breathing rate doubled.'),
 pre='Differs from v2 line 4a iii (a general true/false statement about a runner\'s breathing and pulse) and 6b C (Odhiambo at Nyando): this uses the class step-up data (Achieng, 74 to 128) and names the heart and blood as the oxygen carrier.',
 teacher='M9 is tied to Lessons 1 and 12 in the v2 build log; Lesson 1 is a launch and Lesson 12 a capstone, so this is the first point where the heart is taught as the oxygen transport. Is that the right place?'))
c.append(dict(n=6, tag='OBSERVE', when='After the worksheet about Mwangi and the ugali breakfast, before the claim-evidence-reasoning writing.', next='the claim-evidence-reasoning writing',
 big='Energy is released from glucose in the cells; oxygen is needed to break the glucose down but is not itself the energy.', code='M4', codeText='thinks oxygen is itself the energy or the fuel, or that energy comes straight from breathing',
 q='Mwangi ate ugali at 5 a.m. and is now digging. Where does the energy in his muscles come from?',
 opts=['From the oxygen he breathes in, which is the energy itself.', 'From the glucose in the ugali, broken down with oxygen in the cells.', 'From his breathing movements, which make energy directly.', 'From the cool morning air at Nakuru, which gives energy without food.'], ans='B',
 correct='B. Energy is released from glucose; oxygen helps break it down.',
 wrong=[('A', 'M4', 'thinks oxygen is the energy or fuel.'), ('C', 'M4', 'thinks energy comes straight from breathing.'), ('D', 'SF', 'an everyday idea unrelated to respiration.')],
 reasons=['B reasoning: "glucose is the fuel; oxygen lets it be broken down completely."', 'A reasoning: "oxygen is the energy" (M4).', 'C reasoning: "breathing makes the energy" (M4).', 'D reasoning: a reason unrelated to respiration (SF).'],
 ifs=ifs(('B', 'A, C or D'), 'Show the equation: glucose + oxygen gives carbon dioxide + water + energy. Ask: "Which one is the fuel? What does oxygen do?" Use a fire: wood is the fuel, air lets it burn. Then ask one similar question.'),
 pre='Differs from v2 item 3 (3b/3c C: oxygen as the fuel muscle cells burn), 4b D and 6b B (oxygen is energy): this uses Mwangi after an ugali breakfast and asks for the source of the energy, not why breathing is hard or why oxygen use differs.'))
c.append(dict(n=7, tag='OBSERVE', when='After the yeast balloon practical and class discussion, before the side-by-side comparison table.', next='the side-by-side comparison table',
 big='Anaerobic respiration releases much less energy than aerobic respiration, so it cannot sustain effort for long. It makes lactic acid in muscles, not ethanol.', code='M5', codeText='gets anaerobic respiration wrong: ethanol in muscles, no energy without oxygen, or as much energy as aerobic',
 q='A sprinter\'s muscles respire anaerobically for 10 seconds. Why can she not keep this up for an hour?',
 opts=['Muscles cannot release any energy without oxygen.', 'It releases more energy, so the glucose runs out quickly.', 'It makes ethanol, which poisons the muscles.', 'It releases much less energy from each glucose, and lactic acid builds up.'], ans='D',
 correct='D. Anaerobic respiration releases little energy from each glucose and makes lactic acid.',
 wrong=[('A', 'M5', 'thinks no energy is released without oxygen.'), ('B', 'M5', 'thinks anaerobic respiration releases more energy.'), ('C', 'M5', 'thinks muscles make ethanol.')],
 reasons=['D reasoning: "little energy per glucose, and lactic acid collects."', 'A reasoning: "no oxygen, no energy" (M5).', 'B reasoning: "it uses up glucose faster because it gives more" (M5).', 'C reasoning: "ethanol poisons" (M5).'],
 ifs=ifs(('D', 'A, B or C'), 'Show the yeast balloon: anaerobic gave a little gas and a little heat. Compare the two equations side by side: ask which releases more energy. Then ask one similar question about a long walk.'),
 pre='Differs from v2 item 4 (the 800 m runner at Iten; 4a ii ethanol, 4b why she keeps breathing hard, 4c why muscles respire without oxygen): this asks why a sprint cannot be kept up for an hour (energy yield), in a different setting.'))
c.append(dict(n=8, tag='OBSERVE', when='After the structured reading on measuring the body\'s fuel, before the four calculation problems.', next='the four calculation problems',
 big='RQ = carbon dioxide produced divided by oxygen used. RQ shows which fuel is being used, not how much energy.', code='M6', codeText='thinks RQ shows how much energy is used (calculation slips are coded calc)',
 q='A patient uses 400 mL of oxygen and makes 320 mL of carbon dioxide in a minute. Which statement is correct?',
 opts=['RQ = 400 − 320 = 80; it shows which fuel is being used.', 'RQ = 400 ÷ 320 = 1.25; it shows which fuel is being used.', 'RQ = 320 ÷ 400 = 0.8; it shows which fuel is being used.', 'RQ = 320 ÷ 400 = 0.8; it shows how much energy she uses.'], ans='C',
 correct='C. RQ = 320 ÷ 400 = 0.8, and it shows which fuel is being used.',
 wrong=[('A', 'calc', 'subtracts instead of dividing.'), ('B', 'calc', 'turns the ratio upside down.'), ('D', 'M6', 'thinks RQ shows how much energy is used.')],
 reasons=['C reasoning: "CO2 divided by O2: 320 over 400, and RQ points to the fuel."', 'A reasoning: "400 minus 320" (calc).', 'B reasoning: "oxygen over carbon dioxide" (calc).', 'D reasoning: "RQ is a measure of energy" (M6).'],
 ifs=ifs(('C', 'A, B or D'), 'Write "RQ = CO2 out ÷ O2 in" on the board and read it together. Work one example with small numbers (CO2 100, O2 100). Say: "RQ tells us the fuel, like a fuel gauge for type, not for amount." Then ask one similar question with new numbers.'),
 pre='Differs from v2 item 5 (5a: 300 mL oxygen, RQ of a fasting patient with options 0.7, 1.4, 90, 510; 5b: which fuel): this uses 400 mL and 320 mL and asks which statement about the calculation and meaning is correct.',
 teacher='M6 also covers matching fuels to RQ values; this CFU checks only the energy idea. Fuel matching is practised in the four problems that follow.'))
c.append(dict(n=8, tag='EXPLAIN', when='After the energy-requirement profile cards, before the Nairobi Marathon discussion.', next='the Nairobi Marathon discussion',
 big='A person\'s energy requirement depends on age, activity, body size and physiological state together, not on one factor, and not on the food eaten.', code='M8', codeText='thinks energy requirement depends on one thing only, or is the same for people who eat the same food',
 q='Mama Njeri works all day, her son is 4, her father is 75. They share one pot. Why do they need different energy?',
 opts=['Because they eat from one pot, so they need the same energy.', 'Energy need depends on age, activity and body size, which differ.', 'Only age matters, so the oldest needs the most energy.', 'The one who breathes most needs most, because oxygen is energy.'], ans='B',
 correct='B. Energy requirement depends on age, activity, body size and state, which differ for each of them.',
 wrong=[('A', 'M8', 'thinks people who eat the same food need the same energy.'), ('C', 'M8', 'thinks age is the only factor.'), ('D', 'M4', 'thinks oxygen is itself the energy.')],
 reasons=['B reasoning: "a working adult, a small child and an old man differ in activity and size."', 'A reasoning: "same food, same need" (M8).', 'C reasoning: "only age counts" (M8).', 'D reasoning: "breathing gives the energy" (M4).'],
 ifs=ifs(('B', 'A, C or D'), 'Go back to the profile cards. Ask: "Which card needs most energy, and which factor made the difference?" Then ask one similar question about a footballer and a learner of the same age.'),
 pre='Differs from v2 item 6 (Odhiambo cutting sugar cane vs Brian at a desk, same age and size; 6a lines on age only, breastfeeding, size): this uses three people of different ages in one family eating the same food, with no worker-versus-desk contrast.'))
c.append(dict(n=9, tag='OBSERVE', when='After the groups run the temperature practical, before the pooled data is plotted.', next='the plotting of the pooled data',
 big='The rate of respiration rises with temperature up to an optimum, then falls as enzymes are destroyed.', code='M7', codeText='thinks the rate keeps rising with temperature, or temperature makes no difference',
 q='Germinating bean seeds are kept at 10, 25, 40 and 70 °C. How does their rate of respiration change?',
 opts=['It rises to a best temperature, then falls when enzymes are destroyed.', 'It keeps rising as the temperature increases.', 'It stays the same at every temperature.', 'It falls steadily from 10 °C to 70 °C.'], ans='A',
 correct='A. Enzymes work faster as it warms, then are destroyed at high temperature.',
 wrong=[('B', 'M7', 'thinks the rate keeps rising.'), ('C', 'M7', 'thinks temperature makes no difference.'), ('D', 'M7', 'ignores the rise with warmth.')],
 reasons=['A reasoning: "warm helps enzymes, but too hot destroys them."', 'B reasoning: "hotter is always faster" (M7).', 'C reasoning: "temperature does not matter" (M7).', 'D reasoning: "heat only harms" (M7).'],
 ifs=ifs(('A', 'B, C or D'), 'Show the shape of the class data so far: ask "Where is the peak? What happens after?" Ask one similar question about yeast at 65 °C.'),
 pre='Differs from v2 item 7 (yeast in water baths at Naivasha, three learners\' claims, a bubble-count table): this uses germinating bean seeds at four different temperatures and asks for the pattern, not a claim or data table.',
 teacher='Check that germinating beans are used or familiar in the practical.'))
find = ['v2 code coverage: every code M1 to M9 has at least one CFU. M9 (breathing and pulse rise for the wrong reason) is tied to L1 and L12 in the build log, but those are a launch and a capstone with no CFU, so its CFU sits in Lesson 5 (the heart as oxygen transport).',
 'calc is covered by the Lesson 8 RQ question; M6 is covered there only for the energy idea (fuel matching is not given a CFU).',
 'v2 build log says L10 teaches energy requirement (Q6), but the lesson plans teach it in Lesson 8 (profile cards); Lesson 10 covers substrate, oxygen availability and surface area, which have no v2 line. The M8 CFU is placed in Lesson 8. The build log should be corrected.',
 'Lesson 5 has two CFUs (M3 and M9) and Lesson 8 has two (RQ/M6/calc and M8). The first Lesson 8 CFU merges the earlier calc question with the M6 idea so that one question carries both.',
 'v2 merge note: M1 now joins the surface idea and the organ-job idea; M2 joins breathing movements and pressure. The CFU tally cannot separate them, so the Lesson 2, 3 and 4 options all carry M1 or M2 as a group.']
make('bio_3_3', 'Biology', 'Animal Gaseous Exchange and Respiration', P, none, c, find)
import json
f = '/home/markk/ares/cbe-generation-system/data/cfu_pilot_2026-12-06/substrands/bio_3_3.json'
j = json.load(open(f)); j['status'] = 'DRAFT_V2'; json.dump(j, open(f, 'w'), indent=1, ensure_ascii=False)
