#!/usr/bin/env node
/**
 * ids.js — permanent unit / lesson IDs (coordination issue 23, contract R2).
 * See generators/lib/lesson_ids.js for the rules and CONTRACT_CHANGELOG.md R2.
 *
 *   node scripts/ids.js mint [stem...] [--write]        mint MISSING IDs only, into generators/data/<stem>_data.js
 *   node scripts/ids.js retire <lessonId> --reason "..." [--into <lessonId>] [--write]
 *   node scripts/ids.js assign <stem> <lessonNumber>=<lessonId>... [--write]   put an EXISTING ID on a lesson that lacks one
 *                                                       (carry-forward after a regeneration, split or merge: explicit, never matched by number)
 *   node scripts/ids.js check [stem...]                 ledger + format + uniqueness (non-zero exit on error)
 *   node scripts/ids.js sync-outputs [stem...] [--write]   copy IDs + schemaVersion from sources into data/outputs/**_data.json
 *   node scripts/ids.js sync-quizzes [stem...] [--write]   stamp unitId/lessonId into *_quiz.json (title must match)
 *   node scripts/ids.js set-version <x.y.z> [--write]   set schemaVersion in sources and outputs
 *   node scripts/ids.js report                          counts
 *
 * Dry run unless --write. `mint` never re-matches existing lessons by number: a lesson that already has a
 * lessonId keeps it; only lessons without one get a new ID. It edits the source text in place (inserting one
 * line per ID) and refuses to write a file unless the re-loaded module is identical to the old one apart
 * from the new ID fields.
 */
'use strict';
const fs = require('fs');
const path = require('path');
const assert = require('assert');
const ids = require('../generators/lib/lesson_ids');

const ROOT = path.join(__dirname, '..');
const DATA_DIR = process.env.IDS_DATA_DIR ? path.resolve(process.env.IDS_DATA_DIR) : path.join(ROOT, 'generators', 'data');   // IDS_DATA_DIR: tests only
const OUT_BASE = path.join(ROOT, 'data', 'outputs');

const argv = process.argv.slice(2);
const cmd = argv[0];
const WRITE = argv.includes('--write');
const flag = n => { const i = argv.indexOf(n); return i >= 0 ? argv[i + 1] : undefined; };
const positional = argv.slice(1).filter((a, i, arr) => !a.startsWith('--') && !(i > 0 && arr[i - 1].startsWith('--') && ['--reason', '--into'].includes(arr[i - 1])));

function stems() {
  const all = fs.readdirSync(DATA_DIR).filter(f => f.endsWith('_data.js')).map(f => f.replace(/_data\.js$/, '')).sort();
  return positional.length && cmd !== 'retire' && cmd !== 'set-version' ? all.filter(s => positional.some(p => s === p || s.startsWith(p))) : all;
}

function evalModule(text, file) {
  const m = { exports: {} };
  new Function('module', 'exports', 'require', text)(m, m.exports, require);
  void file;
  return m.exports;
}
const clone = o => JSON.parse(JSON.stringify(o));
function stripIds(mod) {
  const c = clone(mod);
  if (c.META) delete c.META.unitId;
  for (const l of c.LESSONS || []) delete l.lessonId;
  return c;
}

/** Index of the char after the matching close of the bracket at `open`; string/comment aware. */
function scanBlock(text, open) {
  const stack = [];
  let i = open;
  const lessonStarts = [];
  for (; i < text.length; i++) {
    const c = text[i];
    if (c === '"' || c === "'" || c === '`') {
      const q = c; i++;
      while (i < text.length && text[i] !== q) { if (text[i] === '\\') i++; i++; }
      continue;
    }
    if (c === '/' && text[i + 1] === '/') { while (i < text.length && text[i] !== '\n') i++; continue; }
    if (c === '/' && text[i + 1] === '*') { i = text.indexOf('*/', i + 2) + 1; continue; }
    if (c === '{' || c === '[') {
      if (c === '{' && stack.length === 1 && stack[0] === '[') lessonStarts.push(i);
      stack.push(c);
    } else if (c === '}' || c === ']') {
      stack.pop();
      if (!stack.length) return { end: i + 1, lessonStarts };
    }
  }
  throw new Error('unbalanced brackets');
}

