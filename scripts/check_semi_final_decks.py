#!/usr/bin/env python3
"""Run the production deck checks on a rebuild receipt and classify baseline findings."""

import argparse
from concurrent.futures import ThreadPoolExecutor
import json
import os
from pathlib import Path
from zipfile import ZipFile

from check_grade10_letters import A, NOTES, SLIDE, numbered, paragraphs
from grade10_checks import cfu_data, lesson_checks

ROOT = Path(__file__).resolve().parents[1]
GATES = {'V', 'TF1', 'RO1', 'RO2', 'FIG', 'ZIP', 'HELD'}


def editorial_text(path):
    with ZipFile(path) as archive:
        return {
            n: [p for p in paragraphs(archive.read(n), A)
                if not (p.startswith('© 2026 SeaVuria') or p.startswith('DRAFT for teacher review:'))]
            for parts in (numbered(archive, SLIDE), numbered(archive, NOTES)) for n in parts.values()
        }


def check(row, edited, prior):
    deck = Path(row['deck'])
    subject, unit = deck.parts[-3:-1]
    key = f'{subject}/{unit}', row['lesson']
    older = prior / subject / unit / deck.name
    spec = ROOT / 'data/presentations_specs_grade10_c365029f' / subject / unit / f'L{row["lesson"]}.spec.json'
    job = {'deck_path': str(deck), 'spec_path': row['spec'], 'data': row['data'], 'lesson': row['lesson'],
           'pdf_path': str(deck.with_suffix('.pdf'))}
    checks = lesson_checks(job)
    if set(checks) != GATES:
        raise ValueError('production check inventory changed')
    differences = {}
    if key not in edited:
        before, after = editorial_text(older), editorial_text(deck)
        mismatched = sorted(n for n in before.keys() | after.keys() if before.get(n) != after.get(n))
        if mismatched:
            differences['source_text'] = mismatched
    if any(checks.values()):
        baseline = lesson_checks({**job, 'deck_path': str(older), 'spec_path': str(spec), 'pdf_path': None})
        for gate, issues in checks.items():
            new = [issue for issue in issues if issue not in baseline[gate]]
            if new:
                differences[gate] = new
    return {'unit': key[0], 'lesson': key[1], 'checks': checks, 'new_findings': differences}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--receipt', type=Path, action='append', required=True)
    parser.add_argument('--edits', type=Path, required=True)
    parser.add_argument('--prior', type=Path, required=True)
    parser.add_argument('--p1-root', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--jobs', type=int, default=10)
    args = parser.parse_args()
    p1 = args.p1_root.resolve()
    os.environ['ATTRIBUTION_YAML'] = str(p1 / 'config/attribution.yaml')
    cfu_data.DIR = str(p1 / Path(cfu_data.DIR).relative_to(ROOT))
    cfu_data.PLAN = str(p1 / Path(cfu_data.PLAN).relative_to(ROOT))
    cfu_data._index()
    edits = [json.loads(line) for line in args.edits.read_text().splitlines()]
    edited = {(row['unit'], row['lesson']) for row in edits}
    rows = {r['deck']: r for path in args.receipt for ln in path.read_text().splitlines()
            if (r := json.loads(ln)).get('deck')}
    with ThreadPoolExecutor(max_workers=args.jobs) as pool, args.out.open('w') as out:
        for i, result in enumerate(pool.map(lambda row: check(row, edited, args.prior), rows.values()), 1):
            out.write(json.dumps(result) + '\n')
            out.flush()
            if i % 50 == 0:
                print(f'{i}/{len(rows)} deck checks', flush=True)
    print(f'{len(rows)} deck checks complete')


if __name__ == '__main__':
    main()
