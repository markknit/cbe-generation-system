'use strict';
// Tests for the ID check in build_deck.js (coordination issue 23): ARES_ID_LEDGER chooses the ledger, 'none' skips only the
// ledger lookup. Run: node --test generators/presentations/test_check_ids.js
const test = require('node:test');
const assert = require('node:assert');
const fs = require('fs');
const os = require('os');
const path = require('path');
const { checkIds, ledgerPath } = require('./build_deck');

const DEFAULT = path.join(__dirname, '..', '..', 'data', 'id_ledger.json');
const real = JSON.parse(fs.readFileSync(DEFAULT, 'utf8'));
const [realL, realRow] = Object.entries(real.lessons).find(([, r]) => r.status === 'active' && (real.units[r.unitId] || {}).status === 'active');
const realU = realRow.unitId;
// well-formed IDs that are not in P1's ledger (Crockford base32, no I L O U)
const FAKE_U = 'ARES-U-ZZZZZZZ0', FAKE_L = 'ARES-L-ZZZZZZZ0';
assert.ok(!real.units[FAKE_U] && !real.lessons[FAKE_L], 'fake IDs must not be in the real ledger');

const args = (u, l, spec = {}) => [{ META: { unitId: u } }, { lessonId: l }, spec];
function withEnv(v, fn) {
  const old = process.env.ARES_ID_LEDGER;
  if (v === undefined) delete process.env.ARES_ID_LEDGER; else process.env.ARES_ID_LEDGER = v;
  try { return fn(); } finally { if (old === undefined) delete process.env.ARES_ID_LEDGER; else process.env.ARES_ID_LEDGER = old; }
}
function tmpLedger(obj) {
  const d = fs.mkdtempSync(path.join(os.tmpdir(), 'ares-ledger-'));
  const p = path.join(d, 'ledger.json');
  fs.writeFileSync(p, JSON.stringify(obj));
  return p;
}

test('default: data/id_ledger.json is used when ARES_ID_LEDGER is unset or empty', () => {
  for (const v of [undefined, '']) withEnv(v, () => {
    assert.strictEqual(ledgerPath(), DEFAULT);
    assert.deepStrictEqual(checkIds(...args(realU, realL)), { unitId: realU, lessonId: realL });
    assert.throws(() => checkIds(...args(FAKE_U, FAKE_L)), /lesson ARES-L-ZZZZZZZ0 is not active in data\/id_ledger\.json/);
  });
});

test('custom path: the named ledger is read instead of the default', () => {
  const p = tmpLedger({ units: { [FAKE_U]: { status: 'active' } }, lessons: { [FAKE_L]: { unitId: FAKE_U, status: 'active' } } });
  withEnv(p, () => {
    assert.strictEqual(ledgerPath(), p);
    assert.deepStrictEqual(checkIds(...args(FAKE_U, FAKE_L)), { unitId: FAKE_U, lessonId: FAKE_L });
    assert.throws(() => checkIds(...args(realU, realL)), /is not active in .*ledger\.json/);   // the real IDs are not in this copy
  });
  withEnv(p + '.missing', () => assert.throws(() => checkIds(...args(realU, realL)), /ledger\.json\.missing not found/));
  const p2 = tmpLedger({ units: { [FAKE_U]: { status: 'active' }, [realU]: { status: 'active' } }, lessons: { [FAKE_L]: { unitId: realU, status: 'active' } } });
  withEnv(p2, () => assert.throws(() => checkIds(...args(FAKE_U, FAKE_L)), /belongs to unit/));
});

test('none: the ledger lookup is skipped, IDs not in any ledger pass', () => {
  withEnv('none', () => {
    assert.strictEqual(ledgerPath(), null);
    assert.deepStrictEqual(checkIds(...args(FAKE_U, FAKE_L)), { unitId: FAKE_U, lessonId: FAKE_L });
    assert.deepStrictEqual(checkIds(...args(realU, realL, { unitId: realU, lessonId: realL })), { unitId: realU, lessonId: realL });
  });
});

test('none: malformed IDs and spec-vs-lesson disagreement still fail', () => {
  withEnv('none', () => {
    assert.throws(() => checkIds(...args(FAKE_U, 'ARES-L-123')), /lessonId missing or malformed/);
    assert.throws(() => checkIds(...args('ARES-U-IIIIIIII', FAKE_L)), /META\.unitId missing or malformed/);   // I is not in the alphabet
    assert.throws(() => checkIds(...args(FAKE_U, undefined)), /lessonId missing or malformed/);
    assert.throws(() => checkIds(...args(FAKE_U, FAKE_L, { lessonId: realL })), /spec was authored for/);
    assert.throws(() => checkIds(...args(FAKE_U, FAKE_L, { unitId: realU })), /spec unitId .* differs/);
  });
});
