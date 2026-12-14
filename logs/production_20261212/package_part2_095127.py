"""Stage the final Grade 10 packages and promote them after both ZIPs pass CRC."""
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from hashlib import file_digest
import json
from pathlib import Path
import shutil
import subprocess
import sys
from zipfile import ZIP_DEFLATED, ZipFile


ROOT = Path.cwd()
OUT = ROOT / 'data/outputs'
OLD = OUT / 'presentations_grade10_package'
STAGE = OUT / 'presentations_grade10_package_095127_staging'
BACKUP = OUT / '_superseded_zips/grade10_095127_previous'
LOG = ROOT / 'logs/production_20261212'
EXPECTED_LESSONS = 771
EXPECTED_UNITS = 73
KICD_RESULTS = LOG / 'part2_kicd_receipt.json'

sys.path[:0] = [str(ROOT / 'scripts')]
from package_decks import to_pdf


def digest(path):
    with path.open('rb') as f:
        return file_digest(f, 'sha256').hexdigest()


def render_pdf(deck):
    relative = deck.relative_to(STAGE)
    previous = OLD / relative
    if not previous.exists():
        renamed = {tuple(Path(item['new']).parts): Path(item['old'])
                   for item in json.loads(KICD_RESULTS.read_text())['moves']}
        old = renamed.get(relative.parts[:2])
        if old is not None:
            previous = OLD / old / Path(*relative.parts[2:])
    previous_pdf = previous.with_suffix('.pdf')
    if previous_pdf.is_file() and previous.is_file() and digest(previous) == digest(deck):
        shutil.copy2(previous_pdf, deck.with_suffix('.pdf'))
        return 'reused identical deck PDF'
    assert to_pdf(str(deck), str(deck.parent)), relative
    return 'converted with LibreOffice'


def build_zip(zip_path, root_name, teacher_only):
    files = sorted(p.relative_to(STAGE) for p in STAGE.rglob('*') if p.is_file())
    files = [Path('README.txt')] + [f for f in files if f.name != 'README.txt']
    if teacher_only:
        files = [f for f in files if f.parts[0] != '_json_for_lesson_editor']
    with ZipFile(zip_path, 'w', ZIP_DEFLATED) as archive:
        for file in files:
            archive.write(STAGE / file, f'{root_name}/{file.as_posix()}')
    with ZipFile(zip_path) as archive:
        names = archive.namelist()
        assert len(names) == len(set(names)) == len(files)
        assert archive.testzip() is None, zip_path
        lesson_decks = [n for n in names if '/Presentations/' in n and n.endswith('.pptx')]
        assert len(lesson_decks) == EXPECTED_LESSONS
        name_set = set(names)
        assert all(n[:-5] + '.pdf' in name_set for n in lesson_decks)
        moved = json.loads(KICD_RESULTS.read_text())['moves']
        verified = {}
        for result in moved:
            old, new = Path(result['old']), Path(result['new'])
            assert not any(old.name in name.split('/') for name in names), old
            actual = sum(tuple(name.split('/')[1:3]) == new.parts for name in lesson_decks)
            assert actual == len(result['lessons']), (new, actual)
            verified[str(new)] = actual
        assert ('_json_for_lesson_editor' in {name.split('/')[1] for name in names}) is not teacher_only
    return {'bytes': zip_path.stat().st_size, 'sha256': digest(zip_path), 'entries': len(names),
            'testzip': 'PASS', 'lessons_by_subject': dict(Counter(n.split('/')[1] for n in lesson_decks)),
            'kicd_paths': verified}


def main():
    assert not STAGE.exists() and not BACKUP.exists()
    with (LOG / 'part2_package_build.txt').open('w') as log:
        subprocess.run([sys.executable, 'scripts/package_decks.py', '--tag', 'grade10', '--no-pdf', '--out', str(STAGE)], stdout=log, stderr=subprocess.STDOUT, check=True)
    decks = sorted(p for p in STAGE.glob('*/*/Presentations/*/*.pptx'))
    assert len(decks) == EXPECTED_LESSONS, len(decks)
    assert all(any((p.parent / 'Teacher_aids').glob('*TeacherNotes.docx')) and
               any((p.parent.parent.parent / 'PrePost_Exam').glob('*.docx')) for p in decks)
    editor = STAGE / '_json_for_lesson_editor'
    ids = [json.loads(p.read_text()) for p in editor.glob('*/*/*.ids.json')]
    lesson_ids = {item['lessonId'] for item in ids}
    assert None not in lesson_ids and len(ids) == len(lesson_ids) == EXPECTED_LESSONS
    assert len({item['unitId'] for item in ids}) == EXPECTED_UNITS
    assert Counter((p.parts[-5], p.parts[-4], p.name) for p in decks) == Counter(
        (p.parts[-3], p.parts[-2], json.loads(p.read_text())['deck']) for p in editor.glob('*/*/*.ids.json'))
    print(f'{len(decks)} unique lesson decks and teacher aid sets across {EXPECTED_UNITS} units.', flush=True)
    with ThreadPoolExecutor(max_workers=6) as workers:
        rendered = Counter(workers.map(render_pdf, decks))
    print(dict(rendered), flush=True)
    variants = [(OUT / 'presentations_grade10_package.zip', 'presentations_grade10_package', False),
                (OUT / 'presentations_grade10_teacher_package.zip', 'Teacher_package', True)]
    output = {}
    ready = []
    with ThreadPoolExecutor(max_workers=2) as pool:
        for final, root_name, teacher_only in variants:
            staging = final.with_suffix('.zip.part2-staging')
            ready.append((final, staging, pool.submit(build_zip, staging, root_name, teacher_only)))
        for final, staging, work in ready:
            output[final.name] = work.result()
    BACKUP.mkdir()
    for previous in [OLD, *[entry[0] for entry in ready]]:
        shutil.move(previous, BACKUP / previous.name)
    shutil.move(STAGE, OLD)
    for final, staging, _ in ready:
        staging.rename(final)
    (LOG / 'part2_package_verification.json').write_text(json.dumps({'unique_lesson_ids': len(lesson_ids), 'units': EXPECTED_UNITS, 'pdf': rendered, 'archives': output}, indent=2) + '\n')
    print(json.dumps(output, indent=2))


if __name__ == '__main__':
    main()
