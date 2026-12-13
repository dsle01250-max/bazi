import assert from 'node:assert/strict';

const baseYear = 724;
const targetYear = 1113;
const elapsedYears = targetYear - baseYear;
const moonWeiDeg = 4.93;
const oldSagittariusBoundaryWeiDeg = 6.0;

// Kobayashi (2019) reports the Huihui Lifa instruction to add 4 arcminutes
// to image longitudes every 5 years. This is only a historical relative-
// precession control, not proof of the Japanese chart's method.
const huihuiArcminPerYear = 4 / 5;
const huihuiShiftDeg = elapsedYears * huihuiArcminPerYear / 60;
const huihuiBoundaryDeg = oldSagittariusBoundaryWeiDeg - huihuiShiftDeg;
const huihuiMoonOffsetDeg = moonWeiDeg - huihuiBoundaryDeg;

// Modern mean precession approximation; independent numerical control only.
const modernArcsecPerYear = 50.29;
const modernShiftDeg = elapsedYears * modernArcsecPerYear / 3600;
const modernBoundaryDeg = oldSagittariusBoundaryWeiDeg - modernShiftDeg;
const modernMoonOffsetDeg = moonWeiDeg - modernBoundaryDeg;

// Zodiac-sign to earthly-branch correspondence from Kobayashi (2019), Table 2.
const signBranch = [
  ['Aries', '戌'], ['Taurus', '酉'], ['Gemini', '申'], ['Cancer', '未'],
  ['Leo', '午'], ['Virgo', '巳'], ['Libra', '辰'], ['Scorpio', '卯'],
  ['Sagittarius', '寅'], ['Capricorn', '丑'], ['Aquarius', '子'], ['Pisces', '亥']
];
const signBranchMap = new Map(signBranch);
assert.equal(signBranch.length, 12);
assert.equal(signBranchMap.size, 12);

// Conditional whole-sign sequence if the first place is rising Scorpio.
// This is a reconstruction to compare with Yano's reproduced diagrams,
// not a claim that the diagrams have already been visually re-measured.
const conditionalHouseSequence = [
  ['I', 'Scorpio', '卯'], ['II', 'Sagittarius', '寅'],
  ['III', 'Capricorn', '丑'], ['IV', 'Aquarius', '子'],
  ['V', 'Pisces', '亥'], ['VI', 'Aries', '戌'],
  ['VII', 'Taurus', '酉'], ['VIII', 'Gemini', '申'],
  ['IX', 'Cancer', '未'], ['X', 'Leo', '午'],
  ['XI', 'Virgo', '巳'], ['XII', 'Libra', '辰']
];
for (const [house, sign, branch] of conditionalHouseSequence) {
  assert.equal(signBranchMap.get(sign), branch, `${house}: ${sign} must map to ${branch}`);
}

assert.equal(elapsedYears, 389);
assert.ok(huihuiBoundaryDeg < moonWeiDeg);
assert.ok(modernBoundaryDeg < moonWeiDeg);
assert.equal(signBranchMap.get('Scorpio'), '卯');
assert.equal(signBranchMap.get('Sagittarius'), '寅');

const result = {
  status: 'PASS',
  evidenceBasis: {
    Kotyk2017: 'Moon 4.93° in Wei; the 724-era Table 4.9 places the Sagittarius boundary at 6° Wei; the 1113 diagram and 本主宮 label place it in Sagittarius; Kotyk notes possible precession updates by the 12th century.',
    Kobayashi2019: 'Huihui Lifa image-longitude correction: add 4 arcminutes every 5 years; same palace-branch correspondence appears in the 1113 and 1268 Japanese horoscopes.',
    limitation: 'The Huihui rate is a comparative control. It does not establish that the Japanese horoscope compiler used that rate or that this exact boundary was corrected in this way.'
  },
  assumptions: {
    relativeMotion: 'For this conditional test, the tropical sign boundary is projected westward relative to fixed lunar-station coordinates as epoch advances.',
    baseBoundary: 'Sagittarius begins at 6° Wei in the 724 parameter table.',
    moonPosition: 'Moon at 4.93° Wei.',
    boundaryUnits: 'Degrees measured from the beginning of the Wei lunar station.'
  },
  elapsedYears,
  huihuiRateControl: {
    correction: '4 arcminutes / 5 years = 0.8 arcminute / year = 1 degree / 75 years',
    shiftDegrees: Number(huihuiShiftDeg.toFixed(6)),
    adjustedBoundaryWeiDegrees: Number(huihuiBoundaryDeg.toFixed(6)),
    moonBeyondBoundaryDegrees: Number(huihuiMoonOffsetDeg.toFixed(6)),
    conditionalSign: huihuiMoonOffsetDeg > 0 ? 'Sagittarius' : 'Scorpio'
  },
  modernRateControl: {
    meanPrecessionArcsecondsPerYear: modernArcsecPerYear,
    shiftDegrees: Number(modernShiftDeg.toFixed(6)),
    adjustedBoundaryWeiDegrees: Number(modernBoundaryDeg.toFixed(6)),
    moonBeyondBoundaryDegrees: Number(modernMoonOffsetDeg.toFixed(6)),
    conditionalSign: modernMoonOffsetDeg > 0 ? 'Sagittarius' : 'Scorpio'
  },
  signBranchMapping: Object.fromEntries(signBranch),
  conditionalHouseSequence: conditionalHouseSequence.map(([house, sign, branch]) => ({house, sign, branch})),
  interpretation: 'Both historical-rate and modern-rate controls place 4.93° Wei inside Sagittarius if the 724 boundary is shifted by the stated precession amount. This is a quantitative compatibility result, not proof of the Japanese chart\'s actual parameter source.',
  assertions: 'all passed'
};
console.log(JSON.stringify(result, null, 2));
