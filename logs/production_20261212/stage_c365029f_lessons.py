"""Apply the reviewed P1 lesson-text edits to the staged Grade 10 decks."""

from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from copy import deepcopy
import argparse
import json
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory

from stage_c365029f_letters import DECK_ROOT, P1, ROOT, SPEC_ROOT, slide_count
from stamp_ids import data_for


def substitutions(node, pairs):
    """Apply literal, reviewed edits, leaving locked CFU wording intact."""
    if isinstance(node, dict):
        if node.get('cfu'):
            return node
        return {key: substitutions(value, pairs) if key not in ('build_log', 'hero', 'figure_coverage') else value
                for key, value in node.items()}
    if isinstance(node, list):
        return [substitutions(value, pairs) for value in node]
    if isinstance(node, str):
        for old, new in pairs:
            node = node.replace(old, new)
    return node


def slide(spec, title):
    item, = [item for item in spec['slides'] if item['title'] == title]
    return item


def note(item, text):
    notes = item['notes']['do']
    if text not in notes:
        notes.append(text)


def add(values, text):
    if text not in values:
        values.append(text)


def changes(old, new, prefix=''):
    if old == new:
        return
    if isinstance(old, dict) and isinstance(new, dict):
        for key in dict.fromkeys([*old, *new]):
            yield from changes(old.get(key), new.get(key), f'{prefix}/{key}')
    elif isinstance(old, list) and isinstance(new, list) and len(old) == len(new):
        for i, (a, b) in enumerate(zip(old, new)):
            yield from changes(a, b, f'{prefix}/{i}')
    else:
        yield {'field': prefix, 'before': old, 'after': new}


class Edits:
    def __init__(self):
        self.pending = defaultdict(list)

    def apply(self, subject, prefix, lesson, change):
        unit, = (SPEC_ROOT / subject).glob(prefix + '_*')
        self.pending[unit / f'L{lesson}.spec.json'].append(change)

    def words(self, subject, prefix, lesson, *pairs):
        def rewrite(spec, aids):
            for document in (spec, aids):
                updated = substitutions(document, pairs)
                document.update(updated)
        self.apply(subject, prefix, lesson, rewrite)


