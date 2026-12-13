import assert from 'node:assert/strict';

const branchCycle = ['子','丑','寅','卯','辰','巳','午','未','申','酉','戌','亥'];
const zodiacCycle = ['Aries','Taurus','Gemini','Cancer','Leo','Virgo','Libra','Scorpio','Sagittarius','Capricorn','Aquarius','Pisces'];
const signToBranch = {
  Aries:'戌', Taurus:'酉', Gemini:'申', Cancer:'未', Leo:'午', Virgo:'巳',
  Libra:'辰', Scorpio:'卯', Sagittarius:'寅', Capricorn:'丑', Aquarius:'子', Pisces:'亥'
};
const branchToSign = Object.fromEntries(Object.entries(signToBranch).map(([sign, branch]) => [branch, sign]));
const bi = x => branchCycle.indexOf(x);
const si = x => zodiacCycle.indexOf(x);

// Branch-coordinate form: rotate the celestial wheel against the terrestrial
// wheel until the birth-hour branch is aligned with the fixed East/sunrise anchor.
function ascendant(sunSign, birthHour, anchor='卯') {
  const sunBranch = signToBranch[sunSign];
  const branchShift = (bi(anchor) - bi(birthHour) + 12) % 12;
  const resultBranch = branchCycle[(bi(sunBranch) + branchShift) % 12];
  const resultSign = branchToSign[resultBranch];
  // Equivalent zodiac-coordinate form; the sign/branch mapping reverses orientation.
  const zodiacShift = (bi(birthHour) - bi(anchor) + 12) % 12;
  const resultSignByZodiac = zodiacCycle[(si(sunSign) + zodiacShift) % 12];
  assert.equal(resultSign, resultSignByZodiac);
  return {sunSign, sunBranch, birthHour, anchor, branchShift, zodiacShift, resultBranch, resultSign};
}

// Independent source examples.
const yusiChen = ascendant('Gemini', '辰', '卯'); // 申 + 卯 - 辰 = 未
const xixiaChen = ascendant('Scorpio', '辰', '卯'); // 卯 + 卯 - 辰 = 寅
const zhangGuoYou = ascendant('Aquarius', '酉', '卯'); // 子 + 卯 - 酉 = 午
const maoBirth = ascendant('Aquarius', '卯', '卯');
assert.equal(yusiChen.resultBranch, '未');
assert.equal(yusiChen.resultSign, 'Cancer');
assert.equal(xixiaChen.resultBranch, '寅');
assert.equal(xixiaChen.resultSign, 'Sagittarius');
assert.equal(zhangGuoYou.resultBranch, '午');
assert.equal(zhangGuoYou.resultSign, 'Leo');
assert.equal(maoBirth.resultSign, 'Aquarius');

// 1113 conditional tests: fixed Mao anchor vs seasonal sunrise anchors.
const fixedAquarius = ascendant('Aquarius', '丑', '卯');
const fixedPisces = ascendant('Pisces', '丑', '卯');
const seasonal1113 = ['寅','卯','辰'].map(anchor => ({
  anchor,
  Aquarius: ascendant('Aquarius', '丑', anchor),
  Pisces: ascendant('Pisces', '丑', anchor)
}));
assert.equal(fixedAquarius.resultSign, 'Sagittarius');
assert.equal(fixedPisces.resultSign, 'Capricorn');
assert.equal(ascendant('Aquarius', '丑', '辰').resultSign, 'Scorpio');
assert.equal(ascendant('Pisces', '丑', '辰').resultSign, 'Sagittarius');

// The You→Mao example is six steps in either direction and therefore cannot
// discriminate the sign/branch orientation. The Chen examples can.
const youToMaoSteps = (bi('卯') - bi('酉') + 12) % 12;
assert.equal(youToMaoSteps, 6);
assert.equal((bi('酉') - bi('卯') + 12) % 12, 6);
assert.equal(yusiChen.zodiacShift, 1);
assert.equal(yusiChen.branchShift, 11);

