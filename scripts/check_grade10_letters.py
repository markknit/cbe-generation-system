#!/usr/bin/env python3
"""Verify rendered CFUs and packaged pre/post assessments against a P1 Git revision."""

import argparse
from collections import Counter
from hashlib import sha1
import json
from pathlib import Path
import re
import subprocess
import sys
import unicodedata
from xml.etree import ElementTree as ET
from zipfile import ZipFile

from package_decks import latest_prepost
from stamp_ids import data_for, ids_for

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'src'))
import cfu_data

A = '{http://schemas.openxmlformats.org/drawingml/2006/main}'
W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
ANSWER = 'PART 1 OF 2: ANSWER'
REASON = 'PART 2 OF 2: REASON'
SLIDE = re.compile(r'ppt/slides/slide(\d+)\.xml$')
NOTES = re.compile(r'ppt/notesSlides/notesSlide(\d+)\.xml$')
PREPOST_DOCUMENT = re.compile(r'_(?:QuestionBooklet|AnswerSheet|TeacherGuide(?:_Core)?)_v\d+\.(?:docx|pdf)$')


def p1_blobs(revision, *paths):
    rows = subprocess.check_output(['git', 'ls-tree', '-rz', revision, '--', *paths], cwd=ROOT)
    return {path.decode(): info.split()[2].decode()
            for row in rows.split(b'\0') if row for info, path in [row.split(b'\t', 1)]}


def git_blob(data):
    return sha1(f'blob {len(data)}\0'.encode() + data).hexdigest()


def paragraphs(xml, namespace):
    return [''.join(t.text or '' for t in p.iter(namespace + 't')).strip()
            for p in ET.fromstring(xml).iter(namespace + 'p')]


def numbered(archive, pattern):
    return {int(match[1]): name for name in archive.namelist() if (match := pattern.fullmatch(name))}


def docx_paragraphs(path):
    with ZipFile(path) as archive:
        return paragraphs(archive.read('word/document.xml'), W)


def note_items(rows):
    return [item for _, items in rows for item in items]


def check_deck(deck, spec, expected):
    """Return the CFU part count and specific issues in this deck and notes copy."""
    problems = []
    want = {c['id']: c for c in expected}
    parts = [(sl, sl['cfu']) for sl in spec['slides'] if sl.get('cfu')]
    if Counter((c['id'], c['part']) for _, c in parts) != Counter((key, part) for key in want for part in (1, 2)):
        problems.append('spec CFU IDs/parts differ from the P1 placement plan')
    teacher = docx_paragraphs(deck.with_suffix('').with_name(deck.stem + '_aids') /
                              f'Lesson{re.search(r"_L(\d+)_", deck.name)[1]}_TeacherNotes.docx')
    printed_blocks = []
    for idx, line in enumerate(teacher):
        if line == 'Check for understanding' and idx and ' · ' in teacher[idx - 1]:
            end = next((n for n in range(idx + 1, len(teacher))
                        if re.match(r'^(Predict|Observe|Explain|Driving Question Board|Model Building) · ', teacher[n])), len(teacher))
            printed_blocks.append(teacher[idx + 1:end])
    if len(printed_blocks) != len(parts):
        problems.append(f'{len(printed_blocks)} CFU blocks in teacher notes, expected {len(parts)}')
    with ZipFile(deck) as archive:
        slides, notes = numbered(archive, SLIDE), numbered(archive, NOTES)
        rendered = []
        for num, member in sorted(slides.items()):
            text = paragraphs(archive.read(member), A)
            if ANSWER in text or REASON in text:
                rendered.append((num, text))
        if len(rendered) != len(parts):
            problems.append(f'{len(rendered)} CFU slides in the deck, expected {len(parts)}')
        for index, ((sl, recorded), (num, text)) in enumerate(zip(parts, rendered)):
            c = want.get(recorded['id'])
            if c is None:
                problems.append(f'slide {num}: unexpected CFU {recorded["id"]}')
                continue
            label = f'slide {num} {c["id"]} part {recorded["part"]}'
            part = recorded['part']
            expected_notes = cfu_data.part_slides(sl, c)[part - 1]['notes']['ordered']
            for field in ('question', 'options', 'answer'):
                if recorded[field] != c[field]:
                    problems.append(f'{label}: spec {field} differs from P1')
            if c['question'] not in text or (ANSWER if part == 1 else REASON) not in text:
                problems.append(f'{label}: rendered question or part differs from P1')
            body = paragraphs(archive.read(notes[num]), A)
            if part == 1:
                letters = [(line, text[i + 1]) for i, line in enumerate(text[:-1]) if line in 'ABCD' and len(line) == 1]
                if letters != list(zip('ABCD', c['options'])):
                    problems.append(f'{label}: rendered option order or wording differs from P1')
                marker = re.compile(r'^•?\s*([A-D]) \(([^)]+)\):')
                codes = {m[1]: m[2] for line in body if (m := marker.match(line))}
                if codes != {wrong['opt']: wrong['code'] for wrong in c['wrong']}:
                    problems.append(f'{label}: rendered wrong-option codes differ from P1')
                keys = [line for line in body if re.search(r'Correct answer: [A-D]\b', line)]
                if len(keys) != 1 or not re.search(rf'Correct answer: {c["answer"]}\b', keys[0]):
                    problems.append(f'{label}: rendered answer letter differs from P1')
            if sl['notes'].get('ordered') != expected_notes:
                problems.append(f'{label}: spec notes differ from P1')
            items = note_items(expected_notes)
            if any('• ' + item not in body for item in items):
                problems.append(f'{label}: native speaker notes differ from P1')
            if index < len(printed_blocks) and any(item not in printed_blocks[index] for item in items):
                problems.append(f'{label}: Word teacher notes differ from P1')
    return len(parts), problems


