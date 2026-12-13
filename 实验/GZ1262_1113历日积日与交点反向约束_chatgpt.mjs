import assert from 'node:assert/strict';

function julianToJdn(year, month, day) {
  if (month <= 2) {
    year -= 1;
    month += 12;
  }
  return Math.floor(365.25 * (year + 4716))
    + Math.floor(30.6001 * (month + 1))
    + day - 1524;
}

function jdnToJulian(jdn) {
  const c = jdn + 32082;
  const d = Math.floor((4 * c + 3) / 1461);
  const e = c - Math.floor(1461 * d / 4);
  const m = Math.floor((5 * e + 2) / 153);
  const day = e - Math.floor((153 * m + 2) / 5) + 1;
  const month = m + 3 - 12 * Math.floor(m / 10);
  const year = d - 4800 + Math.floor(m / 10);
  return String(year) + '-' + String(month).padStart(2, '0') + '-' + String(day).padStart(2, '0');
}

function mod(n, m) {
  return ((n % m) + m) % m;
}

const stems = ['甲', '乙', '丙', '丁', '戊', '己', '庚', '辛', '壬', '癸'];
const branches = ['子', '丑', '寅', '卯', '辰', '巳', '午', '未', '申', '酉', '戌', '亥'];
const sexagenary = Array.from({ length: 60 }, (_, i) => stems[i % 10] + branches[i % 12]);
const jdnJiaZiAnchor = 2451551; // 2000-01-07 Gregorian civil date; JDN 2451551 = 甲子
function dayPillar(jdn) {
  return sexagenary[mod(jdn - jdnJiaZiAnchor, 60)];
}

const epochJdn = julianToJdn(660, 2, 16);
const countToJdn = (inclusiveDayNumber) => epochJdn + inclusiveDayNumber - 1;
const jan14 = julianToJdn(1113, 1, 14);
const jan15 = julianToJdn(1113, 1, 15);
const count165427 = countToJdn(165427);
const count165428 = countToJdn(165428);
const control1268 = countToJdn(222245);

const nodeLongitudes = { rahu: 0.97, ketu: 181.16 };
const nodeSeparation = mod(nodeLongitudes.ketu - nodeLongitudes.rahu, 360);
const nodeAntipodeResidual = Math.abs(nodeSeparation - 180);

assert.equal(epochJdn, 1962169);
assert.equal(jan14, 2127595);
assert.equal(jan15, 2127596);
assert.equal(dayPillar(jan14), '戊申');
assert.equal(dayPillar(jan15), '己酉');
assert.equal(count165427, jan14);
assert.equal(count165428, jan15);
assert.equal(control1268, julianToJdn(1268, 8, 6));
assert.equal(jdnToJulian(control1268), '1268-08-06');
assert.ok(Math.abs(nodeAntipodeResidual - 0.19) < 1e-9);

const output = {
  test: 'GZ1262 1113 calendar/count reconciliation and node-antipode check',
  method: 'Julian-calendar JDN arithmetic; inclusive accumulated-day convention; no ephemeris refit',
  epoch: { date: '0660-02-16 Julian', jdn: epochJdn },
  date_candidates: [
    { label: 'Ten-ei 3 / 12 / 25 candidate', date: '1113-01-14 Julian', jdn: jan14, day_pillar: dayPillar(jan14) },
    { label: 'next civil day', date: '1113-01-15 Julian', jdn: jan15, day_pillar: dayPillar(jan15) }
  ],
  accumulated_days: [
    { count: 165427, jdn: count165427, date: jdnToJulian(count165427), day_pillar: dayPillar(count165427) },
    { count: 165428, jdn: count165428, date: jdnToJulian(count165428), day_pillar: dayPillar(count165428) },
    { count: 222245, jdn: control1268, date: jdnToJulian(control1268), control: '1268-08-06 Julian' }
  ],
  discrepancy: {
    source_date_plus_day_pillar_candidate: '1113-01-14 Julian / 戊申',
    published_accumulated_count: '165428 -> 1113-01-15 Julian / 己酉',
    difference_days: 1,
    interpretation: 'The arithmetic mismatch is real; whether the source count, source date, or secondary conversion is responsible remains unresolved pending direct inspection of printed pp.429-438.'
  },
  node_pair_secondary_transcription: {
    source: 'The Paper, 2025-04-13; secondary transcription only',
    rahu: nodeLongitudes.rahu,
    ketu: nodeLongitudes.ketu,
    separation_degrees: Number(nodeSeparation.toFixed(2)),
    residual_from_180_degrees: Number(nodeAntipodeResidual.toFixed(2)),
    reading_assessment: 'The transcription 軫宿 for 蝕神尾 is structurally more coherent than the OCR-like 參宿 reading, but original print must decide.'
  },
  tests: {
    epoch_jdn: 'PASS',
    jan14_jdn: 'PASS',
    jan15_jdn: 'PASS',
    jan14_day_pillar: 'PASS',
    jan15_day_pillar: 'PASS',
    '165427_to_jan14': 'PASS',
    '165428_to_jan15': 'PASS',
    '222245_to_1268_aug06': 'PASS',
    control_date_roundtrip: 'PASS',
    node_antipode_residual: 'PASS',
    assertion_count: 10
  },
  limitations: [
    'No original pp.429-438 page image was accessed in this run.',
    'The 1113 date conversion is not independently validated by the secondary sources.',
    'Node longitudes are taken from a secondary article and are not recalculated from the primary table.',
    'No new planetary ephemeris fitting was performed.'
  ]
};

console.log(JSON.stringify(output, null, 2));
