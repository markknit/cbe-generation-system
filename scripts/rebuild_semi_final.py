#!/usr/bin/env python3
"""Rebuild reviewed P2 specs using a clean, pinned P1 checkout. No authoring calls."""

import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import pdfstamp
from check_grade10_letters import SLIDE, numbered
from stamp_ids import data_for

ROOT = Path(__file__).resolve().parents[1]


def command(*args, cwd=ROOT, env=None, allowed=(0,)):
    result = subprocess.run(args, cwd=cwd, env=env, capture_output=True, text=True, timeout=300)
    if result.returncode not in allowed:
        raise RuntimeError(f'{args[0]} {args[1]} ({result.returncode})\n{result.stdout}{result.stderr}')
    return result.stdout


def export(documents, out, profile):
    command('soffice', f'-env:UserInstallation={profile.as_uri()}', '--headless', '--convert-to',
            'pdf', '--outdir', out, *documents)
    pdfs = [out / doc.with_suffix('.pdf').name for doc in documents]
    for pdf in pdfs:
        if not pdf.is_file():
            raise RuntimeError(f'LibreOffice did not export {pdf.name}')
    return pdfs


def verify_export(pdf, footer, urls, expected_pages=None):
    raw = command('pdftotext', '-layout', pdf, '-')
    pages = raw.removesuffix('\f').split('\f')
    if not pages or (expected_pages is not None and len(pages) != expected_pages):
        raise ValueError(f'{pdf.name}: wrong page count ({len(pages)} vs {expected_pages})')
    if any(footer not in ' '.join(page.split()) for page in pages):
        raise ValueError(f'{pdf.name}: missing exact footer on page(s) '
                         f'{[i for i, p in enumerate(pages, 1) if footer not in " ".join(p.split())]}')
    annotations = command('pdfinfo', '-url', pdf).splitlines()[1:]
    links = {(int(fields[0]), fields[-1]) for line in annotations if (fields := line.split()) and fields[0].isdigit()}
    if not {(page, url) for page in range(1, len(pages) + 1) for url in urls} <= links:
        raise ValueError(f'{pdf.name}: missing linked footer on one or more pages')
    return len(pages)