def check_pdf(path, expected):
    """Match the PDF pages and the letter printed beside the correct P1 option."""
    def compact(text):
        # Poppler can wrap at a hyphen, detach a prime or space out point names.
        return ''.join(unicodedata.normalize('NFC', text).replace('\u00ad', '').replace('′', '').split())

    def pages(mode):
        return subprocess.check_output(['pdftotext', mode, path, '-'], text=True).split('\f')

    raw = pages('-raw')
    answer_pages = [i for i, page in enumerate(raw) if ANSWER in page]
    reason_pages = [i for i, page in enumerate(raw) if REASON in page]
    if len(answer_pages) != len(expected) or len(reason_pages) != len(expected):
        return ['PDF answer/reason page counts differ from P1']
    layout = None

    def contains(index, want):
        nonlocal layout
        if compact(want) in compact(raw[index]):
            return True
        if layout is None:
            layout = pages('-layout')
        return compact(want) in compact(layout[index])

    problems = []
    for question, answer_page, reason_page in zip(expected, answer_pages, reason_pages):
        stem = question['question']
        if not contains(answer_page, stem) or not contains(reason_page, stem):
            problems.append(f'{question["id"]}: PDF stem differs from P1')
        for letter, option in zip('ABCD', question['options']):
            if not contains(answer_page, f'{letter} {option}'):
                problems.append(f'{question["id"]}: PDF option {letter} differs from P1')
        # The default PDF glyph ordering can detach prime symbols from the point names.
        if (raw[answer_page].count('′') != sum(t.count('′') for t in [stem, *question['options']])
                or raw[reason_page].count('′') != stem.count('′')):
            problems.append(f'{question["id"]}: PDF prime glyph count differs from P1')
    return problems


