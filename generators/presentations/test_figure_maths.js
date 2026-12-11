'use strict';
// node --test generators/presentations/test_figure_maths.js
// 2026-12-11 (g10_math_r1 figure check): Venn diagrams (sets), probability trees (tree), histograms (graph kind histogram),
// and black-and-white grids whose faint lines must stay faint for the RO2 check.
const test = require('node:test');
const assert = require('node:assert');
const { buildFigure, drawFigure, setBW } = require('./lib/figures');

function fakeSlide() {
  const calls = [];
  return { calls, slide: { addShape: (t, o) => calls.push({ kind: 'shape', t, o }), addText: (text, o) => calls.push({ kind: 'text', text, o }) } };
}
const pptx = { ShapeType: { line: 'line', ellipse: 'ellipse', rect: 'rect', roundRect: 'roundRect' } };
const BOX = { x: 5, y: 1.5, w: 4.6, h: 3.6 };
const draw = fig => { const { slide, calls } = fakeSlide(); const rep = drawFigure(pptx, slide, BOX, fig); return { rep, calls }; };
const inside = (t, r) => t.o.x >= r.o.x - 1e-6 && t.o.y >= r.o.y - 1e-6 && t.o.x + t.o.w <= r.o.x + r.o.w + 0.05 && t.o.y + t.o.h <= r.o.y + r.o.h + 1e-6;

const realNumbers = { family: 'sets', spec: { kind: 'nested', universal: 'ℝ Real numbers',
  sets: [{ label: 'ℚ Rational numbers', items: ['2/3', '0.333…'] }, { label: 'ℤ Integers', items: ['-7'] }, { label: 'ℕ Natural numbers', items: ['1', '160'] }],
  outside: ['π', '√2'] } };

test('nested sets: each label is inside its own box and outside the next box in', () => {
  const fig = buildFigure(realNumbers);
  assert.deepStrictEqual(fig.errors, []);
  const { rep, calls } = draw(fig);
  assert.deepStrictEqual(rep.errors, []);
  const rects = calls.filter(c => c.kind === 'shape' && c.t === 'rect');
  assert.strictEqual(rects.length, 4);
  ['ℝ Real numbers', 'ℚ Rational numbers', 'ℤ Integers', 'ℕ Natural numbers'].forEach((lab, k) => {
    const t = calls.find(c => c.kind === 'text' && c.text === lab);
    assert.ok(t && inside(t, rects[k]), `${lab} inside box ${k}`);
    if (k < 3) assert.ok(!inside(t, rects[k + 1]), `${lab} not inside box ${k + 1}`);
  });
  // the irrational examples sit in the universal box but in no set box
  const irr = calls.find(c => c.kind === 'text' && /π/.test(c.text));
  assert.ok(inside(irr, rects[0]) && !inside(irr, rects[1]));
});

test('overlap sets: counts are checked against set sizes and total', () => {
  const ok = { family: 'sets', spec: { kind: 'overlap', universal: 'ξ = 40 learners', sets: [{ label: 'Football', size: 17 }, { label: 'Netball', size: 13 }],
    regions: { A: '12', AB: '5', B: '8', none: '15' }, total: 40 } };
  const fig = buildFigure(ok);
  assert.deepStrictEqual(fig.errors, []);
  assert.deepStrictEqual(draw(fig).rep.errors, []);
  const bad = JSON.parse(JSON.stringify(ok)); bad.spec.regions.AB = '6';
  assert.ok(buildFigure(bad).errors.some(e => /Football/.test(e) && /not its size 17/.test(e)));
  const three = buildFigure({ family: 'sets', spec: { kind: 'overlap', sets: [{ label: 'A' }, { label: 'B' }, { label: 'C' }], regions: { A: '1', B: '2', C: '3', AB: '4', AC: '5', BC: '6', ABC: '7', none: '8' } } });
  assert.deepStrictEqual(three.errors, []);
  assert.deepStrictEqual(draw(three).rep.errors, []);
  assert.ok(buildFigure({ family: 'sets', spec: { kind: 'overlap', sets: [{ label: 'A' }, { label: 'B' }], regions: { AC: '1' } } }).errors.some(e => /region 'AC'/.test(e)));
});

test('overlap sets: region text lands in its own region', () => {
  const fig = buildFigure({ family: 'sets', spec: { kind: 'overlap', sets: [{ label: 'Even' }, { label: 'Prime' }], regions: { A: '4, 6', AB: '2', B: '3, 5', none: '1, 9' } } });
  const circles = fig.shapes.filter(s => s.t === 'ell'), at = t => fig.shapes.find(s => s.t === 'text' && s.text === t);
  const inC = (p, c) => Math.hypot(p.x - c.cx, p.y - c.cy) < c.rx;
  assert.ok(inC(at('2'), circles[0]) && inC(at('2'), circles[1]));
  assert.ok(inC(at('4, 6'), circles[0]) && !inC(at('4, 6'), circles[1]));
  assert.ok(!inC(at('3, 5'), circles[0]) && inC(at('3, 5'), circles[1]));
  assert.ok(!inC(at('1, 9'), circles[0]) && !inC(at('1, 9'), circles[1]));
});

const tree = { family: 'tree', spec: { branches: [
  { label: 'Red', p: '3/5', children: [{ label: 'Red', p: '2/4', outcome: 'RR' }, { label: 'Blue', p: '2/4', outcome: 'RB' }] },
  { label: 'Blue', p: '2/5', children: [{ label: 'Red', p: '3/4', outcome: 'BR' }, { label: 'Blue', p: '1/4', outcome: 'BB' }] }] } };