def rebuild(spec, data, deck_name, target, env, footer, urls):
    number = int(spec.name[1:].split('.')[0])
    aids = spec.with_name(f'L{number}.aids.json')
    target.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(prefix=f'.L{number}-', dir=target) as folder:
        scratch = Path(folder)
        deck = scratch / deck_name
        aid_dir = scratch / (deck.stem + '_aids')
        build = command('node', 'generators/presentations/build_deck.js', data, str(number), spec, deck,
                        env=env, allowed=(0, 1))
        command('node', 'generators/presentations/build_aids.js', data, str(number), spec, aids, aid_dir,
                env=env)
        with ZipFile(deck) as archive:
            slides = numbered(archive, SLIDE)
            seen = sum(b'show="0"' not in archive.read(name)[:600] for name in slides.values())
        pdf, = export([deck], scratch, scratch / 'profile')
        pages = verify_export(pdf, footer, urls, seen)
        pdfstamp.stamp(pdf)
        figures = aid_dir / 'ReferenceFigures.pdf'
        command(sys.executable, 'scripts/ref_figures.py', deck, spec, figures, pdf)
        docs = sorted(aid_dir.glob('*.docx'))
        if not docs:
            raise ValueError(f'{deck_name}: no teacher aids')
        aid_pdfs = export(docs, scratch, scratch / 'profile')
        aid_pages = sum(verify_export(p, footer, urls) for p in aid_pdfs)
        figure_pages = verify_export(figures, footer, urls) if figures.exists() else 0
        destination = target / aid_dir.name
        if destination.exists():
            shutil.rmtree(destination)
        aid_dir.replace(destination)
        for output in (deck, pdf, deck.with_suffix('.layout.json')):
            output.replace(target / output.name)
    return {'deck': str(target / deck_name), 'spec': str(spec), 'data': data, 'lesson': number,
            'slides': len(slides), 'deck_pages': pages, 'aid_documents': len(docs), 'aid_pages': aid_pages,
            'figure_pages': figure_pages, 'layout_errors': [line.strip() for line in build.splitlines() if 'ERROR ' in line]}


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--p1-root', type=Path, required=True)
    ap.add_argument('--revision', required=True)
    ap.add_argument('--source-revision', required=True)
    ap.add_argument('--baseline-tag', required=True)
    ap.add_argument('--tag', required=True)
    ap.add_argument('--part', choices=['changed', 'unchanged', 'all'], default='all')
    ap.add_argument('--jobs', type=int, default=8)
    ap.add_argument('--only', action='append', help='Subject/SubStrand/Ln, for a targeted retry')
    ap.add_argument('--receipt', type=Path, required=True)
    args = ap.parse_args()
    p1 = args.p1_root.resolve()
    if (command('git', 'rev-parse', 'HEAD', cwd=p1)
            != command('git', 'rev-parse', args.revision, cwd=p1)
            or command('git', 'status', '--porcelain', '-uno', cwd=p1)):
        ap.error('P1 checkout must be at the pinned commit with no tracked changes')
    changed = set(command('git', 'diff', '--name-only', args.source_revision, args.revision,
                          '--', 'data/outputs/v2', cwd=p1).splitlines())
    attr = p1 / 'config/attribution.yaml'
    env = {**os.environ, 'ATTRIBUTION_YAML': str(attr)}
    cfg = json.loads(command('node', '-e', 'console.log(JSON.stringify(require("./generators/presentations/lib/attr").deckAttribution()))', env=env))
    if cfg['mode'] != 'draft':
        ap.error('semi-final review requires P1 draft mode')
    urls = {segment['url'] for segment in cfg['segments'] if segment.get('url')}
    specs = ROOT / 'data' / f'presentations_specs_{args.tag}'
    baseline = ROOT / 'data' / f'presentations_specs_{args.baseline_tag}'
    decks = ROOT / 'data/outputs' / f'presentations_{args.tag}' / 'Grade10'
    prior = ROOT / 'data/outputs' / f'presentations_{args.baseline_tag}' / 'Grade10'
    jobs = []
    for folder in sorted(baseline.glob('*/*')):
        subject, unit = folder.relative_to(baseline).parts
        data = data_for(subject, unit, root=p1, strict=True)
        if not data:
            ap.error(f'missing P1 lesson data for {subject}/{unit}')
        modified = Path(data).relative_to(p1).as_posix() in changed
        if args.part != 'all' and modified != (args.part == 'changed'):
            continue
        for original in sorted(folder.glob('L*.spec.json')):
            lesson = int(original.name[1:].split('.')[0])
            if args.only and f'{subject}/{unit}/L{lesson}' not in args.only:
                continue
            source_deck, = (prior / subject / unit).glob(f'*_L{lesson}_*.pptx')
            spec = specs / original.relative_to(baseline)
            spec.parent.mkdir(parents=True, exist_ok=True)
            for suffix in ('spec', 'aids', 'buildlog'):
                source = folder / f'L{lesson}.{suffix}.json'
                target = spec.parent / source.name
                if source.is_file() and not target.exists():
                    shutil.copy2(source, target)
            jobs.append((spec, data, source_deck.name, decks / subject / unit, env, cfg['footer'], urls))
    if not jobs:
        ap.error('no matching lessons')
    completed = Counter()
    with args.receipt.open('a') as out, ThreadPoolExecutor(max_workers=args.jobs) as pool:
        futures = {pool.submit(rebuild, *job): job[0] for job in jobs}
        for future in as_completed(futures):
            spec = futures[future]
            try:
                row = future.result()
                completed['built'] += 1
            except Exception as error:
                row = {'spec': str(spec), 'failure': str(error)}
                completed['failed'] += 1
                print(f'FAIL {spec.relative_to(specs)}: {error}', flush=True)
            out.write(json.dumps(row) + '\n')
            out.flush()
            if sum(completed.values()) % 25 == 0:
                print(f'{sum(completed.values())}/{len(jobs)}: {dict(completed)}', flush=True)
    print(f'{len(jobs)} lessons: {dict(completed)}', flush=True)
    return bool(completed['failed'])


if __name__ == '__main__':
    sys.exit(main())