def packet_checks(root, units, authority, p1_root=ROOT):
    count, problems = 0, []
    for subject, sub in units:
        meta = json.loads(Path(data_for(subject, sub, root=p1_root, strict=True)).read_text())['META']
        source = latest_prepost(meta['subject'], meta['substrand_name'], p1_root / 'data/pre_post_assessments')
        if not source:
            problems.append(f'{subject}/{sub}: no current P1 pre/post source')
            continue
        prefix = Path(source).relative_to(p1_root).as_posix() + '/'
        expected = {path.removeprefix(prefix): oid for path, oid in authority.items()
                    if path.startswith(prefix) and PREPOST_DOCUMENT.search(path)}
        if not expected:
            problems.append(f'{subject}/{sub}: no current P1 pre/post source')
            continue
        has_core = any('_TeacherGuide_Core_' in name for name in expected)
        expected = {name: oid for name, oid in expected.items()
                    if 'BuildLog' not in name and not (has_core and '_TeacherGuide_v' in name)
                    and not (subject in ('Maths', 'Mathematics') and '_Essential_' in name)}
        folder = root / subject / sub / 'Pre_Post_Tests'
        if not folder.is_dir():
            folder = root / subject / sub / 'PrePost_Exam'
        files = sorted(p for p in folder.rglob('*') if p.is_file())
        actual = {p.name: p for p in files}
        if len(files) != len(actual):
            problems.append(f'{subject}/{sub}: duplicate pre/post filenames')
        if actual.keys() != expected.keys():
            problems.append(f'{subject}/{sub}: pre/post files missing or extra: {sorted(actual.keys() ^ expected.keys())}')
        for name in expected.keys() & actual.keys():
            count += 1
            if git_blob(actual[name].read_bytes()) != expected[name]:
                problems.append(f'{subject}/{sub}/{name}: pre/post copy differs from P1')
    return count, problems


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--revision', required=True)
    parser.add_argument('--tag', default='grade10')
    parser.add_argument('--packet', type=Path)
    parser.add_argument('--p1-root', type=Path, default=ROOT)
    parser.add_argument('--pdfs', action='store_true', help='also compare the printed CFU questions and options in every deck PDF')
    parser.add_argument('--unit', action='append', default=[])
    parser.add_argument('--json', type=Path)
    args = parser.parse_args()
    p1_root = args.p1_root.resolve()
    cfu_data.DIR = str(p1_root / 'data/cfu_pilot_2026-12-06/substrands')
    plan = Path(cfu_data.PLAN).relative_to(ROOT)
    cfu_data.PLAN = str(p1_root / plan)
    authoritative = p1_blobs(args.revision, 'data/cfu_pilot_2026-12-06/substrands',
                             'data/pre_post_assessments', str(plan))
    source_paths = [*Path(cfu_data.DIR).glob('*.json'), Path(cfu_data.PLAN)]
    problems = [str(path.relative_to(p1_root)) + ': local CFU input differs from P1' for path in source_paths
                if git_blob(path.read_bytes()) != authoritative.get(path.relative_to(p1_root).as_posix())]
    official_cfupaths = {name for name in authoritative if name.startswith('data/cfu_pilot_2026-12-06/substrands/')}
    problems.extend(f'{name}: missing local CFU file' for name in official_cfupaths if not (p1_root / name).is_file())
    specs = ROOT / 'data' / f'presentations_specs_{args.tag}'
    output = ROOT / 'data/outputs' / f'presentations_{args.tag}' / 'Grade10'
    totals = Counter()
    units = set()
    for path in sorted(specs.glob('*/*/L*.spec.json')):
        subject, sub = path.parts[-3:-1]
        if args.unit and f'{subject}/{sub}' not in args.unit:
            continue
        lesson = int(path.name[1:].split('.')[0])
        unit_id, lesson_id = ids_for(data_for(subject, sub, root=p1_root, strict=True), lesson)
        units.add((subject, sub))
        decks = list((output / subject / sub).glob(f'*_L{lesson}_*.pptx'))
        if len(decks) != 1:
            problems.append(f'{subject}/{sub} L{lesson}: {len(decks)} decks, expected 1')
            continue
        spec = json.loads(path.read_text())
        if (spec.get('unitId'), spec.get('lessonId')) != (unit_id, lesson_id):
            problems.append(f'{path.relative_to(specs)}: incorrect unit or lesson ID')
        expected = [c for c in cfu_data.cfus_for(lesson_id) if not cfu_data.holds(c)]
        totals['decks'] += 1
        totals['CFUs'] += len(expected)
        try:
            num, issues = check_deck(decks[0], spec, expected)
            totals['CFU slides'] += num
            if args.pdfs:
                pdf = decks[0].with_suffix('.pdf')
                ordered = {c['id']: c for c in expected}
                parts = (s['cfu'] for s in spec['slides'] if s.get('cfu') and s['cfu']['part'] == 1)
                pdf_issues = check_pdf(pdf, [ordered[part['id']] for part in parts])
                issues.extend(pdf_issues)
                totals['CFU PDF pages checked'] += num
            problems.extend(f'{path.relative_to(specs)}: {issue}' for issue in issues)
        except (OSError, ValueError, KeyError, subprocess.CalledProcessError) as e:
            problems.append(f'{path.relative_to(specs)}: {e}')
    if args.packet:
        count, issues = packet_checks(args.packet, units, authoritative, p1_root)
        totals['pre/post copies'] = count
        problems.extend(issues)
    totals['units'] = len(units)
    if not units:
        problems.append('No units matched')
    report = {'P1 revision': args.revision, **totals, 'mismatches': len(problems), 'problems': problems}
    if args.json:
        args.json.write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps({k: v for k, v in report.items() if k != 'problems'}, indent=2))
    for problem in problems[:20]:
        print(problem)
    return bool(problems)


if __name__ == '__main__':
    sys.exit(main())
