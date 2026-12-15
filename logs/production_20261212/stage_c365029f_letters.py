"""Stage the c365029f CFU refresh from the previous Grade 10 specs without model calls."""

import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from copy import deepcopy
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / 'scripts'), str(ROOT / 'src')]
from check_grade10_letters import check_deck, ROOT, SLIDE, numbered
import cfu_data
from stamp_ids import data_for
from zipfile import ZipFile

P1 = 'c365029f'
TAG = 'grade10_c365029f'
SPEC_ROOT = ROOT / 'data' / f'presentations_specs_{TAG}'
DECK_ROOT = ROOT / 'data/outputs' / f'presentations_{TAG}' / 'Grade10'
BASELINE = ROOT / 'data/presentations_specs_grade10'

# P1's six Predict moves. The anchors are the last existing evidence slides,
# rather than the next phase heading, so a learner answers after recording evidence.
AFTER_EVIDENCE = {
    'ARES-L-DJERANP2': ('Your turn: calculate the area left', 'Measure, label and calculate area left. Check cap geometry.'),
    'ARES-L-1AYAPXFM': ('Check one model with your partner', 'Model and check four RN6 records. Check the tank expression.'),
    'ARES-L-QE6S66F0': ('Your turn: record what you saw', 'Watch, record the three results and check the lipid controls.'),
    'ARES-L-5TVRYJTT': ('Set up the raw record', 'Plan both comparisons and set up records. Check the quantities measured.'),
    'ARES-L-EAGR7Y2P': ('PT9: Compare total loss with loss per area', 'Calculate and compare both rates. Check water-loss benefits and costs.'),
    'ARES-L-M7FT2995': ('Map the one-celled case', 'Build the CL9 maps and the one-celled case. Check organelle placement.'),
}
REMOVED = {
    'ARES-L-T796XDM9': 'Use the leaf features to explain midday wilting.',
    'ARES-L-R85VGDGA': 'Write a claim, evidence and reasoning about the limiting factor.',
    'ARES-L-MTW7ZE2K': 'Write a paragraph comparing low light and mineral shortage.',
}


def phase_rows(spec, phase, description):
    rows = spec['glance']['rows']
    for index, row in enumerate(rows):
        if row['group'] == phase:
            break
    else:
        raise ValueError(f'Missing glance row for {phase}')
    minutes = sum(sl['minutes'] for sl in spec['slides'] if sl['phase'] == phase)
    rows[:] = [row for row in rows if row['group'] != phase]
    rows.insert(index, {'group': phase, 'minutes': minutes, 'what': description})


def change_placement(spec):
    lid = spec['lessonId']
    slides = spec['slides']
    start, end = [i for i, slide in enumerate(slides) if slide.get('cfu')]
    if end != start + 1:
        raise ValueError(f'{lid} does not have one adjacent CFU pair')
    one, two = slides[start:end + 1]
    phase = one['phase']
    if lid in REMOVED:
        receiver = next(s for s in slides[end + 1:] if s['phase'] == phase)
        receiver['minutes'] += one['minutes'] + two['minutes']
        del slides[start:end + 1]
        stop, = [row for row in spec['glance']['rows'] if row['group'] == phase and 'STOP' in row['what']]
        stop['what'] = REMOVED[lid]
        return
    anchor, description = AFTER_EVIDENCE[lid]
    # The existing returned minute already belongs to a substantive slide. Keep
    # that slide's time and remove the old association when moving the pair.
    two['cfu'].pop('returned', None)
    del slides[start:end + 1]
    target, = [i for i, slide in enumerate(slides) if slide['title'] == anchor]
    one['phase'] = two['phase'] = 'observe'
    slides[target + 1:target + 1] = [one, two]
    minute, = cfu_data.stop_minutes(spec)
    if phase != 'observe':
        prior = ' '.join(row['what'] for row in spec['glance']['rows'] if row['group'] == phase and 'STOP' not in row['what'])
        if lid == 'ARES-L-QE6S66F0':
            prior = 'Compare controls and explain what the report can claim.'
        phase_rows(spec, phase, prior)
    phase_rows(spec, 'observe', f'STOP at minute {minute}. {description}')


def slide_count(deck):
    with ZipFile(deck) as archive:
        return len(numbered(archive, SLIDE))


def cfu_changes(old, new, first):
    def by_id(spec):
        return {(sl['cfu']['id'], sl['cfu']['part']):
                {'slide': i, 'phase': sl['phase'], 'content': sl['cfu'], 'notes': sl['notes']['ordered']}
                for i, sl in enumerate(spec['slides'], first) if sl.get('cfu')}
    a, b = by_id(old), by_id(new)
    return [{'CFU ID': key[0], 'part': key[1], 'before': a.get(key), 'after': b.get(key)}
            for key in sorted(a.keys() | b.keys()) if a.get(key) != b.get(key)]