def build(path, edits):
    subject, unit = path.parts[-3:-1]
    n = int(re.search(r'^L(\d+)', path.name)[1])
    aid_path = path.with_name(path.name.replace('.spec.json', '.aids.json'))
    spec, aids = json.loads(path.read_text()), json.loads(aid_path.read_text())
    before, old_aids = deepcopy(spec), deepcopy(aids)
    for edit in edits:
        edit(spec, aids)
    delta = list(changes(before, spec)) + list(changes(old_aids, aids, '/handouts'))
    if not delta:
        return None
    deck, = (DECK_ROOT / subject / unit).glob(f'*_L{n}_*.pptx')
    first = slide_count(deck) - len(before['slides'])
    for item in delta:
        if match := re.match(r'^/slides/(\d+)(?:/|$)', item['field']):
            index = int(match[1])
            item['slide'] = first + index
            item['title'] = spec['slides'][index]['title']
    data = data_for(subject, unit)
    with TemporaryDirectory(dir=DECK_ROOT) as directory:
        tmp = Path(directory)
        new_deck, new_spec, new_aids = tmp / deck.name, tmp / path.name, tmp / aid_path.name
        notes_dir = tmp / (deck.stem + '_aids')
        new_spec.write_text(json.dumps(spec, indent=1, ensure_ascii=False) + '\n')
        new_aids.write_text(json.dumps(aids, indent=1, ensure_ascii=False) + '\n')
        result = subprocess.run(['node', 'generators/presentations/build_deck.js', data, str(n), new_spec, new_deck],
                                cwd=ROOT, capture_output=True, text=True)
        if not new_deck.is_file():
            raise RuntimeError(result.stdout + result.stderr)
        subprocess.run(['node', 'generators/presentations/build_aids.js', data, str(n), new_spec, new_aids, notes_dir],
                       cwd=ROOT, check=True, capture_output=True, text=True)
        if any(re.search(r'^/slides/\d+/(blocks|title)|^/slides$', item['field']) for item in delta):
            subprocess.run([sys.executable, 'scripts/ref_figures.py', new_deck, new_spec, notes_dir / 'ReferenceFigures.pdf'],
                           cwd=ROOT, check=True, capture_output=True, text=True)
        live_notes = deck.parent / notes_dir.name
        for old in live_notes.glob(f'Lesson{n}_*.docx'):
            if not (notes_dir / old.name).exists():
                old.unlink()
        for generated in notes_dir.iterdir():
            generated.replace(live_notes / generated.name)
        new_deck.with_suffix('.layout.json').replace(deck.with_suffix('.layout.json'))
        new_spec.replace(path)
        new_aids.replace(aid_path)
        new_deck.replace(deck)
    return {'source': P1, 'unit': f'{subject}/{unit}', 'lesson': n, 'lessonId': spec['lessonId'],
            'changes': delta, 'build_errors': [line for line in result.stdout.splitlines() if line.startswith('ERROR ')]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--receipt', type=Path, required=True)
    parser.add_argument('--subject', required=True)
    parser.add_argument('--jobs', type=int, default=5)
    parser.add_argument('--unit', action='append', default=[])
    args = parser.parse_args()
    editors = {'Biology': biology, 'Chemistry': chemistry, 'Physics': physics, 'Mathematics': mathematics,
               'Essential Mathematics': essential_mathematics}
    edits = Edits()
    editors[args.subject](edits)
    failures = 0
    with args.receipt.open('a') as out, ThreadPoolExecutor(max_workers=args.jobs) as workers:
        results = [(path, workers.submit(build, path, callbacks)) for path, callbacks in sorted(edits.pending.items())
                   if not args.unit or path.parent.name.split('_', 1)[0] in args.unit]
        for path, pending in results:
            try:
                result = pending.result()
                print(f'{path.relative_to(SPEC_ROOT)}: {"updated" if result else "already aligned"}', flush=True)
                if result:
                    out.write(json.dumps(result, ensure_ascii=False) + '\n')
                    out.flush()
            except Exception as error:
                failures += 1
                print(f'FAIL {path.relative_to(SPEC_ROOT)}: {error}', flush=True)
    return bool(failures)


def essential_mathematics(edits):
    def check_records(spec, aids):
        before, after = 'Check one model with your partner', 'Verify the RN6 records'
        item = next(s for s in spec['slides'] if s['title'] in (before, after))
        item['title'] = after
        for figure in spec['figure_coverage']:
            if figure['slide'] == before:
                figure['slide'] = after
        for aid in aids['aids']:
            if aid['slide'] == before:
                aid['slide'] = after
    edits.apply('Essential Mathematics', 'SS1.1', 6, check_records)


def biology(edits):
    subject = 'Biology'
    for lesson in (3, 8, 9):
        def optional(spec, aids):
            message = 'Optional extension. This lesson is outside the unit test and checks for understanding.'
            add(spec['purpose'], message)
            prefix = 'Optional extension. '
            if not spec['lesson_oneliner'].startswith(prefix):
                spec['lesson_oneliner'] = prefix + spec['lesson_oneliner']
        edits.apply(subject, 'SS2.1', lesson, optional)
    for lesson in (7, 8):
        def enzymes(spec, aids):
            add(spec['purpose'], 'Enzymes are proteins, as introduced in Lessons 4 and 6. Their detailed composition is outside this lesson.')
        edits.apply(subject, 'SS1.4', lesson, enzymes)

    def make_limewater(spec, aids):
        add(spec['before_class'], 'Make limewater only after you or the school technician confirms the lime is available and safe to use. Stir a small spoon of calcium hydroxide into clean water, let it settle and use only the clear liquid.')
    edits.apply(subject, 'SS2.3', 4, make_limewater)
    edits.apply(subject, 'SS3.3', 2, make_limewater)

    edits.words(subject, 'SS2.2', 3,
                ('One route goes towards the roots and another goes towards the developing cob. Phloem movement can be bidirectional.',
                 'Phloem carries sugars from sources to sinks in both directions: down to the roots and up to the developing cob.'),
                ('bidirectional, with the downward route to roots and another route to the developing cob',
                 'transports sugars from sources to sinks, down to roots and up to the developing cob'))
    edits.words(subject, 'SS3.3', 8,
                ('Kericho tea-farm worker, light weeding', 'Kericho tea-farm worker: no food since last evening, light weeding all morning'),
                ('Kericho tea-farm worker doing light weeding', 'Kericho tea-farm worker: no food since last evening, light weeding all morning'))
    edits.words(subject, 'SS3.3', 10,
                ('Their combined surface area is about 70 m².', 'A textbook estimate puts their combined surface area at about 70 m².'))

    def roots(spec, aids):
        item = slide(spec, 'Draw a root cut across')
        add(spec['before_class'], 'Print the bean and maize root cross-sections for the comparison during the potato soak.')
        note(item, 'Use the final 3 minutes of this activity to compare the printed bean and maize root sections. Ask where the xylem is and what fills the centre in each drawing.')
        add(item['notes']['answer_key'], 'Bean: xylem forms a central star, with phloem between the arms and little or no pith. Maize: xylem and phloem alternate in a ring around a large central pith.')
        for block in item['blocks']:
            if block.get('items'):
                add(block['items'], 'Compare the centres of the bean and maize roots.')
                break
        add(spec['glance']['materials'], 'Printed bean and maize root cross-sections')
        if 'centr' not in spec['summary']['answer_learn'][-180:]:
            spec['summary']['answer_learn'] += ' Bean xylem forms a central star with phloem between its arms. In maize, xylem and phloem alternate around a central pith.'
    edits.apply(subject, 'SS2.2', 4, roots)

    def compare_stems(spec, aids):
        item = slide(spec, 'Expert groups: prepare to teach')
        note(item, 'Ask the stem-bundle experts to contrast bean and maize stems with the roots compared in Lesson 4.')
        model = slide(spec, 'Add the stem to your plant model')
        note(model, 'Show phloem arrows from sources to sinks, down to the roots and up to the cob.')
    edits.apply(subject, 'SS2.2', 5, compare_stems)
    edits.words(subject, 'SS2.2', 5,
                ('mainly downward from leaves', 'in both directions from sources to sinks'),
                ('sugars moving down', 'sugars moving down to roots and up to the cob'),
                ('downward sugar', 'source-to-sink sugar'))

    def guard_cells(spec, aids):
        note(spec['summary'], 'When reviewing the wilting model, note that guard cells also lose turgor and stomata partly close. Return to this in Lesson 10.')
    edits.apply(subject, 'SS2.2', 7, guard_cells)


def chemistry(edits):
    subject = 'Chemistry'
    def shell(spec, aids):
        add(spec['purpose'], 'For the first 20 elements, the third shell takes eight electrons before the fourth begins. The third shell can hold up to 18 in total.')
    edits.apply(subject, 'SS1.2', 3, shell)

    def peroxide_groups(spec, aids):
        old_title = 'Optional: Watch the teacher test iron(II)'
        new_title = 'Your turn: Test iron(II) while the well browns'
        item = next(s for s in spec['slides'] if s['title'] in (old_title, new_title))
        item['title'] = new_title
        for figure in spec['figure_coverage']:
            if figure['slide'] == old_title:
                figure['slide'] = new_title
        item['blocks'][1]['text'] = 'Wear goggles. Add two drops of 3% hydrogen peroxide to the iron(II) tube. Record any change.'
        item['notes']['do'] = ['During the 10-minute wait for Part A, give each group the 3% hydrogen peroxide in a labelled dropper bottle.',
                               'Have each group test 1 mL of iron(II) sulfate solution with two drops, then record the change in the separate test-tube row.']
        item['notes']['answer_key'][0] = 'When visible, the iron(II) sulfate solution changed from pale green to yellow-brown after peroxide was added. Use the group’s recorded observations.'
        spec['before_class'][5] = 'Fill one small labelled dropper bottle per group with 3% hydrogen peroxide. Set out one small test tube per group.'
        spec['safety']['notes']['do'][4] = 'Hand out only teacher-dispensed 3% peroxide. Check goggles and supervise the two-drop test.'
        for aid in aids['aids']:
            if aid['slide'] == old_title:
                aid['slide'] = item['title']
        aids['aids'][1]['sections'][2]['text'] = 'While the iron(II) well stands, record the separate test-tube change after your group adds the peroxide.'
    edits.apply(subject, 'SS1.3', 10, peroxide_groups)
    edits.words(subject, 'SS1.3', 10,
                ('Skip ‘Optional: Watch the teacher test iron(II)’ if the demonstration cannot be run safely. Use the same waiting time for the Colour Table.',
                 'If safe group handling is unavailable, use the Colour Data Cards and keep the Colour Table timing.'),
                ('3. Optional teacher demonstration', '3. Group iron(II) test during the wait'),
                ('Optional demonstration, if clearly visible:', 'Group test, if clearly visible:'))

    def lattice(spec, aids):
        item = slide(spec, 'Build a slice of the NaCl lattice')
        if item['phase'] == 'explain':
            return
        item['phase'], item['minutes'] = 'explain', 10
        item['time_note'] = '10 minutes for the lattice before property predictions.'
        item['blocks'][1]['text'] = 'Alternate maize Na⁺ and bean Cl⁻ in at least a 4 × 4 grid. Label the charges.'
        item['notes']['do'][1:3] = ['Build the checkerboard on card. Add a sentence explaining how the pattern repeats in three directions.']
        item['notes']['do'][-1] = 'After 10 minutes, use the completed lattice for the property prediction table.'
        sequence = spec['slides']
        sequence.remove(item)
        prediction = slide(spec, 'Predict the properties of NaCl')
        sequence.insert(sequence.index(prediction), item)
        prediction['minutes'] = 3
        slide(spec, 'Revisit your predictions')['minutes'] = 1
        magnesium = slide(spec, 'Draw magnesium oxide on your own')
        magnesium['minutes'] = 4
        magnesium['time_note'] = 'Four minutes to draw and check the diagram.'
        slide(spec, 'Watch the lattice form')['minutes'] = 7
        final = slide(spec, 'Annotate your model and connect it to carbon')
        final['minutes'] = 7
        note(final, 'Add the lattice sketch to your existing A2 model in a new colour. The card model is already built.')
        for row in spec['glance']['rows']:
            if row['group'] == 'explain':
                row['minutes'], row['what'] = 30, 'Draw ions, build the lattice and predict its properties.'
            if row['group'] == 'model':
                row['minutes'], row['what'] = 7, 'Annotate the lattice model and link it to carbon.'
            if row['group'] == 'observe' and 'STOP' in row['what']:
                row['minutes'] -= 2
    edits.apply(subject, 'SS1.4', 3, lattice)

    def build_before(spec, anchor, minutes, title, prompt, teacher, key, donors):
        if any(item['title'] == title for item in spec['slides']):
            return
        item = slide(spec, anchor)
        new = {'title': title, 'subtitle': '', 'phase': 'explain', 'minutes': minutes,
               'time_note': f'{minutes} minutes to build the model.', 'timers': [], 'resources': [],
               'student_task': True, 'check_for_understanding': False, 'cfu_id': '',
               'blocks': [{'type': 'text', 'style': 'normal', 'text': prompt, 'items': [], 'rows': [],
                           'template': 'none', 'labels': [], 'figure': ''}],
               'notes': {'do': teacher, 'say': [], 'look_for': [], 'if_then': [], 'wait_time': '',
                         'why_this_works': '', 'answer_key': [key], 'science_note': ''}}
        for name, amount in donors:
            slide(spec, name)['minutes'] -= amount
        spec['slides'].insert(spec['slides'].index(item), new)

    def carbon_networks(spec, aids):
        add(spec['before_class'], 'Prepare plasticine, clay or wet-paper balls and short sticks for each group.')
        build_before(spec, 'Why does graphite conduct but diamond does not?', 5, 'Build diamond and graphite models',
                     'Make one 3-D diamond junction with four bonds. Make one flat graphite sheet from linked hexagons with three bonds at each carbon.',
                     ['Give each group balls for carbon and sticks for covalent bonds. Build both structures before handing out the comparison card.'],
                     'Diamond: each carbon joins four neighbours in a tetrahedral network. Graphite: each carbon joins three neighbours in a flat linked sheet.',
                     [('Why does graphite conduct but diamond does not?', 5)])
    edits.apply(subject, 'SS1.4', 4, carbon_networks)

    def iodine(spec, aids):
        add(spec['before_class'], 'Prepare beans, toothpicks and a piece of card per group for the iodine model.')
        build_before(spec, 'Use the model to explain iodine and graphite', 3, 'Build a model of solid iodine',
                     'Join beans in pairs. Place the pairs in rows with gaps. Lift one pair away whole.',
                     ['Use one toothpick per I₂ molecule. Ask why a molecule can leave the row with its bond intact.'],
                     'The toothpick is the strong covalent bond within I₂. The gaps distinguish separate molecules, held near each other by weaker forces.',
                     [('Label the attractions between water molecules', 2), ('How do two HCl molecules attract?', 1)])
    edits.apply(subject, 'SS1.4', 5, iodine)

    def metal(spec, aids):
        title = 'Draw and label metallic bonding in copper'
        item = next((s for s in spec['slides'] if s['title'] == title), None)
        if item is None:
            return
        item['title'] = 'Build and draw metallic bonding in aluminium'
        for entry in spec.get('figure_coverage', []):
            if entry['slide'] == title:
                entry['slide'] = item['title']
        item['blocks'][1]['text'] = 'Pack 16 bottle tops in a 4 × 4 grid. Scatter sand or millet between them. Draw and label your model.'
        item['notes']['do'][0] = 'Give each group a tray or card, 16 bottle tops and a spoonful of sand or millet. Pack the tops in a grid first, then place the grains between them and draw the model.'
        item['notes']['answer_key'][0] = 'Aluminium model: the bottle tops represent Al³⁺ ions. Grains between and around the ions represent delocalised electrons.'
        note(slide(spec, 'Use the model to explain shape and melting'), 'Have groups slide one row of bottle tops across and see that the grains still surround the tops.')
        add(spec['before_class'], 'For each group, prepare 16 bottle tops, a tray and a spoonful of dry sand or millet.')
    edits.apply(subject, 'SS1.4', 6, metal)

    def prior_models(spec, aids):
        add(spec['purpose'], 'Recall the structures built in Lessons 3–6: sodium chloride, diamond and graphite, solid iodine and aluminium.')
    edits.apply(subject, 'SS1.4', 10, prior_models)

    def bleach(spec, aids):
        demo = slide(spec, 'Watch the kanga demonstration')
        if not spec['is_practical']:
            spec['is_practical'] = True
            demo['minutes'] -= 1
            spec['glance']['rows'][0]['minutes'] += 1
            spec['glance']['rows'][0]['what'] = 'Locate the lesson, read goals and check demonstration safety.'
            spec['glance']['rows'][3]['minutes'] -= 1
        spec['glance']['rows'][3]['what'] = 'Watch the bleach demonstration and separate observation from inference.'
        spec['safety'].update(title='Safety first', minutes=1, rules=[
            'Wear goggles and stay at least 1.5 m away.', 'Only the teacher handles the bleach solution.',
            'Never add acid to bleach.', 'Leave all halogen samples sealed.',
            'If you have breathing difficulties, sit at the back or watch the video.'])
        spec['safety']['notes']['do'] = [
            'Keep the labelled bleach solution on the front bench. Check goggles and the 1.5 m clearance.',
            'Prepare the neutralising solution before class. Keep the sealed bromine and iodine samples closed.',
            'After the demonstration, collect the bleach waste and neutralise it as specified in the lesson plan. Rinse the kanga strip for solid disposal.']
        spec['safety']['notes']['say'] = ['This is diluted Jik. Do not handle it or add acid to it.']
        add(spec['before_class'], 'Prepare about one part Jik to four parts water in a stoppered bottle labelled “bleach solution”. Do not add acid. Set out tongs and the 5 cm kanga strip. Preview the fallback video.')
        spec['glance']['fallback'] = 'No Jik? Show the previewed kanga bleaching video. If sealed bromine or iodine samples are unavailable, use the photograph and data cards.'
        add(spec['glance']['materials'], 'Teacher: diluted Jik, tongs and 5 cm kanga strip')
        demo['notes']['do'][0] = 'At the front bench, use tongs to dip the strip into teacher-prepared diluted Jik. Keep learners at least 1.5 m away.'
        demo['subtitle'] = 'Watch the teacher use diluted Jik. Stay at least 1.5 m away.'
        demo['notes']['say'][0] = 'Watch the kanga where it touches the bleach solution. Record what changes and when.'
        demo['notes']['if_then'][0] = 'If Jik is unavailable, show the previewed kanga bleaching video. Label that evidence as observed in a recording.'
        record = slide(spec, 'Your turn: record the kanga evidence')
        record['notes']['answer_key'][0] = 'If observed, the part of the kanga touching the diluted Jik became paler. Record the class observation, or label the video evidence as such.'
        record['notes']['answer_key'][1] = 'The fading is evidence that diluted Jik can bleach coloured fabric. It does not rank the three halogens or show how chlorine disinfects water.'
    edits.apply(subject, 'SS1.5', 16, bleach)
    edits.words(subject, 'SS1.5', 16,
                ('Use photographs, data and recorded evidence only. Do not set out halogen samples or reagents.', 'Use photographs, data and sealed samples for the carousel. Keep the diluted Jik at the front bench for the teacher demonstration.'),
                ('recorded kanga bleaching', 'kanga bleaching with diluted Jik'),
                ('in contact with chlorine water', 'in contact with diluted Jik'),
                ('contacted chlorine water', 'contacted diluted Jik'),
                ('chlorine water can bleach cloth', 'diluted Jik can bleach cloth'),
                ('kanga recording', 'kanga demonstration'),
                ('What did the recording show', 'What did the demonstration or video show'),
                ('Keep the kanga record separate; use it only if neither the recording nor the stills are available.', 'Keep the kanga record separate. Use it with the bleaching demonstration or the fallback video.'))

    def magnesium_demo(spec, aids):
        item = slide(spec, 'Watch the metals: iron and magnesium')
        if not spec['is_practical']:
            spec['is_practical'] = True
            item['minutes'] -= 2
            spec['glance']['rows'][0]['minutes'] += 2
            spec['glance']['rows'][0]['what'] = 'Review the goals and chlorine demonstration safety.'
            observe = next(row for row in spec['glance']['rows'] if row['group'] == 'observe')
            observe['minutes'] -= 2
        spec['safety'].update(title='Safety first', minutes=2, rules=[
            'Watch from at least 3 m away. Do not handle chlorine.', 'Only the teacher handles the chlorine water.',
            'Look at the side of the magnesium jar, away from the flame.', 'Wear eye protection and an apron.',
            'Use the video route if you have asthma.'])
        spec['safety']['notes']['do'] = ['Prepare very small quantities in the open air or a fume chamber. Wear eye protection and gloves.',
                                        'Set the viewing distance. Keep flames away from the open chlorine jar.',
                                        'Use the lesson plan’s neutralisation and disposal procedure for all residues.']
        item['blocks'][0]['items'][1] = 'Watch the teacher’s magnesium demonstration. Compare it with Lesson 13.'
        item['notes']['do'][4] = 'Demonstrate the 2 cm magnesium strip in the second jar only if it is safe. Have learners watch the side of the jar. Otherwise use the Lesson 13 video or record.'
        spec['glance']['fallback'] = 'Use the iron-wool video or simulation and the Lesson 13 magnesium record if chlorine cannot be made safely. For bleaching, use the safe diluted-Jik route in the plan or the video.'
        note(slide(spec, 'Your turn: Record the bleaching evidence'), 'You alone demonstrate the chlorine-water test. With diluted Jik, blue litmus does not turn red first; use the data card for the acidic step.')
        add(spec['before_class'], 'Recall that sodium in chlorine was a Lesson 5 teacher demonstration. Potassium is video only.')
    edits.apply(subject, 'SS1.5', 18, magnesium_demo)
    edits.words(subject, 'SS1.5', 18,
                ('Recorded evidence only. No live chlorine tests today.', 'Watch the teacher from at least 3 m away, or use the recorded evidence.'),
                ('Use an approved offline recording or simulation if one is available. Do not run or reproduce a live test.', 'The teacher demonstrates the iron and magnesium reactions only where the approved chlorine handling and disposal arrangements are in place. Otherwise use the recorded evidence.'),
                ('Use recorded evidence only. Do not set out chemicals or demonstration equipment.', 'Set up the teacher-only demonstrations under the lesson’s chlorine safety requirements. Use the recorded routes if the demonstration cannot be run safely.'),
                ('Have groups work from an approved offline record or a teacher-read evidence report. Use no chemicals.', 'Groups record what they see during the teacher’s demonstration. Where the demonstration cannot run safely, use an approved offline record or evidence report.'),
                ('Use recorded evidence to test the class’s predictions about chlorine and compare what happens to dry and damp cloth.', 'Use the teacher demonstration or recorded evidence to test predictions about chlorine and compare dry and damp cloth.'),
                ('Record what you see or hear in the record or report.', 'Record what you see in the teacher demonstration or learn from the video or report.'),
                ('The Lesson 13 record showed magnesium burning brightly and leaving a white solid.', 'If seen in the demonstration or Lesson 13 record, magnesium burned brightly and left a white solid.'))

    def silver_only(spec, aids):
        add(spec['before_class'], 'Use acidified silver nitrate for the chloride test. The learner practical is Lesson 20. Lead(II) nitrate is not used.')
    edits.apply(subject, 'SS1.5', 20, silver_only)

    def teacher_water_test(spec, aids):
        note(slide(spec, 'Station B: Watch how the samples are tested'), 'The teacher tests the tap water and borehole water while learners watch and record. Learners performed the silver nitrate practical in Lesson 20.')
    edits.apply(subject, 'SS1.5', 21, teacher_water_test)
    for n in (32, 33):
        def approximate(spec, aids):
            add(spec['before_class'], 'Label the supplied values as approximate, rounded from standard chemistry data tables. They are not class measurements.')
        edits.apply(subject, 'SS1.5', n, approximate)

    def household_ph(spec, aids):
        add(spec['summary']['notes']['do'], 'For household products say “higher pH” or “lower pH”. Compare strength in the prepared pairs of equal concentration.')
    for n in (3, 8, 9):
        edits.apply(subject, 'SS2.1', n, household_ph)

    def barium(spec, aids):
        spec['safety']['rules'][0] = 'Wear goggles. Gloves are required for the barium tube.'
        spec['safety']['rules'][1] = 'Never pipette by mouth. Lead compounds are teacher-only.'
        spec['safety']['notes']['do'][1] = 'Dispense the dilute barium chloride into labelled tubes. Check gloves and goggles before groups handle a tube. Without learner gloves, do the barium tube as a teacher demonstration. Keep the stock bottle and solid with you.'
        spec['safety']['notes']['say'][0] = 'Show me your goggles and, for the barium tube, your gloves. I handle the lead compounds and the barium stock.'
        spec['before_class'][3] = 'Prepare the dilute, labelled barium chloride tubes for groups with gloves and goggles. With no learner gloves, demonstrate the barium tube. Keep the lead example teacher-only or use video.'
        item = slide(spec, 'Watch how the solutions are mixed')
        guidance = 'For the barium tube, dispense 2 cm³ of 0.1 mol/L barium chloride solution per group. Do the barium tube yourself if learner gloves are unavailable. Use the approved waste route.'
        if guidance not in item['notes']['do']:
            item['notes']['do'][2:4] = [guidance]
        compare = slide(spec, 'Compare what you saw')
        compare['notes']['do'][0] = compare['notes']['do'][0].replace('Learners do not handle lead or barium salts.', 'Learners never handle lead compounds.')
        note(slide(spec, 'Your turn: mix and record'), 'Include the barium tube for groups wearing gloves and goggles, or show the teacher demonstration if learner gloves are unavailable.')
    edits.apply(subject, 'SS2.2', 5, barium)
    for lesson in (7, 8):
        edits.words(subject, 'SS2.2', lesson,
                    ('deliquescent (or strongly hygroscopic)', 'deliquescent'),
                    ('deliquescent or hygroscopic', 'deliquescent'),
                    ('hygroscopic or deliquescent', 'deliquescent'))


def physics(edits):
    subject = 'Physics'
    edits.words(subject, 'SS1.2', 5, ('83 kPa', '82 kPa'), ('from 101 to 83', 'from 101 to 82'))

    def pressure_table(spec, aids):
        item = slide(spec, 'Pressure at four Kenyan places')
        for rows in (item['blocks'][0]['rows'], aids['aids'][1]['sections'][0]['table']):
            for row in rows:
                if row[0] == 'Nairobi':
                    row[1] = '82'
    edits.apply(subject, 'SS1.2', 5, pressure_table)
    edits.words(subject, 'SS1.3', 4,
                ('k = 20 N/m', 'k = 250 N/m'), ('2.5 by 20', '2.5 by 250'),
                ('25 N ÷ 20 N/m = 1.25 m', '25 N ÷ 250 N/m = 0.10 m'),
                (' What is its extension? Does your answer make sense for a small spring?', ' What is its extension?'))

    def limits(spec, aids):
        add(spec['purpose'], 'The limit of proportionality is the end of the straight line. The elastic limit is the greatest load from which the material returns to its original length.')
        for item in spec['slides']:
            if 'elastic limit' in item['title'].lower() and not item.get('cfu'):
                note(item, 'Use the bend to locate the limit of proportionality. Use unloading evidence to locate the elastic limit.')
    for n in (3, 4, 5, 6):
        edits.apply(subject, 'SS1.3', n, limits)
    edits.words(subject, 'SS1.3', 4,
                ('Then label E as the elastic limit in this sketch. Explain that the bend shows where proportionality ends.',
                 'Label the first bend as the limit of proportionality. Locate the elastic limit using unloading evidence.'))
    edits.words(subject, 'SS2.2', 2, ('Kenyan pitchblende', 'pitchblende'),
                ('in a real Kenyan mining area', 'at a hypothetical mining site'))
    def simple_machine_comparison(spec, aids):
        item = slide(spec, 'Your turn: four stations')
        note(item, 'Compare the two ratios at each station. A real simple machine’s mechanical advantage is equal to or less than its velocity ratio.')
    edits.apply(subject, 'SS1.6', 8, simple_machine_comparison)
    edits.words(subject, 'SS3.1', 8, ('Nairobi fuel tankers', 'Mombasa fuel tankers'))
    edits.words(subject, 'SS3.1', 9,
                ('Nairobi petrol depot', 'Mombasa petrol depot'), ('the Nairobi depot', 'the Mombasa depot'))

    def past_retreat(spec, aids):
        item = slide(spec, 'Lewis Glacier: read the data strip')
        item['blocks'][1]['items'] = ['Describe the pattern in one sentence.', 'Point to one feature of the paired images as evidence.']
        item['notes']['do'][0] = 'Give each learner the qualitative strip and the paired 1934 and recent images.'
        item['notes']['say'][0] = 'Describe the pattern in one sentence. Say what you see in the two images that supports it, then share with a partner.'
        item['notes']['if_then'][0] = 'If a learner gives a conclusion without evidence, ask them to point to a visible change in the paired images.'
        item['notes']['answer_key'][0] = 'The Lewis Glacier is much smaller in the recent image than in the 1934 image. Use the visible ice extent as evidence.'
        card = aids['aids'][1]
        card['sections'][0] = {'heading': 'Compare the paired images', 'text': 'Compare the 1934 photograph with the recent image.', 'table': [], 'cards': [], 'lines': 0}
        card['sections'][1]['text'] = 'Describe the pattern in one sentence. Point to evidence from both images, then share your sentence with your neighbour.'
        card['sections'] = card['sections'][:2]
        card['answers'] = ['The Lewis Glacier is smaller in the recent image. Credit a visible feature of the paired images as evidence.']
    edits.apply(subject, 'SS4.1', 1, past_retreat)
    edits.words(subject, 'SS4.1', 1,
                ('The photo comparison and cited area figures, when available, support retreat', 'The paired images support retreat'))
    edits.words(subject, 'SS4.1', 4,
                ('Use cited glacier area figures and a measured lake rise only if you have them on the teacher’s evidence card.',
                 'Compare the paired 1934 and recent glacier images and use the reported Lake Victoria flooding on the card.'))

    def emissions(spec, aids):
        source = 'Source: Government of Kenya, presentation to the UNFCCC on its first Biennial Transparency Report, 2022 figures (Kenya FMCP3 Presentation).'
        add(spec['before_class'], 'Include the released Kenya 2022 data and its source line on the handout. Agriculture should be larger than industrial processes and waste for the CFU.')
        item = slide(spec, 'Record what the sources show')
        add(item['notes']['answer_key'], 'Kenya 2022: land use and forestry about 41%; agriculture about 32%; energy 20%; industrial processes and waste together about 7%.')
        note(item, source)
        section = {'heading': 'Kenya greenhouse gas emissions, 2022', 'text': source, 'cards': [], 'lines': 0,
                   'table': [['Sector', 'Share'], ['Land use and forestry', 'About 41%'], ['Agriculture', 'About 32%'],
                             ['Energy', '20%'], ['Industrial processes and waste', 'About 7%']]}
        if section not in aids['aids'][1]['sections']:
            aids['aids'][1]['sections'].insert(0, section)
    edits.apply(subject, 'SS4.1', 2, emissions)

    def timing_notes(edits):
        raw = subprocess.check_output(['git', 'show', f'{P1}:data/teacher_replies_2026-12-14/changes_phys.jsonl'], cwd=ROOT, text=True)
        prefixes = dict(zip(('phys_1_1', 'phys_1_3', 'phys_1_4', 'phys_1_5', 'phys_2_1', 'phys_3_1',
                             'phys_3_2', 'phys_3_3', 'phys_3_4', 'phys_4_1', 'phys_4_2'),
                            ('SS1.2', 'SS1.4', 'SS1.6', 'SS1.5', 'SS2.1', 'SS2.2',
                             'SS3.2', 'SS3.3', 'SS3.1', 'SS4.1', 'SS4.2')))
        for line in raw.splitlines():
            row = json.loads(line)
            if 'PHYS-09' not in row['item'] or not row['new'].startswith('Timing check:'):
                continue
            message, end, _ = row['new'].partition('added.')
            if not end:
                message = row['new'].partition('needs to change.')[0] + 'needs to change.'
            else:
                message += end
            if 'activities are long, so check first' in row['new']:
                message += ' Check that the timed activities fit the period and decide what can move to homework.'
            n = int(re.match(r'LESSONS\[(\d+)\]', row['path'])[1]) + 1
            edits.apply(subject, prefixes[row['module']], n, lambda spec, aids, text=message: add(spec['before_class'], text))
    timing_notes(edits)

    four_cards = 'Give each group four mission cards, 1–4 or 4–7. Allow about 10 minutes for those cards, 4 for KSA/SKA and 4 to swap missing rows with a partner group.'
    edits.words(subject, 'SS4.2', 6,
                ('Give each group the seven mission cards and the Kenya and Africa briefing if printed. Otherwise use the next three slides and leave their key details on the board.', four_cards),
                ('Prepare seven mission cards and the Kenya and Africa briefing for each group of four, or use the slides. Credit the Kenya Space Agency for the dates in the briefing.', 'Prepare the seven mission cards in two sets, 1–4 and 4–7, and the shared Kenya and Africa briefing.'),
                ('Teacher: add the founding and launch years from a cited source.', 'KSA: March 2017. 1KUNS-PF deployed: 11 May 2018.'),
                ('The founding and 1KUNS-PF launch years still need a source. Give them only if you have checked them on the Kenya Space Agency website, and cite it below those details.', 'Credit the Kenya Space Agency for its March 2017 establishment and JAXA for the 11 May 2018 deployment of 1KUNS-PF.'),
                ('(years only if you have a cited source)', '(deployed 11 May 2018; JAXA)'),
                ('was launched from the International Space Station', 'was deployed from the International Space Station'),
                ('Established in 2017 and based in Nairobi', 'Established in March 2017 and based in Nairobi'),
                ('deployed from the International Space Station in 2018', 'deployed from the International Space Station on 11 May 2018'),
                ('Source for the Kenyan dates: Kenya Space Agency (ksa.go.ke).', 'Sources: Kenya Space Agency (establishment) and JAXA (deployment, 11 May 2018).'),
                ('JWST, 2021:', 'JWST, launched December 2021; science began July 2022:'),
                ('Launched 2021', 'Launched December 2021; science began July 2022'),
                ('The case study gives about 1–2 days for the actual travel time.', 'At the illustrative speed the calculation gives about 2 days.'),
                ('Coronal mass ejection (CME): about 2 days.', 'CME: about 2 days at the illustrative speed.'),
                ('cloud arrives in about 2 days', 'cloud reaches Earth; about 2 days at the illustrative speed'),
                ('the charged-particle cloud took about 2 days', 'the illustrative speed gives about 2 days for the charged-particle cloud'),
                ('Add the launch year only if you have a cited source.', 'Use the dated deployment from the briefing.'))

    def model_resistance(spec, aids):
        add(spec['purpose'], 'In the class model, 30 Ω is the bulb’s nominal hot resistance. The resistance of a real filament changes with temperature.')
    for n in (3, 5, 7, 8):
        edits.apply(subject, 'SS3.2', n, model_resistance)
    edits.words(subject, 'SS3.2', 5,
                ('If only a 2 W resistor is available, limit the resistor test to four cells and mark that limit on the kit.', 'If no suitable 5 W resistor is available, use the teacher demonstration or supplied readings.'),
                ('With a 2 W resistor, stop at four cells (6.0 V).', 'If a suitable 5 W resistor is unavailable, use the teacher demonstration or supplied readings.'),
                ('If only a 2 W resistor is available, stop at four cells (6.0 V nominal).', 'If a suitable 5 W resistor is unavailable, use the teacher demonstration or supplied readings.'))

    edits.words(subject, 'SS3.2', 9,
                ('Never exceed 1.0 A', 'Never exceed 0.50 A'), ('never exceed 1.0 A', 'never exceed 0.50 A'),
                ('never above 1.0 A', 'never above 0.50 A'),
                ('one dry cell, a rheostat', 'one fresh 1.5 V dry cell, a rheostat or fixed resistors'),
                ('ammeter and rheostat', 'ammeter and selected load'), ('across the rheostat', 'across the load'),
                ('0.20, 0.40, 0.60, 0.80 and 1.00 A', '0.10 to 0.50 A'), ('The 1.0 A ceiling', 'The 0.50 A ceiling'),
                ('1.5 Ω, 2.2 Ω, 3.3 Ω, 4.7 Ω and 10 Ω', '2.7 Ω, 3.3 Ω, 4.7 Ω, 6.8 Ω and 15 Ω'),
                ('1.00 V − 1.50 V', '1.25 V − 1.50 V'), ('1.00 A − 0 A', '0.50 A − 0 A'),
                ('1.00 V at 1.00 A', '1.25 V at 0.50 A'),
                ('At 1.00 A, Ir = 1.50 V − 1.00 V = 0.50 V.', 'At 0.50 A, Ir = 1.50 V − 1.25 V = 0.25 V.'))

    def cell_readings(spec, aids):
        points = [[0.10, 1.45], [0.20, 1.40], [0.30, 1.35], [0.40, 1.30], [0.50, 1.25]]
        item = slide(spec, 'Your turn: Record terminal p.d. and current')
        item['notes']['answer_key'][0] = 'Use group or teacher trial readings first. Teaching examples (A, V): (0.10, 1.45), (0.20, 1.40), (0.30, 1.35), (0.40, 1.30), (0.50, 1.25). The example open-switch value is about 1.50 V.'
        chart = slide(spec, 'Plot terminal p.d. against current')['blocks'][0]
        graph = json.loads(chart['figure'])
        graph['spec']['x'].update(max=0.5, step=0.1)
        graph['spec']['y'].update(min=1.2, max=1.6, step=0.1)
        graph['spec']['series'][0]['points'] = points
        chart['figure'] = json.dumps(graph, ensure_ascii=False, separators=(',', ':'))
        card = next(aid for aid in aids['aids'] if aid['title'] == 'One cell under load: Example readings')
        card['sections'][0]['table'][1:] = [[f'{i:.2f}', f'{v:.2f}'] for i, v in points]
    edits.apply(subject, 'SS3.2', 9, cell_readings)

    def colour_codes(spec, aids):
        item = next((s for s in spec['slides'] if s['title'] == 'Homework: read the six band cards'), None)
        if item is None:
            return
        old_title = item['title']
        item['title'] = 'Station: Read three resistor band cards'
        item['minutes'] = 4
        item['time_note'] = 'Read the three cards together at the colour-code station.'
        item['subtitle'] = 'Read each value, then check with a partner.'
        item['blocks'] = [{'type': 'bullets', 'style': 'normal', 'text': '', 'items': [
            'Orange, black, black', 'Brown, black, red', 'Yellow, violet, black'], 'rows': [], 'template': 'none', 'labels': [], 'figure': ''}]
        item['notes']['do'] = ['Use the colour key and read three band cards in the station. Use paper or disconnected components.',
                               'Give out the remaining practice to complete for homework and check in the Lesson 6 starter.']
        item['notes']['answer_key'] = ['Orange–black–black: 30 Ω. Brown–black–red: 1 kΩ. Yellow–violet–black: 47 Ω.']
        for name, minutes in [('Compare the resistor and the lamp', 1), ('Explain the resistor pattern with evidence', 2)]:
            other = slide(spec, name)
            other['minutes'] -= minutes
            other['notes']['do'][:] = [instruction for instruction in other['notes']['do'] if 'cold-call' not in instruction.lower()]
        for aid in aids['aids']:
            if aid['slide'] == old_title:
                aid['slide'] = item['title']
    edits.apply(subject, 'SS3.2', 5, colour_codes)

    def energy_cost(spec, aids):
        for item in spec['slides']:
            if item.get('cfu'):
                continue
            if any('KSh 25' in value or 'ballast' in value for value in item['notes'].get('answer_key', [])):
                note(item, 'Use KSh 25 per kWh as an assumed price for the example. The calculation ignores ballast losses.')
    for n in (10, 12):
        edits.apply(subject, 'SS3.2', n, energy_cost)


def mathematics(edits):
    subject = 'Mathematics'
    def extension(spec, aids):
        item = slide(spec, 'Explain why the design works')
        problem = 'Take-home extension: the plot is 84 m² and its length is 5 m more than its width. Form the equation, factorise, solve and check the dimensions before Period 2.'
        key = 'Take-home key: x(x + 5) = 84, so x² + 5x − 84 = (x + 12)(x − 7) = 0. Reject −12 m. The width is 7 m and the length is 12 m.'
        note(item, problem)
        add(item['notes']['answer_key'], key)
        add(slide(spec, 'Write your Final Explanation')['notes']['answer_key'], key)
        card = aids['aids'][0]
        section = {'heading': 'Take-home extension after Period 1', 'text': problem, 'table': [], 'cards': [], 'lines': 4}
        add(card['sections'], section)
        add(card['answers'], key)
    edits.apply(subject, 'SS1.3', 8, extension)
    edits.words(subject, 'SS2.3', 5,
                ('Take-home task: Finding a hidden centre', 'Early-finisher or take-home task: Finding a hidden centre'),
                ('Give out the take-home sheet before the bell.', 'Early finishers start the sheet; others complete it at home.'),
                ('Have the take-home sheet ready before the lesson.', 'Have the printed consolidation sheet ready. Early finishers start it in class; others complete it at home before Lesson 6.'),
                ('and receive take-home work', 'and set the consolidation sheet'))

    def part_e(spec, aids):
        note(slide(spec, 'Part E — Compare triangle pair 1'), 'If learners do not finish Part E, ask them to complete it at home and hand it in with Part F.')
    edits.apply(subject, 'SS2.3', 8, part_e)
    def triangle_sheet(spec, aids):
        item = slide(spec, 'Your turn: Draw and measure three triangles')
        add(spec['before_class'], 'Prepare the optional printed triangle sheet for groups that cannot complete the constructions in the time available.')
        add(item['notes']['if_then'], 'If the 11-minute drawing-and-measuring slot is too short, use the pre-printed triangles. Learners measure and calculate the ratios themselves.')
    edits.apply(subject, 'SS2.4', 1, triangle_sheet)
    edits.words(subject, 'SS2.9', 10,
                ('a small deficit by minute 128', 'a deficit of about 0.8 km by minute 128'),
                ('more than B’s lead of about 1.9 km at minute 73. This explains', 'more than B’s lead of about 1.9 km at minute 73. By minute 128, B was about 0.8 km behind. This explains'))
    edits.words(subject, 'SS3.2', 9,
                ('rounded to 4/5 for the model', 'about 0.79 from 222 out of 280; assume 4/5 for the model'),
                ('At each stop, P(Filled) = 4/5', 'In the model, assume P(Filled) = 4/5 at each stop'))

    def plot_problems(spec, aids):
        old_title = 'Test the Kericho prediction'
        new_title = 'Compare the Kericho plot areas'
        next(s for s in spec['slides'] if s['title'] in (old_title, new_title))['title'] = new_title
        for figure in spec['figure_coverage']:
            if figure['slide'] == old_title:
                figure['slide'] = new_title
        item = slide(spec, 'Two plots, two formulae')
        item['blocks'][0]['rows'][1:] = [['1. Laikipia watered ring', 'Outer radius 35 m; inner radius 21 m', '']]
        item['notes']['do'][1] = 'Start Problem 1: calculate the ring area in your book. Both pipe reaches are radii.'
        item['notes']['answer_key'][1:] = ['Problem 1: (22/7) × (35² − 21²) = 2 464 m².']
        order = slide(spec, 'Plan the Laikipia fertiliser order')
        order['subtitle'] = 'Problem 2: find the bean sector and use the ring from Problem 1.'
        order['notes']['do'][0] = 'Keep learners working alone. Calculate the bean sector and add the ring area from Problem 1.'
        order['notes']['do'][1] = 'Write Problem 3 on the board for early finishers only: find the length of fencing around the bean plot. Give l = (θ/360) × 2πr.'
        order['notes']['answer_key'] = ['Problem 2: the bean sector is (120/360) × (22/7) × 21² = 462 m². Total area = 2 464 + 462 = 2 926 m², so buy 30 whole bags of 100 m² coverage.',
                                        'Problem 3, extension: arc length = 44 m. With two 21 m radii, fence length = 86 m.']
        model = slide(spec, 'Update your Laikipia circle model')
        model['blocks'][0]['items'][0] = 'ruler :: Sketch the bean sector beside the Lesson 2 sector.'
        model['notes']['do'][1] = 'Use the dimensions and area of the bean sector from Problem 2.'
        model['notes']['do'][2] = 'Use the dimensions and area of the pivot ring from Problem 1.'
        model['notes']['answer_key'][0] = model['notes']['answer_key'][0].replace('Nursery sketch:', 'Bean-sector sketch:')
        for row in spec['glance']['rows']:
            if row['group'] == 'explain':
                row['what'] = 'Solve two core problems; try the fencing extension and peer-check.'
    edits.apply(subject, 'SS2.6', 3, plot_problems)

    def ring_timing(spec, aids):
        prompt = slide(spec, 'How much of the outer ring is watered?')
        if any(timer['time'] == '4:00' for timer in prompt['timers']):
            return
        prompt['minutes'] += 1
        prompt['timers'][0]['time'] = '4:00'
        result = spec['slides']
        slide(spec, 'Your turn: estimate with the grid')['minutes'] += 1
        slide(spec, 'Problem 1: the Laikipia pivot')['minutes'] -= 1
        slide(spec, 'Problem 2: the Kisumu road-marking strip')['minutes'] -= 1
        for row in spec['glance']['rows']:
            if row['group'] == 'predict':
                row['minutes'] += 1
            if row['group'] == 'observe':
                row['minutes'] += 1
            if row['group'] == 'explain' and 'STOP' in row['what']:
                row['minutes'] -= 2
                row['what'] = row['what'].replace('STOP at minute 21', 'STOP at minute 23')
    edits.apply(subject, 'SS2.6', 4, ring_timing)


if __name__ == '__main__':
    sys.exit(main())
