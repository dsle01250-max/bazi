import assert from 'node:assert/strict';

const baseYear = 724;
const targetYear = 1113;
const elapsedYears = targetYear - baseYear;
const moonWeiDeg = 4.93;
const oldSagittariusBoundaryWeiDeg = 6.0;

// Kotyk (2017): Qiyao Rangzaijue gives 1 Chinese degree / 83 years;
// Wujing Zongyao gives 1 Chinese degree / 85 years. Convert Chinese
// degrees to the 360-degree zodiac used by the 724 solar table.
const chineseDegreeToZodiacDegree = 360 / 365.25;
const historicalRates = [
  {name: 'Qiyao Rangzaijue', degreesPerYear: chineseDegreeToZodiacDegree / 83, basis: '1 Chinese degree / 83 years, converted by 360/365.25'},
  {name: 'Wujing Zongyao', degreesPerYear: chineseDegreeToZodiacDegree / 85, basis: '1 Chinese degree / 85 years, converted by 360/365.25'},
  {name: 'Huihui Lifa', degreesPerYear: 1 / 75, basis: '4 ecliptic arcminutes / 5 years = 1 ecliptic degree / 75 years'}
];

// Kotyk reports a Japanese 999 note: 3.84 zodiac degrees of retreat over
// 275 years from the 724 solar table. Linear extrapolation is a control only.
const japanese999Observed = {
  name: 'Japanese 999 observed correction',
  degreesPerYear: 3.84 / (999 - 724),
  basis: '3.84 zodiac degrees / 275 years (reported Japanese note; extrapolated to 1113)'
};

// Modern mean precession approximation; independent numerical control only.
const modernRate = {
  name: 'Modern mean precession',
  degreesPerYear: 50.29 / 3600,
  basis: '50.29 arcseconds / year'
};

function projectBoundary(rate) {
  const shiftDeg = elapsedYears * rate.degreesPerYear;
  const boundaryDeg = oldSagittariusBoundaryWeiDeg - shiftDeg;
  const moonOffsetDeg = moonWeiDeg - boundaryDeg;
  return {
    name: rate.name,
    basis: rate.basis,
    shiftDegrees: Number(shiftDeg.toFixed(6)),
    projectedBoundaryWeiDegrees: Number(boundaryDeg.toFixed(6)),
    moonBeyondBoundaryDegrees: Number(moonOffsetDeg.toFixed(6)),
    conditionalSign: moonOffsetDeg > 0 ? 'Sagittarius' : 'Scorpio'
  };
}

const scenarios = [
  ...historicalRates.map(projectBoundary),
  projectBoundary(japanese999Observed),
  projectBoundary(modernRate)
];
const minimumShiftToEnterSagittariusDeg = oldSagittariusBoundaryWeiDeg - moonWeiDeg;
const maximumYearsPerDegreeStillSufficient = elapsedYears / minimumShiftToEnterSagittariusDeg;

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
assert.equal(minimumShiftToEnterSagittariusDeg, 1.07);
assert.ok(scenarios.every(s => s.shiftDegrees > minimumShiftToEnterSagittariusDeg));
assert.ok(scenarios.every(s => s.projectedBoundaryWeiDegrees < moonWeiDeg));
assert.ok(scenarios.every(s => s.conditionalSign === 'Sagittarius'));
assert.equal(signBranchMap.get('Scorpio'), '卯');
assert.equal(signBranchMap.get('Sagittarius'), '寅');

const result = {
  status: 'PASS',
  evidenceBasis: {
    Kotyk2017: '724 solar table; 999 Japanese note reports a 3.84 zodiac-degree discrepancy after 275 years and recommends a new table; Qiyao Rangzaijue gives 1 Chinese degree / 83 years; Wujing Zongyao gives 1 Chinese degree / 85 years; Kotyk states Japanese astrologers employed a tropical zodiac and corrected older tables to the vernal equinox.',
    Kobayashi2019: 'Huihui Lifa image-longitude correction: add 4 arcminutes every 5 years (=1 degree / 75 years); same palace-branch correspondence appears in the 1113 and 1268 Japanese horoscopes.',
    limitation: 'Rates are comparison controls, not proof that the 1113 chart used any single listed rule. The 999 observation is extrapolated linearly only for this conditional test.'
  },
  assumptions: {
    relativeMotion: 'The tropical zodiac boundary is projected westward relative to fixed lunar-station coordinates as epoch advances.',
    baseBoundary: 'Sagittarius begins at 6° Wei in the 724 solar table (Table 4.9).',
    unitConversion: 'Rates expressed in Chinese degrees are converted to 360-degree zodiac degrees by multiplying by 360/365.25.',
    moonPosition: 'Moon at 4.93° Wei.',
    boundaryUnits: 'Degrees measured from the beginning of the Wei lunar station.'
  },
  elapsedYears,
  minimumShiftToEnterSagittariusDeg,
  maximumYearsPerDegreeStillSufficient: Number(maximumYearsPerDegreeStillSufficient.toFixed(6)),
  chineseDegreeToZodiacDegree: Number(chineseDegreeToZodiacDegree.toFixed(9)),
  scenarios,
  signBranchMapping: Object.fromEntries(signBranch),
  conditionalHouseSequence: conditionalHouseSequence.map(([house, sign, branch]) => ({house, sign, branch})),
  interpretation: 'All documented historical-rate controls and the modern control move the projected Sagittarius boundary before 4.93° Wei, making the Moon sign Sagittarius conditionally compatible with the 1113 本主宮 label and chart. Kotyk also documents Japanese correction practice by 999, but the exact 1113 parameter remains unverified.',
  assertions: 'all passed'
};
console.log(JSON.stringify(result, null, 2));
