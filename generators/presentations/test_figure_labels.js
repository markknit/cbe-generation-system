'use strict';
// node --test generators/presentations/test_figure_labels.js
// 2026-12-11: Physics geometry figures (phys_1_5 L4) drew labels across lines, circles and each other.
const test = require('node:test');
const assert = require('node:assert');
const { buildFigure, drawFigure } = require('./lib/figures');

function fakeSlide() {
  const calls = [];
  return { calls, slide: { addShape: (t, o) => calls.push({ kind: 'shape', o }), addText: (text, o) => calls.push({ kind: 'text', text, o }) } };
}
const pptx = { ShapeType: { line: 'line', ellipse: 'ellipse', rect: 'rect', roundRect: 'roundRect' } };
const BOX = { x: 5, y: 2, w: 4.6, h: 3.4 };

// a plank on a pivot circle, with a label placed right across the circle outline and a vertical support line
const crowded = { family: 'geometry', spec: { scale: 'not_to_scale', point_labels: false,
  points: { L: [0, 2], R: [10, 2], A: [3, 2], AT: [3, 4], P: [5, 1] },
  lines: [{ a: 'L', b: 'R' }, { a: 'A', b: 'AT', label: 'Amina, 40 kg' }],
  circles: [{ c: 'P', r: 1, label: 'Log fulcrum (pivot)' }] } };

test('crowded labels are moved clear and the figure builds without errors', () => {
  const fig = buildFigure(crowded);
  assert.deepStrictEqual(fig.errors, []);
  const { slide, calls } = fakeSlide();
  const rep = drawFigure(pptx, slide, BOX, fig);
  assert.deepStrictEqual(rep.errors, []);
  assert.ok(rep.warnings.some(w => /moved clear/.test(w) && /Log fulcrum/.test(w)), rep.warnings.join('; '));
});

test('a clean figure draws exactly as before (no label moves)', () => {
  const fig = buildFigure({ family: 'geometry', spec: { scale: 'not_to_scale', point_labels: false,
    points: { A: [0, 0], B: [6, 0] }, lines: [{ a: 'A', b: 'B', label: '6 cm' }] } });
  const { slide } = fakeSlide();
  const rep = drawFigure(pptx, slide, BOX, fig);
  assert.deepStrictEqual(rep.errors, []);
  assert.ok(!rep.warnings.some(w => /moved clear/.test(w)));
});

test('a label with no clear place nearby is a build error', () => {
  // a dense grid of lines leaves no free spot for the label anywhere in the box
  const points = {}, lines = [];
  for (let i = 0; i <= 40; i++) { points['V' + i] = [i * 0.25, 0]; points['W' + i] = [i * 0.25, 10]; lines.push({ a: 'V' + i, b: 'W' + i }); }
  lines[20].label = 'Trapped label';
  const fig = buildFigure({ family: 'geometry', spec: { scale: 'not_to_scale', point_labels: false, points, lines } });
  const { slide } = fakeSlide();
  const rep = drawFigure(pptx, slide, BOX, fig);
  assert.ok(rep.errors.some(e => /Trapped label/.test(e) && /no clear place/.test(e)), rep.errors.join('; '));
});

test('atom symbols in a dot diagram are never moved (atoms family)', () => {
  const fig = buildFigure({ family: 'atoms', spec: { atoms: [{ symbol: 'C', protons: 6, shells: [2, 4], outer_only: true }, { symbol: 'N', protons: 7, shells: [2, 5], outer_only: true }] } });
  assert.deepStrictEqual(fig.errors, []);
  const { slide } = fakeSlide();
  const rep = drawFigure(pptx, slide, { x: 5, y: 2, w: 3, h: 1.2 }, fig);
  assert.ok(!rep.warnings.some(w => /moved clear/.test(w)), rep.warnings.join('; '));
});
