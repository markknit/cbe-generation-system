#!/usr/bin/env node
/**
 * build_credits.js — Level 1 credits page ("About and Credits"), one per subject
 * package, from config/attribution.yaml (mode-selected text; never hardcoded).
 *
 *   node scripts/build_credits.js [--pdf] [--out <dir>]
 *
 * Writes <out>/<Subject>_Credits.docx (default out: data/outputs/credits) for
 * Biology, Chemistry, Physics, Mathematics, Essential Mathematics and General
 * Science; --pdf also converts each to PDF beside it (LibreOffice).
 * Source wording: MaryMargaret Welch, "Attribution: Final Text for Each Level",
 * 2026-12-15 (Level 1). The subject name is a heading line above the text.
 */
'use strict';
const fs = require('fs');
const path = require('path');
const { execFileSync } = require('child_process');
const { Document, Packer, Paragraph, TextRun } = require('docx');
const { writeOffice } = require('../generators/lib/normalise');
const { creditsParas, attribution } = require('../generators/lib/attribution');

const SUBJECTS = ['Biology', 'Chemistry', 'Physics', 'Mathematics', 'Essential Mathematics', 'General Science'];

async function main() {
  const args = process.argv.slice(2);
  const out = args.includes('--out') ? args[args.indexOf('--out') + 1]
    : path.join(__dirname, '..', 'data', 'outputs', 'credits');
  fs.mkdirSync(out, { recursive: true });
  const files = [];
  for (const subject of SUBJECTS) {
    const children = [
      new Paragraph({ spacing: { after: 120 }, children: [
        new TextRun({ text: `${subject}: About and Credits`, size: 22, font: 'Arial', color: '555555' })] }),
      ...creditsParas(),
    ];
    const doc = new Document({ sections: [{ properties: { page: { size: { width: 12240, height: 15840 },
      margin: { top: 1080, bottom: 1080, left: 1260, right: 1260 } } }, children }] });
    const file = path.join(out, `${subject.replace(/ /g, '_')}_Credits.docx`);
    await writeOffice(file, await Packer.toBuffer(doc));
    files.push(file);
    console.log(`  Saved: ${file}`);
  }
  if (args.includes('--pdf')) {
    execFileSync('soffice', ['--headless', '--convert-to', 'pdf', '--outdir', out, ...files], { stdio: 'inherit' });
  }
  console.log(`Credits pages: ${files.length} (mode ${attribution().mode})`);
}

main().catch(e => { console.error(e); process.exit(1); });
