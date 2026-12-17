#!/usr/bin/env python3
"""Materialise, inventory and verify the two local semi-final delivery variants."""

import argparse
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from hashlib import file_digest
import json
from pathlib import Path
import re
import shutil
from zipfile import ZIP_DEFLATED, ZIP_STORED, ZipFile


TOOL_NAME = re.compile(r'Codex|Claude|Anthropic|OpenAI|ChatGPT|GPT|Sonnet|Opus', re.I)


def check_package_names(paths):
    failures = sorted(path.as_posix() for path in paths
                      if any(TOOL_NAME.search(part) for part in path.parts))
    if failures:
        raise ValueError(f'Package name check: {len(failures)} FAIL\n' + '\n'.join(failures))


def normalise_package_names(tree):
    """Strip the source filename prefix in a writable package staging tree."""
    names = []
    renames = []
    for source in tree.rglob('*'):
        target = source
        if source.is_file() and source.name.startswith('Codex_'):
            name = source.name.removeprefix('Codex_')
            if not name or name in ('.', '..'):
                raise ValueError(f'Invalid package filename after stripping prefix: {source}')
            target = source.with_name(name)
            if target.exists() or target.is_symlink():
                raise ValueError(f'Package filename collision: {source} -> {target}')
            renames.append((source, target))
        names.append(target.relative_to(tree))
    check_package_names(names)
    for source, target in renames:
        source.rename(target)


def digest(path):
    with path.open('rb') as stream:
        return file_digest(stream, 'sha256').hexdigest()


def entries(tree):
    return sorted(p for p in tree.rglob('*') if p.is_file())


def measure(path, tree):
    relative = path.relative_to(tree)
    size = path.stat().st_size
    record = {'path': relative.as_posix(), 'size': size, 'sha256': digest(path)}
    if (len(relative.parts) == 6 and relative.parts[2] == 'Presentations'
            and relative.parent.name == 'Teacher_aids'
            and re.fullmatch(r'Lesson\d+_TeacherNotes\.pdf', path.name)):
        record.update(role='teacherNotesPdf', sizeBytes=size)
    return record


def archive(tree, target, manifest):
    temp = target.with_suffix('.zip.partial')
    with ZipFile(temp, 'w', allowZip64=True) as z:
        for row in manifest:
            path = tree / row['path']
            # OOXML, pictures and PDFs are compressed already. Store them directly.
            comp = ZIP_DEFLATED if path.suffix in ('.html', '.txt', '.json') else ZIP_STORED
            z.write(path, f'{tree.name}/{row["path"]}', compress_type=comp, compresslevel=1)
    with ZipFile(temp) as z:
        actual = {entry.filename: entry.file_size for entry in z.infolist()}
        expected = {f'{tree.name}/{row["path"]}': row['size'] for row in manifest}
        if len(z.infolist()) != len(manifest) or actual != expected:
            raise ValueError(f'{target.name}: archive inventory differs from directory')
        check_package_names(Path(name) for name in actual)
        if bad := z.testzip():
            raise ValueError(f'{target.name}: failed CRC at {bad}')
    temp.replace(target)
    return {'path': str(target), 'size': target.stat().st_size,
            'sha256': digest(target), 'entries': len(manifest), 'testzip': 'PASS',
            'name_failures': 0}


def summarise(manifest):
    subjects = defaultdict(Counter)
    units = defaultdict(set)
    deck_units = defaultdict(set)
    for row in manifest:
        path = Path(row['path'])
        subject = path.parts[0]
        if subject == '_json_for_lesson_editor' or len(path.parts) == 1:
            continue
        if len(path.parts) == 2:
            folder = 'Credits'
        else:
            _, unit, folder = path.parts[:3]
            units[subject].add(unit)
            if folder == 'Presentations':
                deck_units[subject].add(unit)
            if 'Teacher_aids' in path.parts:
                folder = 'Teacher_aids'
        subjects[subject][f'{folder}/{path.suffix[1:]}'] += 1
    return {s: {'units': len(units[s]), 'deck_units': len(deck_units[s]), **dict(sorted(c.items()))}
            for s, c in subjects.items()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('staff', type=Path)
    parser.add_argument('teacher', type=Path)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    staff, teacher, out = (p.resolve() for p in (args.staff, args.teacher, args.out))
    if staff.parent != teacher.parent or staff == teacher or teacher.exists():
        parser.error('the teacher tree must be a new sibling of the staged staff tree')
    check_package_names(Path(p.name) for p in (staff, teacher))
    normalise_package_names(staff)
    records = aid_gaps(staff)
    staff_files = entries(staff)
    forbidden = re.compile(r'build[ _-]?log|_data\.json$|PENDING_P1|(?:^|/)capture/', re.I)
    if any(forbidden.search(p.relative_to(staff).as_posix()) for p in staff_files):
        raise ValueError('staff tree contains an internal file')
    shutil.copytree(staff, teacher, ignore=shutil.ignore_patterns('_json_for_lesson_editor'))
    readme = teacher / 'README.txt'
    readme.write_text(''.join(line for line in readme.read_text().splitlines(keepends=True)
                              if '_json_for_lesson_editor' not in line))
    with ThreadPoolExecutor(max_workers=6) as pool:
        staff_manifest = list(pool.map(lambda p: measure(p, staff), staff_files))
        teacher_manifest = list(pool.map(lambda p: measure(p, teacher), entries(teacher)))
    shared = {row['path']: row for row in staff_manifest if not row['path'].startswith('_json_for_lesson_editor/')}
    actual_shared = {row['path']: row for row in teacher_manifest}
    if (shared.keys() != actual_shared.keys()
            or any(row != actual_shared[key] for key, row in shared.items() if key != 'README.txt')):
        raise ValueError('teacher and staff payloads disagree')
    out.mkdir(parents=True, exist_ok=True)
    (out / 'coverage.json').write_text(json.dumps({'by_subject': summarise(staff_manifest),
        'missing_components': records}, indent=2) + '\n')
    variants = [('staff', staff, staff_manifest), ('teacher', teacher, teacher_manifest)]
    with ThreadPoolExecutor(max_workers=2) as pool:
        jobs = {}
        for label, tree, manifest in variants:
            (out / f'{label}_manifest.json').write_text(json.dumps(manifest, indent=2) + '\n')
            jobs[label] = pool.submit(archive, tree, out / f'{tree.name}.zip', manifest)
        receipts = {label: job.result() for label, job in jobs.items()}
    (out / 'archives.json').write_text(json.dumps(receipts, indent=2) + '\n')
    print(json.dumps(receipts, indent=2))


def aid_gaps(root):
    gaps = {key: [] for key in ('Pre_Post_Tests', 'Quick_Checks', 'CFU')}
    for unit in sorted(p.parent for p in root.glob('*/*/Lesson_plans')):
        for name, choices in gaps.items():
            folder = unit / name
            if not any(path.is_file() for path in folder.rglob('*')):
                choices.append(unit.relative_to(root).as_posix())
                for subdir in sorted((p for p in folder.rglob('*') if p.is_dir()), reverse=True):
                    subdir.rmdir()
                if folder.is_dir():
                    folder.rmdir()
    return gaps


if __name__ == '__main__':
    main()
