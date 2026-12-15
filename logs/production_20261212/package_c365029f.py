"""Build and verify two local Grade 10 review archives from the c365029f staging tree."""

from collections import Counter
from concurrent.futures import ThreadPoolExecutor
import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import re
import subprocess
import sys

import package_part2_095127 as prior
from stage_c365029f_letters import DECK_ROOT, ROOT, TAG
from check_grade10_letters import docx_paragraphs

OUT = ROOT / 'data/outputs'
PACKET = OUT / f'presentations_{TAG}_package'
EVIDENCE = DECK_ROOT.parent / 'evidence'


def spot_check(decks):
    def compact(text):
        return ' '.join(text.split())

    found, seen = [], set()
    rows = [json.loads(line) for line in (EVIDENCE / 'cfu_changes_verified.jsonl').read_text().splitlines()]
    for row in rows:
        unit, lesson = row['unit'], row['lesson']
        if unit in seen:
            continue
        for delta in row['cfu_changes']:
            before, after = delta['before'], delta['after']
            if delta['part'] != 1 or not before or not after:
                continue
            old, new = before['content'], after['content']
            if old['answer'] == new['answer'] or old['question'] != new['question']:
                continue
            deck = decks[unit, lesson]
            data = subprocess.check_output(['pdftotext', '-raw', str(deck.with_suffix('.pdf')), '-'], text=True)
            question = compact(new['question'])
            pages = [compact(page) for page in data.split('\f') if 'PART 1 OF 2: ANSWER' in compact(page)]
            matching = [page for page in pages if question in page]
            if len(matching) != 1:
                continue
            option = compact(new['options']['ABCD'.index(new['answer'])])
            assert f'{new["answer"]} {option}' in matching[0], (unit, lesson, option)
            assert f'{old["answer"]} {option}' not in matching[0], (unit, lesson, 'old letter')
            key = next(line for label, lines in after['notes'] if label == 'LOOK FOR' for line in lines)
            printed = docx_paragraphs(deck.parent / 'Teacher_aids' / f'Lesson{lesson}_TeacherNotes.docx')
            assert key in printed, (unit, lesson, key)
            found.append({'unit': unit, 'lesson': lesson, 'id': delta['CFU ID'], 'old': old['answer'],
                          'new': new['answer'], 'pptx_slide': after['slide'], 'pdf': 'PASS', 'teacher_notes': 'PASS'})
            seen.add(unit)
            break
        if len(found) == 10:
            return found
    raise ValueError(f'Only {len(found)} of 10 changed letters verified in PDF and teacher notes')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--supersede', action='store_true', help='retain the earlier review snapshot and reuse its matching PDFs')
    args = parser.parse_args()
    variants = [(OUT / f'presentations_{TAG}_package.zip', 'presentations_grade10_package', False),
                (OUT / f'presentations_{TAG}_teacher_package.zip', 'Teacher_package', True)]
    if args.supersede:
        stamp = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')
        backup = OUT / '_superseded_zips' / f'{TAG}_{stamp}'
        backup.mkdir(parents=True)
        if PACKET.exists():
            prior.OLD = backup / PACKET.name
            PACKET.rename(prior.OLD)
        for path, _, _ in variants:
            if path.exists():
                path.rename(backup / path.name)
    assert not PACKET.exists(), PACKET
    prior.STAGE = PACKET
    with (EVIDENCE / 'package_build.log').open('w') as log:
        subprocess.run([sys.executable, 'scripts/package_decks.py', '--tag', TAG, '--no-pdf', '--out', str(PACKET)],
                       cwd=ROOT, stdout=log, stderr=subprocess.STDOUT, check=True)
    verify = EVIDENCE / 'letter_and_prepost_integrity.json'
    subprocess.run([sys.executable, 'scripts/check_grade10_letters.py', '--revision', 'c365029f', '--tag', TAG,
                    '--packet', PACKET, '--json', verify], cwd=ROOT, check=True)
    decks = {}
    for deck in sorted(PACKET.glob('*/*/Presentations/*/*.pptx')):
        subject, sub = deck.relative_to(PACKET).parts[:2]
        n = int(re.search(r'_L(\d+)_', deck.name)[1])
        key = (f'{subject}/{sub}', n)
        assert key not in decks
        assert (deck.parent / 'Teacher_aids' / f'Lesson{n}_TeacherNotes.docx').is_file(), deck
        decks[key] = deck
    assert len(decks) == 771 and len({unit for unit, _ in decks}) == 73
    ids = [json.loads(p.read_text()) for p in (PACKET / '_json_for_lesson_editor').glob('*/*/*.ids.json')]
    assert len({item['lessonId'] for item in ids}) == len(ids) == 771
    assert len({item['unitId'] for item in ids}) == 73
    print('771 matched lesson decks and teacher notes across 73 units.', flush=True)
    with ThreadPoolExecutor(max_workers=8) as workers:
        rendered = Counter(workers.map(prior.render_pdf, decks.values()))
    print(dict(rendered), flush=True)
    spots = spot_check(decks)
    (EVIDENCE / 'package_letter_spots.json').write_text(json.dumps(spots, indent=2) + '\n')
    reports = {}
    with ThreadPoolExecutor(max_workers=2) as workers:
        jobs = [(path, workers.submit(prior.build_zip, path, name, teacher)) for path, name, teacher in variants]
        for path, result in jobs:
            reports[str(path.relative_to(ROOT))] = result.result()
    integrity = json.loads(verify.read_text())
    report = {'decks': len(decks), 'pdfs': sum(rendered.values()), 'teacher_notes': len(decks), 'units': 73,
              'renders': dict(rendered), 'archives': reports, 'letter_spots': spots,
              'CFUs': integrity['CFUs'], 'CFU slides': integrity['CFU slides'],
              'pre/post copies': integrity['pre/post copies'], 'mismatches': integrity['mismatches']}
    (EVIDENCE / 'package_verification.json').write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
