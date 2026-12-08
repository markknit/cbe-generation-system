// node lessons_dump.js <module>  -> prints JSON {module, title, lessons:[{n,lessonId,title,duration,overview,phases:[{phase,le,tm}]}]} (text truncated)
const m = require('/home/markk/ares/cbe-generation-system/generators/data/' + process.argv[2] + '_data.js');
const cut = (s, n) => (s || '').replace(/\s+/g, ' ').slice(0, n);
const lim = +(process.argv[3] || 450);
console.log(JSON.stringify({ module: process.argv[2], unit: m.UNIT && m.UNIT.title, lessons: m.LESSONS.map((l, i) => ({ n: i + 1, lessonId: l.lessonId, title: l.title, duration: l.duration,
  overview: cut(typeof l.overview === 'string' ? l.overview : JSON.stringify(l.overview), lim * 1.3),
  phases: l.framework.map(f => ({ phase: f.phase, le: cut(f.learnerExperience, lim), tm: cut(f.teacherMoves, 160) })) })) }));