test('tree: builds, draws, and checks that each split adds to 1', () => {
  const fig = buildFigure(tree);
  assert.deepStrictEqual(fig.errors, []);
  const { rep } = draw(fig);
  assert.deepStrictEqual(rep.errors, []);
  assert.strictEqual(fig.shapes.filter(s => s.t === 'line').length, 6);
  const bad = JSON.parse(JSON.stringify(tree)); bad.spec.branches[1].children[1].p = '2/4';
  assert.ok(buildFigure(bad).errors.some(e => /Blue/.test(e) && /adding to 1.25/.test(e)));
  const blank = JSON.parse(JSON.stringify(tree)); blank.spec.branches[1].children[1].p = '?';
  assert.deepStrictEqual(buildFigure(blank).errors, []);
});

test('tree: end points are evenly spaced and each parent sits between its children', () => {
  const fig = buildFigure(tree), lab = fig.shapes.filter(s => s.t === 'text' && /^(Red|Blue)$/.test(s.text));
  const ys = lab.map(t => t.y);
  // first-stage labels (2) at the midpoints of their two children
  const first = lab.filter(t => t.x < 30), second = lab.filter(t => t.x > 30).map(t => t.y).sort((a, b) => a - b);
  assert.strictEqual(first.length, 2); assert.strictEqual(second.length, 4);
  assert.ok(Math.abs(first[0].y - (second[0] + second[1]) / 2) < 1e-9);
  assert.ok(Math.abs((second[1] - second[0]) - (second[3] - second[2])) < 1e-9);
  assert.ok(ys.length === 6);
});

test('histogram: touching bars, bins checked', () => {
  const h = { family: 'graph', spec: { kind: 'histogram', x: { label: 'Mass (kg)', min: 40, max: 70, step: 5 }, y: { label: 'Frequency', unitless: true, min: 0, max: 12, step: 2 },
    bins: [{ from: 40, to: 45, value: 3 }, { from: 45, to: 50, value: 7 }, { from: 50, to: 55, value: 11 }, { from: 55, to: 60, value: 6 }] } };
  const fig = buildFigure(h);
  assert.deepStrictEqual(fig.errors, []);
  assert.deepStrictEqual(draw(fig).rep.errors, []);
  const bars = fig.shapes.filter(s => s.t === 'rect');
  assert.strictEqual(bars.length, 4);
  for (let i = 1; i < bars.length; i++) assert.ok(Math.abs(bars[i - 1].x + bars[i - 1].w - bars[i].x) < 1e-9, 'bars touch');
  const bad = JSON.parse(JSON.stringify(h)); bad.spec.bins[2].from = 48;
  assert.ok(buildFigure(bad).errors.some(e => /overlap/.test(e)));
});

test('black and white: faint grid lines stay lighter than luminance 200 (RO2 treats them as faint)', () => {
  setBW(true);
  try {
    const fig = buildFigure({ family: 'grid', spec: { x: [-10, 10], y: [-10, 10], step: 5, shapes: [{ pts: [[1, 1], [3, 1], [3, 4]], labels: ['A', 'B', 'C'] }] } });
    const { calls } = draw(fig);
    const thin = calls.filter(c => c.kind === 'shape' && c.t === 'line' && c.o.line.width <= 0.75);
    assert.ok(thin.length >= 8);
    const lum = h => [0, 2, 4].reduce((a, i, k) => a + parseInt(h.slice(i, i + 2), 16) * [0.299, 0.587, 0.114][k], 0);
    thin.forEach(c => assert.ok(lum(c.o.line.color) > 200, c.o.line.color));
  } finally { setBW(false); }
});

test('grid: tick labels that collide with each other or are crossed by a drawn line are left out (g10_math_r2-r5)', () => {
  // Reflection L3: x from -6 to 6, y from -6 to 6, mirror y = x. The x-axis '-1' and y-axis '-1' overlapped; y = x crossed them.
  const fig = buildFigure({ family: 'grid', spec: { x: [-6, 6], y: [-6, 6], lines: [{ m: 1, c: 0, label: 'y = x' }],
    shapes: [{ pts: [[1, 1], [4, 1], [4, 3], [1, 3]], labels: ['A', 'B', 'C', 'D'] }] } });
  assert.deepStrictEqual(fig.errors || [], []);
  const { rep, calls } = draw(fig);
  const ticks = calls.filter(c => c.kind === 'text' && /^-?\d+$/.test(c.text) && c.o.fontSize === 14);
  // no two drawn tick labels share space
  for (let i = 0; i < ticks.length; i++) for (let j = i + 1; j < ticks.length; j++) {
    const a = ticks[i].o, b = ticks[j].o, ar = a.align === 'right', br = b.align === 'right';
    const ac = ar ? a.x + a.w - 0.06 : a.x + a.w / 2, bc = br ? b.x + b.w - 0.06 : b.x + b.w / 2;
    assert.ok(!(Math.abs(ac - bc) < 0.12 && Math.abs((a.y + a.h / 2) - (b.y + b.h / 2)) < 0.15), `'${ticks[i].text}' and '${ticks[j].text}' overlap`);
  }
  assert.ok(rep.warnings.some(w => /tick label\(s\) left out/.test(w)), 'a warning names the left-out tick labels');
  // the far ticks stay
  ['6', '-6', '5', '-5'].forEach(t => assert.ok(ticks.filter(c => c.text === t).length === 2, `both '${t}' ticks drawn`));
});

test('grid: a small grid with nothing crossing its ticks keeps every tick label', () => {
  const fig = buildFigure({ family: 'grid', spec: { x: [0, 6], y: [0, 6], points: [{ at: [5, 5], label: 'P' }] } });
  const { rep, calls } = draw(fig);
  assert.ok(!rep.warnings.some(w => /tick label/.test(w)));
  assert.strictEqual(calls.filter(c => c.kind === 'text' && /^[1-9]$/.test(c.text) && c.o.fontSize === 14).length, 12);
});