// Spherical sunrise approximation in local apparent solar time.
function declinationApprox(dayOfYear) {
  return 23.44 * Math.sin(2 * Math.PI * (284 + dayOfYear) / 365);
}
function sunriseLocalSolarHour(latitudeDeg, declinationDeg) {
  const phi = latitudeDeg * Math.PI / 180;
  const dec = declinationDeg * Math.PI / 180;
  const cosH = -Math.tan(phi) * Math.tan(dec);
  if (cosH < -1 || cosH > 1) return null;
  const H = Math.acos(cosH) * 180 / Math.PI;
  return 12 - H / 15;
}
function branchForSolarHour(hour) {
  if (hour >= 3 && hour < 5) return '寅';
  if (hour >= 5 && hour < 7) return '卯';
  if (hour >= 7 && hour < 9) return '辰';
  return 'outside_YinMaoChen';
}
const sunriseControls = [];
for (const [label, day] of [['1113_candidate_Gregorian_Jan21',21], ['1113_candidate_Gregorian_Jan22',22]]) {
  const dec = declinationApprox(day);
  for (const latitude of [25,30,35,36,40]) {
    const hour = sunriseLocalSolarHour(latitude, dec);
    sunriseControls.push({label, dayOfYear:day, latitude, declinationDeg:+dec.toFixed(3), sunriseLocalApparentHour:+hour.toFixed(4), branch:branchForSolarHour(hour)});
  }
}
function criticalLatitudeForSunriseHour(hour, declinationDeg) {
  const hourAngle = (12 - hour) * 15 * Math.PI / 180;
  const dec = declinationDeg * Math.PI / 180;
  return Math.atan(-Math.cos(hourAngle) / Math.tan(dec)) * 180 / Math.PI;
}
const criticalLatitudeAtSeven = {
  jan21: +criticalLatitudeForSunriseHour(7, declinationApprox(21)).toFixed(4),
  jan22: +criticalLatitudeForSunriseHour(7, declinationApprox(22)).toFixed(4)
};
const seasonalMidLatitude = {
  latitude:35,
  winterSunrise:+sunriseLocalSolarHour(35,-23.44).toFixed(4),
  winterBranch:branchForSolarHour(sunriseLocalSolarHour(35,-23.44)),
  summerSunrise:+sunriseLocalSolarHour(35,23.44).toFixed(4),
  summerBranch:branchForSolarHour(sunriseLocalSolarHour(35,23.44))
};
assert.equal(seasonalMidLatitude.winterBranch, '辰');
assert.equal(seasonalMidLatitude.summerBranch, '寅');

const result = {
  status:'PASS',
  operator:{
    branchCoordinate:'M_branch = (SunBranch + EastAnchor - BirthHour) mod 12',
    zodiacCoordinate:'M_sign = (SunSign + BirthHour - EastAnchor) mod 12',
    signBranchMapping:'Aries=戌, Taurus=酉, Gemini=申, Cancer=未, Leo=午, Virgo=巳, Libra=辰, Scorpio=卯, Sagittarius=寅, Capricorn=丑, Aquarius=子, Pisces=亥',
    interpretation:'The apparent direction reversal is a coordinate-basis issue: branch labels and zodiac-sign labels run in opposite directions in this mapping.'
  },
  independentExamples:{yusiChen,xixiaChen,zhangGuoYou,maoBirth},
  fixedMao1113:{Aquarius:fixedAquarius,Pisces:fixedPisces},
  seasonal1113,
  sunriseControls,
  criticalLatitudeAtSeven,
  seasonalMidLatitude,
  priorError:'The earlier GZ1265 script added the branch-coordinate offset (Mao - birthHour) directly to the zodiac-sign index. The You→Mao six-step example was symmetric and did not expose this. The non-symmetric Chen examples resolve the orientation; prior Aries/Taurus outputs are superseded.',
  limits:[
    'The 1113 Gregorian candidate dates are provisional conversions from the two competing Julian dates; the existing one-day source discrepancy remains OPEN. The 1268-08-06 Julian date in GZ1262 is a calendar control and is not yet proven to be the 1268 chart birth date.',
    'Sunrise values are approximate spherical-geometry controls in local apparent solar time; no refraction, terrain, elevation, historical clock realization, or confirmed birthplace is included.',
    'A seasonal Chen anchor would reproduce 1113 Scorpio only under the Aquarius solar-sign hypothesis; the actual 1113 solar sign and birthplace remain unverified.'
  ]
};
console.log(JSON.stringify(result,null,2));