def build(path):
    rel = path.relative_to(BASELINE)
    subject, unit = rel.parts[:2]
    lesson = int(path.name[1:].split('.')[0])
    live_deck, = (DECK_ROOT / subject / unit).glob(f'*_L{lesson}_*.pptx')
    data = data_for(subject, unit)
    old = json.loads(path.read_text())
    spec = deepcopy(old)
    lid = spec['lessonId']
    candidates = cfu_data.cfus_for(lid)
    expected = [c for c in candidates if not cfu_data.holds(c)]
    if lid in REMOVED or lid in AFTER_EVIDENCE:
        change_placement(spec)
    if not cfu_data.refresh_in_place(spec, candidates):
        raise ValueError(f'{rel}: unreconciled CFU placement')
    if sum(s['minutes'] for s in spec['slides']) != sum(s['minutes'] for s in old['slides']):
        raise ValueError(f'{rel}: lesson duration changed')
    original_deck, = (ROOT / 'data/outputs/presentations_grade10/Grade10' / subject / unit).glob(f'*_L{lesson}_*.pptx')
    first = slide_count(original_deck) - len(old['slides'])
    receipt = {'source': P1, 'unit': f'{subject}/{unit}', 'lesson': lesson, 'lessonId': lid,
               'cfu_changes': cfu_changes(old, spec, first)}
    if old['glance']['rows'] != spec['glance']['rows']:
        receipt['glance'] = {'before': old['glance']['rows'], 'after': spec['glance']['rows']}
        receipt['phase_slide_timing'] = {key: [(s['title'], s['phase'], s['minutes']) for s in doc['slides']]
                                         for key, doc in [('before', old), ('after', spec)]}
    if spec == json.loads((SPEC_ROOT / rel).read_text()):
        _, problems = check_deck(live_deck, spec, expected)
        if not problems:
            return receipt if spec != old else None
    # Build a matched PPTX and Word notes in a temporary directory. Check the
    # actual files before replacing the staging copy. Other handouts are reused
    # from saved specs and receive no new authored content here.
    with TemporaryDirectory(dir=DECK_ROOT) as temp:
        tmp = Path(temp)
        deck = tmp / live_deck.name
        sp = tmp / path.name
        aids_name = live_deck.stem + '_aids'
        a = path.with_name(path.name.replace('.spec.json', '.aids.json'))
        if not a.is_file():
            raise ValueError(f'{rel}: missing saved aids spec')
        sp.write_text(json.dumps(spec, indent=1, ensure_ascii=False) + '\n')
        result = subprocess.run(['node', 'generators/presentations/build_deck.js', data, str(lesson), sp, deck],
                                cwd=ROOT, capture_output=True, text=True)
        if not deck.is_file():
            raise ValueError(f'{rel}: deck build failed: {result.stdout}\n{result.stderr}')
        subprocess.run(['node', 'generators/presentations/build_aids.js', data, str(lesson), sp, a, tmp / aids_name],
                       cwd=ROOT, check=True, capture_output=True, text=True)
        _, issues = check_deck(deck, spec, expected)
        if issues:
            raise ValueError(f'{rel}: {issues}')
        receipt['build_messages'] = [line for line in result.stdout.splitlines() if line.startswith(('ERROR', 'WARNING'))]
        for aid in (tmp / aids_name).iterdir():
            aid.replace(live_deck.parent / aids_name / aid.name)
        sp.replace(SPEC_ROOT / rel)
        deck.with_suffix('.layout.json').replace(live_deck.with_suffix('.layout.json'))
        deck.replace(live_deck)
    return receipt


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--receipt', type=Path, required=True)
    parser.add_argument('--jobs', type=int, default=8)
    args = parser.parse_args()
    paths = sorted(BASELINE.glob('*/*/L*.spec.json'))
    if len(paths) != 771 or len(list(DECK_ROOT.glob('*/*/*.pptx'))) != 771:
        parser.error('Expected a complete baseline and staging copy of 771 lessons')
    cfu_data.cfus_for('')  # Load the shared placement and CFU caches before starting workers.
    counts = Counter()
    with args.receipt.open('w') as audit, ThreadPoolExecutor(max_workers=args.jobs) as pool:
        work = [(path, pool.submit(build, path)) for path in paths]
        for path, pending in work:
            try:
                row = pending.result()
            except Exception as error:
                counts['failed'] += 1
                print(f'FAIL {path.relative_to(BASELINE)}: {error}', flush=True)
                continue
            counts['rebuilt' if row else 'verified identical'] += 1
            if row:
                audit.write(json.dumps(row, ensure_ascii=False) + '\n')
                audit.flush()
        print(dict(counts), flush=True)
    return bool(counts['failed'])


if __name__ == '__main__':
    sys.exit(main())
