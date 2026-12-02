'use strict';

const assert = require('node:assert/strict');

const stems = [...'甲乙丙丁戊己庚辛壬癸'];
const branches = [...'子丑寅卯辰巳午未申酉戌亥'];
const mod = (n, m) => ((n % m) + m) % m;
const label = i => stems[mod(i, 10)] + branches[mod(i, 12)];
const clock = (day, hour) => mod(12 * day + hour, 60);

// The received text's examples are holdouts for the already fixed P313 rule.
const examples = [
  ['中·天遁（阳）', '乙庚', '酉', '乙'],
  ['中·天遁（阴）', '戊癸', '申', '庚'],
  ['中·地遁', '丙辛', '卯', '辛'],
  ['中·人遁', '乙庚', '子', '丙'],
  ['中·太白入荧惑', '乙庚', '寅', '戊'],
  ['中·六仪击刑', '甲己', '午', '庚'],
  ['上·九天九地（阳遁）', '甲己', '寅', '丙'],
  ['上·九天九地（阴遁）', '甲己', '寅', '丙'],
];

const evidence = examples.map(([section, days, hour, stem]) => {
  const h = branches.indexOf(hour);
  return {
    section, days, text: stem + hour,
    fixed: [...days].map(d => label(clock(stems.indexOf(d), h))),
    hourOnly: label(clock(0, h)),
  };
});
assert(evidence.every(row => row.fixed.every(value => value === row.text)));
assert(evidence.slice(0, 5).every(row => row.hourOnly !== row.text));

// Only the two published plate examples, not an implementation of all 18 layouts.
const plates = [
  { season: '冬至阳遁', start: 1, step: 1, gate: '休', stemPalace: { 乙: 9 } },
  { season: '夏至阴遁', start: 9, step: -1, gate: '景', stemPalace: { 乙: 1 } },
].map(({ season, start, step, gate, stemPalace }) => {
  const h = 1;
  const address = label(clock(0, h));
  return {
    season, address, gate,
    gatePalace: mod(start - 1 + step * h, 9) + 1,
    starPalace: stemPalace[address[0]],
  };
});
assert.deepEqual(plates.map(row => [row.address, row.gatePalace, row.starPalace]),
  [['乙丑', 2, 9], ['乙丑', 8, 1]]);

// Hypothetical solar terms: all 60 possible day labels and all 12 hour bins.
// 'After' is strictly after the term; the next night is the next day's anchor.
const phase = {
  events: 0, anchorWindows: 0, anchoredCells: 0, anchoredDisagreements: 0,
  gapCellsIfClockPaused: 0, gapCellsByDelayDays: {},
  siProbeCells: 0, siProbeDisagreements: 0, siProbeOffsetAtAnchor: {},
};
for (let day = 0; day < 60; day++) {
  const after = day + 1;
  const jiaJi = after + mod(-after, 5);
  const si = after + mod(5 - after, 12);
  for (let eventHour = 0; eventHour < 12; eventHour++) {
    phase.events++;
    phase.anchorWindows++;
    const gap = 12 * (jiaJi - day) - eventHour;
    phase.gapCellsIfClockPaused += gap;
    const delay = jiaJi - day;
    phase.gapCellsByDelayDays[delay] = (phase.gapCellsByDelayDays[delay] ?? 0) + gap;
    const offset = label(clock(si, 0));
    phase.siProbeOffsetAtAnchor[offset] = (phase.siProbeOffsetAtAnchor[offset] ?? 0) + 1;
    for (let delta = 0; delta < 60; delta++) {
      const h = delta % 12;
      const daysIntoWindow = Math.floor(delta / 12);
      phase.anchoredCells++;
      phase.anchoredDisagreements += Number(clock(jiaJi + daysIntoWindow, h) !== delta);
      phase.siProbeCells++;
      phase.siProbeDisagreements += Number(clock(si + daysIntoWindow, h) !== delta);
    }
  }
}
assert.equal(phase.anchoredCells, 43200);
assert.equal(phase.anchoredDisagreements, 0);
assert.equal(phase.siProbeDisagreements, 34560);
const canonicalLabels = new Set(Array.from({ length: 60 }, (_, i) => label(i)));
assert(!canonicalLabels.has('甲巳'));
assert.equal(label(clock(0, 5)), '己巳');

const boundary = {
  day: '甲子', citedTermHour: '巳',
  lastFullPriorBin: { address: label(clock(0, 4)), layout: '阴遁大雪上局' },
  atTerm: { address: label(clock(0, 5)), layout: '阳遁天元上局' },
  exactTermResetsBothCounters: { address: label(0), layout: '阳遁天元上局' },
  qiStemResetKeepingSiBranchIsCanonical: canonicalLabels.has('甲' + branches[5]),
};

console.log(JSON.stringify({
  experiment: 'GZ466', engine: 'node', caseKind: 'received_text_worked_examples_not_event_records',
  retainedAddress: evidence, seasonalPlates: plates, boundary, phase,
}, null, 2));