function insertAfterBrace(text, bracePos, line) {
  // indent = whitespace that follows the brace's newline
  const m = /^[ \t]*\r?\n([ \t]*)/.exec(text.slice(bracePos + 1));
  if (!m) throw new Error('object is not multi-line; cannot insert an ID line');
  return `\n${m[1]}${line}`;
}

function planMint(stem, ledger, usedU, usedL) {
  const file = path.join(DATA_DIR, `${stem}_data.js`);
  const text = fs.readFileSync(file, 'utf8');
  const mod = evalModule(text, file);
  const edits = []; // {pos, insert}
  const minted = { unit: null, lessons: [] };

  if (!mod.META || !Array.isArray(mod.LESSONS)) throw new Error('META/LESSONS missing');

  if (!mod.META.unitId) {
    const mm = /(?:\bconst\s+META\s*=|"META"\s*:|\bMETA\s*:)\s*\{/.exec(text);
    if (!mm) throw new Error('cannot find the META object');
    const bracePos = mm.index + mm[0].length - 1;
    const id = ids.newId('U', ledger, usedU); usedU.add(id);
    edits.push({ pos: bracePos + 1, insert: insertAfterBrace(text, bracePos, `"unitId": "${id}",`) });
    minted.unit = id;
  }
  const uid = mod.META.unitId || minted.unit;

  const lm = /(?:\bconst\s+LESSONS\s*=|"LESSONS"\s*:|\bLESSONS\s*:)\s*\[/.exec(text);
  if (!lm) throw new Error('cannot find the LESSONS array');
  const open = lm.index + lm[0].length - 1;
  const { lessonStarts } = scanBlock(text, open);
  if (lessonStarts.length !== mod.LESSONS.length) throw new Error(`found ${lessonStarts.length} lesson objects, module has ${mod.LESSONS.length}`);
  mod.LESSONS.forEach((l, i) => {
    if (l.lessonId) return;
    const id = ids.newId('L', ledger, usedL); usedL.add(id);
    edits.push({ pos: lessonStarts[i] + 1, insert: insertAfterBrace(text, lessonStarts[i], `"lessonId": "${id}",`) });
    minted.lessons.push({ id, number: l.number, title: l.title, index: i });
  });

  edits.sort((a, b) => b.pos - a.pos);
  let out = text;
  for (const e of edits) out = out.slice(0, e.pos) + e.insert + out.slice(e.pos);

  // verification: identical apart from IDs; every lesson has an ID; ids as planned
  const after = evalModule(out, file);
  assert.deepStrictEqual(stripIds(after), stripIds(mod), `${stem}: module changed by more than IDs`);
  assert.ok(after.META.unitId === uid, `${stem}: unitId not applied`);
  after.LESSONS.forEach((l, i) => assert.ok(ids.LESSON_RE.test(l.lessonId || ''), `${stem}: lesson ${i + 1} has no lessonId after mint`));
  for (let i = 0; i < mod.LESSONS.length; i++) {
    if (mod.LESSONS[i].lessonId) assert.strictEqual(after.LESSONS[i].lessonId, mod.LESSONS[i].lessonId);
  }
  return { stem, file, out, changed: edits.length > 0, minted, uid, mod: after };
}

function cmdMint() {
  const ledger = ids.loadLedger();
  const usedU = new Set(), usedL = new Set();
  const plans = [];
  for (const stem of stems()) {
    try { plans.push(planMint(stem, ledger, usedU, usedL)); }
    catch (e) { console.error(`ERROR ${stem}: ${e.message}`); process.exitCode = 1; }
  }
  if (process.exitCode) { console.error('Nothing written (fix the errors above first).'); return; }
  const today = new Date().toISOString().slice(0, 10);
  let nu = 0, nl = 0, files = 0;
  for (const p of plans) {
    if (!p.changed) continue;
    files++;
    if (p.minted.unit) {
      nu++;
      const M = p.mod.META;
      ledger.units[p.minted.unit] = { module: p.stem, subject: M.subject, grade: M.grade, substrand_id: M.substrand_id, substrand_name: M.substrand_name, minted: today, status: 'active' };
    }
    for (const l of p.minted.lessons) {
      nl++;
      ledger.lessons[l.id] = { unitId: p.uid, module: p.stem, number: l.number, title: l.title, minted: today, status: 'active' };
    }
  }
  console.log(`${WRITE ? 'Minting' : 'Would mint'}: ${nu} unit ID(s), ${nl} lesson ID(s) across ${files} of ${plans.length} module(s).`);
  if (!WRITE) { console.log('Dry run. Re-run with --write.'); return; }
  for (const p of plans) if (p.changed) fs.writeFileSync(p.file, p.out);
  ids.saveLedger(ledger);
  console.log('Wrote sources and data/id_ledger.json.');
}

function cmdRetire() {
  const id = positional[0], reason = flag('--reason'), into = flag('--into');
  if (!id || !reason) { console.error('usage: ids.js retire <lessonId> --reason "..." [--into <survivor lessonId>] [--write]'); process.exit(2); }
  const ledger = ids.loadLedger();
  const rec = ledger.lessons[id];
  if (!rec) { console.error(`${id} is not in the ledger`); process.exit(1); }
  if (rec.status === 'retired') { console.error(`${id} is already retired`); process.exit(1); }
  if (into && !ledger.lessons[into]) { console.error(`--into ${into} is not in the ledger`); process.exit(1); }
  rec.status = 'retired';
  rec.retired = { date: new Date().toISOString().slice(0, 10), reason, ...(into ? { into } : {}) };
  console.log(`${WRITE ? 'Retired' : 'Would retire'} ${id} (was L${rec.number} "${rec.title}" in ${rec.module}): ${reason}${into ? ` (merged into ${into})` : ''}`);
  if (WRITE) ids.saveLedger(ledger); else console.log('Dry run. Re-run with --write.');
}

function cmdAssign() {
  const stem = positional[0];
  const pairs = positional.slice(1).map(x => x.split('='));
  if (!stem || !pairs.length || pairs.some(p => p.length !== 2)) { console.error('usage: ids.js assign <stem> <lessonNumber>=<lessonId>... [--write]'); process.exit(2); }
  const ledger = ids.loadLedger();
  const file = path.join(DATA_DIR, `${stem}_data.js`);
  const text = fs.readFileSync(file, 'utf8');
  const mod = evalModule(text, file);
  const uid = mod.META && mod.META.unitId;
  if (!uid || !ledger.units[uid]) { console.error(`${stem} has no ledger-known META.unitId; fix that first`); process.exit(1); }
  const lm = /(?:\bconst\s+LESSONS\s*=|"LESSONS"\s*:|\bLESSONS\s*:)\s*\[/.exec(text);
  const { lessonStarts } = scanBlock(text, lm.index + lm[0].length - 1);
  const have = new Set(mod.LESSONS.map(l => l.lessonId).filter(Boolean));
  const edits = [];
  for (const [num, id] of pairs) {
    const i = mod.LESSONS.findIndex(l => String(l.number) === num);
    const rec = ledger.lessons[id];
    if (i < 0) { console.error(`no lesson number ${num} in ${stem}`); process.exit(1); }
    if (mod.LESSONS[i].lessonId) { console.error(`lesson ${num} already has ${mod.LESSONS[i].lessonId}; an ID is never changed`); process.exit(1); }
    if (!rec || rec.status !== 'active') { console.error(`${id} is not an active ledger ID`); process.exit(1); }
    if (rec.unitId !== uid) { console.error(`${id} belongs to unit ${rec.unitId}, not ${uid}`); process.exit(1); }
    if (have.has(id)) { console.error(`${id} is already used in ${stem}`); process.exit(1); }
    have.add(id);
    edits.push({ pos: lessonStarts[i] + 1, insert: insertAfterBrace(text, lessonStarts[i], `"lessonId": "${id}",`), num, id });
  }
  edits.sort((a, b) => b.pos - a.pos);
  let out = text;
  for (const e of edits) out = out.slice(0, e.pos) + e.insert + out.slice(e.pos);
  assert.deepStrictEqual(stripIds(evalModule(out, file)), stripIds(mod));
  console.log(`${WRITE ? 'Assigned' : 'Would assign'}: ${edits.map(e => `L${e.num} <- ${e.id}`).join(', ')}`);
  if (WRITE) fs.writeFileSync(file, out); else console.log('Dry run. Re-run with --write.');
}

function loadAll() {
  return stems().map(stem => {
    delete require.cache[require.resolve(path.join(DATA_DIR, `${stem}_data.js`))];
    return { stem, mod: require(path.join(DATA_DIR, `${stem}_data.js`)) };
  });
}

function cmdCheck() {
  const ledger = ids.loadLedger();
  const all = loadAll();
  let errors = 0;
  for (const { stem, mod } of all) for (const e of ids.checkModuleIds(mod, stem, ledger)) { console.error(`ERROR ${stem}: ${e}`); errors++; }
  if (!positional.length) for (const e of ids.checkCorpusIds(all)) { console.error(`ERROR corpus: ${e}`); errors++; }
  // ledger entries whose module no longer exists are reported, not failed (a module may be renamed)
  console.log(`checked ${all.length} module(s): ${errors} error(s)`);
  process.exitCode = errors ? 1 : 0;
}

function outPath(mod, suffix) { return path.join(OUT_BASE, mod.META.outputDir, `${mod.META.filePrefix}_${suffix}`); }

function cmdSyncOutputs() {
  let patched = 0, same = 0, skipped = 0;
  for (const { stem, mod } of loadAll()) {
    const f = outPath(mod, 'data.json');
    if (!fs.existsSync(f)) { console.log(`skip ${stem}: no ${path.relative(ROOT, f)}`); skipped++; continue; }
    const text = fs.readFileSync(f, 'utf8');
    const j = JSON.parse(text);
    if (JSON.stringify(j, null, 2) !== text) { console.log(`skip ${stem}: output JSON is not in canonical formatting`); skipped++; continue; }
    if (!Array.isArray(j.LESSONS) || j.LESSONS.length !== mod.LESSONS.length
        || j.LESSONS.some((l, i) => l.number !== mod.LESSONS[i].number || l.title !== mod.LESSONS[i].title)) {
      console.log(`skip ${stem}: output lessons differ from the source (count, number or title); regenerate first`); skipped++; continue;
    }
    const n = { schemaVersion: mod.schemaVersion, META: { unitId: mod.META.unitId, ...stripKey(j.META, 'unitId') }, UNIT: j.UNIT,
      LESSONS: j.LESSONS.map((l, i) => ({ lessonId: mod.LESSONS[i].lessonId, ...stripKey(l, 'lessonId') })),
      FINAL_EXPLANATION: j.FINAL_EXPLANATION, SUMMARY_TABLE: j.SUMMARY_TABLE };
    // keep any other top-level keys in their place
    const merged = { ...j, ...n, META: n.META, LESSONS: n.LESSONS };
    const outText = JSON.stringify(merged, null, 2);
    if (outText === text) { same++; continue; }
    // verify nothing but IDs/version changed
    const a = clone(JSON.parse(outText)); const b = clone(j);
    delete a.schemaVersion; delete b.schemaVersion; delete a.META.unitId; delete b.META.unitId;
    a.LESSONS.forEach(l => delete l.lessonId); b.LESSONS.forEach(l => delete l.lessonId);
    assert.deepStrictEqual(a, b, `${stem}: output changed by more than IDs/version`);
    if (WRITE) fs.writeFileSync(f, outText);
    patched++;
  }
  console.log(`${WRITE ? 'Patched' : 'Would patch'} ${patched} output JSON file(s); ${same} already current; ${skipped} skipped.`);
  if (skipped) process.exitCode = 1;
}
function stripKey(o, k) { const c = { ...o }; delete c[k]; return c; }

function cmdSyncQuizzes() {
  let patched = 0, same = 0, noFile = 0, mismatched = [];
  for (const { stem, mod } of loadAll()) {
    const f = outPath(mod, 'quiz.json');
    if (!fs.existsSync(f)) { noFile++; continue; }
    const text = fs.readFileSync(f, 'utf8');
    const q = JSON.parse(text);
    if (JSON.stringify(q, null, 1) !== text) { mismatched.push(`${stem}: quiz JSON not in canonical formatting`); continue; }
    let bad = 0;
    const lessons = q.lessons.map(ql => {
      const sl = mod.LESSONS.find(l => l.number === ql.number);
      if (!sl || sl.title !== ql.title) { bad++; return ql; }
      return { lessonId: sl.lessonId, ...stripKey(ql, 'lessonId') };
    });
    if (bad) mismatched.push(`${stem}: ${bad} quiz lesson(s) do not match a source lesson by number+title (quiz is stale; stamp after it is regenerated)`);
    const out = { ...q, meta: { unitId: mod.META.unitId, ...stripKey(q.meta, 'unitId') }, lessons };
    const outText = JSON.stringify(out, null, 1);
    if (outText === text) { same++; continue; }
    if (WRITE) fs.writeFileSync(f, outText);
    patched++;
  }
  console.log(`${WRITE ? 'Stamped' : 'Would stamp'} ${patched} quiz file(s); ${same} already current; ${noFile} modules without a quiz file.`);
  for (const m of mismatched) console.log(`  note: ${m}`);
}

function cmdSetVersion() {
  const v = positional[0];
  if (!/^\d+\.\d+\.\d+$/.test(v || '')) { console.error('usage: ids.js set-version x.y.z [--write]'); process.exit(2); }
  let n = 0;
  for (const stem of fs.readdirSync(DATA_DIR).filter(f => f.endsWith('_data.js')).sort()) {
    const file = path.join(DATA_DIR, stem);
    const t = fs.readFileSync(file, 'utf8');
    const t2 = t.replace(/(const schemaVersion = ')[\d.]+(';)/, `$1${v}$2`).replace(/("schemaVersion": ")[\d.]+(",)/, `$1${v}$2`);
    if (t2 !== t) { n++; if (WRITE) fs.writeFileSync(file, t2); }
  }
  console.log(`${WRITE ? 'Set' : 'Would set'} schemaVersion ${v} in ${n} source file(s). (Run sync-outputs afterwards for the output JSON.)`);
}

function cmdReport() {
  const l = ids.loadLedger();
  const act = o => Object.values(o).filter(r => r.status === 'active').length;
  console.log(`ledger: ${Object.keys(l.units).length} units (${act(l.units)} active), ${Object.keys(l.lessons).length} lessons (${act(l.lessons)} active)`);
}

const table = { mint: cmdMint, assign: cmdAssign, retire: cmdRetire, check: cmdCheck, 'sync-outputs': cmdSyncOutputs, 'sync-quizzes': cmdSyncQuizzes, 'set-version': cmdSetVersion, report: cmdReport };
if (!table[cmd]) { console.error(fs.readFileSync(__filename, 'utf8').split('*/')[0]); process.exit(2); }
table[cmd]();
