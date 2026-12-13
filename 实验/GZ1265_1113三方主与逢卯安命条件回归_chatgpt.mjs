import assert from 'node:assert/strict';

const triplicity = {
  Fire: {
    signs: ['Aries', 'Leo', 'Sagittarius'],
    day: ['Sun', 'Jupiter', 'Saturn'],
    night: ['Jupiter', 'Sun', 'Saturn']
  },
  Earth: {
    signs: ['Taurus', 'Virgo', 'Capricorn'],
    day: ['Venus', 'Moon', 'Mars'],
    night: ['Moon', 'Venus', 'Mars']
  },
  Air: {
    signs: ['Gemini', 'Libra', 'Aquarius'],
    day: ['Saturn', 'Mercury', 'Jupiter'],
    night: ['Mercury', 'Saturn', 'Jupiter']
  },
  Water: {
    signs: ['Cancer', 'Scorpio', 'Pisces'],
    day: ['Venus', 'Mars', 'Moon'],
    night: ['Mars', 'Venus', 'Moon']
  }
};

const chartTriplicityFields = [
  {field: '本命位三方主', sign: 'Scorpio', element: 'Water', actual: ['Mars', 'Venus', 'Moon']},
  {field: '榮祿位三方主', sign: 'Leo', element: 'Fire', actual: ['Jupiter', 'Sun', 'Saturn']},
  {field: '福德位三方主', sign: 'Virgo', element: 'Earth', actual: ['Moon', 'Venus', 'Mars']}
];
for (const row of chartTriplicityFields) {
  assert.ok(triplicity[row.element].signs.includes(row.sign));
  assert.deepEqual(row.actual, triplicity[row.element].night, `${row.field} should match nocturnal ${row.element} rulers`);
}

const natalPresidingSign = 'Sagittarius';
assert.ok(triplicity.Fire.signs.includes(natalPresidingSign));
assert.deepEqual(triplicity.Fire.night, chartTriplicityFields[1].actual,
  'Moon sign Sagittarius and tenth-place Leo share the same nocturnal fire triplicity');

const branchCycle = ['子','丑','寅','卯','辰','巳','午','未','申','酉','戌','亥'];
const zodiacCycle = ['Aries','Taurus','Gemini','Cancer','Leo','Virgo','Libra','Scorpio','Sagittarius','Capricorn','Aquarius','Pisces'];
const birthHour = '丑';
const targetAnchor = '卯';
const forwardSteps = (branchCycle.indexOf(targetAnchor) - branchCycle.indexOf(birthHour) + 12) % 12;
const reverseSteps = (branchCycle.indexOf(birthHour) - branchCycle.indexOf(targetAnchor) + 12) % 12;
function shiftSign(sign, steps) {
  return zodiacCycle[(zodiacCycle.indexOf(sign) + steps + 12) % 12];
}

const solarSignScenarios = [
  {basis: 'unadjusted 724 Table 4.9', sunSign: 'Aquarius'},
  {basis: 'precession-updated 724 boundary (historical rates)', sunSign: 'Pisces'}
];
const maoAnchorResults = solarSignScenarios.map(x => ({
  ...x,
  forwardSteps,
  forwardResult: shiftSign(x.sunSign, forwardSteps),
  reverseSteps,
  reverseResult: shiftSign(x.sunSign, reverseSteps)
}));

assert.equal(forwardSteps, 2);
assert.equal(reverseSteps, 10);
assert.equal(maoAnchorResults[0].forwardResult, 'Aries');
assert.equal(maoAnchorResults[1].forwardResult, 'Taurus');
assert.equal(maoAnchorResults[0].reverseResult, 'Sagittarius');
assert.equal(maoAnchorResults[1].reverseResult, 'Capricorn');
assert.ok(maoAnchorResults.every(x => x.forwardResult !== 'Scorpio' && x.reverseResult !== 'Scorpio'));

const result = {
  status: 'PASS',
  sourceBasis: {
    primary: 'Taisho 1308, vol.21, 452b1-9: 長保元年三月五日 note; 三方主 day/night clause; 以所生時所在宮、充後卯時上宮、以則為本命宮.',
    secondary: 'Kotyk 2017 pp.229-230 transcribes 1113 本命位三方主=火金月, 榮祿位三方主=木日土, 福德位三方主=月金火; identifies 本命宮 as Scorpio rising and 本主宮 as Moon sign Sagittarius.',
    laterGloss: 'Ming-period 安命度法 formula: 以生时加太阳宫，顺数遇卯，即是命宫也. This is a later interpretive gloss, not proven identical to the 999 note.'
  },
  triplicityMatches: chartTriplicityFields.map(x => ({
    field: x.field, sign: x.sign, element: x.element,
    actual: x.actual, expectedNocturnal: triplicity[x.element].night, match: true
  })),
  natalPresidingSign: {
    sign: natalPresidingSign,
    nocturnalTriplicity: triplicity.Fire.night,
    sameAsTenthPlaceLeoTriplicity: true,
    interpretation: 'Sagittarius and Leo share the fire triplicity; this is a functional correspondence, not proof that 本主宮 and 榮祿位 are the same field.'
  },
  maoAnchorTest: {
    birthHour,
    targetAnchor,
    forwardSteps,
    reverseSteps,
    chartAscendant: 'Scorpio',
    solarSignScenarios,
    results: maoAnchorResults,
    interpretation: 'Under the later Ming formula, neither the unadjusted Aquarius nor the precession-updated Pisces Sun-sign scenario yields the 1113 Scorpio ascendant for 丑時. This is a conditional mismatch; the 999 phrase may not be identical to the later formula, and the actual 1113 solar-sign parameter remains unverified.'
  },
  assertions: 'all passed'
};
console.log(JSON.stringify(result, null, 2));
