import assert from 'node:assert/strict';

const triplicity = {
  Fire: { signs:['Aries','Leo','Sagittarius'], day:['Sun','Jupiter','Saturn'], night:['Jupiter','Sun','Saturn'] },
  Earth: { signs:['Taurus','Virgo','Capricorn'], day:['Venus','Moon','Mars'], night:['Moon','Venus','Mars'] },
  Air: { signs:['Gemini','Libra','Aquarius'], day:['Saturn','Mercury','Jupiter'], night:['Mercury','Saturn','Jupiter'] },
  Water: { signs:['Cancer','Scorpio','Pisces'], day:['Venus','Mars','Moon'], night:['Mars','Venus','Moon'] }
};
const chartTriplicityFields = [
  {field:'本命位三方主',sign:'Scorpio',element:'Water',actual:['Mars','Venus','Moon']},
  {field:'榮祿位三方主',sign:'Leo',element:'Fire',actual:['Jupiter','Sun','Saturn']},
  {field:'福德位三方主',sign:'Virgo',element:'Earth',actual:['Moon','Venus','Mars']}
];
for (const row of chartTriplicityFields) {
  assert.ok(triplicity[row.element].signs.includes(row.sign));
  assert.deepEqual(row.actual,triplicity[row.element].night,`${row.field} should match nocturnal ${row.element} rulers`);
}
const natalPresidingSign='Sagittarius';
assert.ok(triplicity.Fire.signs.includes(natalPresidingSign));
assert.deepEqual(triplicity.Fire.night,chartTriplicityFields[1].actual);

const branchCycle=['子','丑','寅','卯','辰','巳','午','未','申','酉','戌','亥'];
const zodiacCycle=['Aries','Taurus','Gemini','Cancer','Leo','Virgo','Libra','Scorpio','Sagittarius','Capricorn','Aquarius','Pisces'];
const signToBranch={Aries:'戌',Taurus:'酉',Gemini:'申',Cancer:'未',Leo:'午',Virgo:'巳',Libra:'辰',Scorpio:'卯',Sagittarius:'寅',Capricorn:'丑',Aquarius:'子',Pisces:'亥'};
const branchToSign=Object.fromEntries(Object.entries(signToBranch).map(([s,b])=>[b,s]));
const bi=x=>branchCycle.indexOf(x), si=x=>zodiacCycle.indexOf(x);
function calculateAscendant(sunSign,birthHour,anchor='卯') {
  const sunBranch=signToBranch[sunSign];
  const branchShift=(bi(anchor)-bi(birthHour)+12)%12;
  const resultBranch=branchCycle[(bi(sunBranch)+branchShift)%12];
  const resultSign=branchToSign[resultBranch];
  const zodiacShift=(bi(birthHour)-bi(anchor)+12)%12;
  const resultSignByZodiac=zodiacCycle[(si(sunSign)+zodiacShift)%12];
  assert.equal(resultSign,resultSignByZodiac);
  return {sunSign,sunBranch,birthHour,anchor,branchShift,zodiacShift,resultBranch,resultSign};
}

// Two independent non-symmetric coordinate checks and the later Zhang Guo example.
const yusiExample=calculateAscendant('Gemini','辰','卯');
const zhangGuoExample=calculateAscendant('Aquarius','酉','卯');
assert.equal(yusiExample.resultBranch,'未');
assert.equal(yusiExample.resultSign,'Cancer');
assert.equal(zhangGuoExample.resultBranch,'午');
assert.equal(zhangGuoExample.resultSign,'Leo');

const birthHour='丑', targetAnchor='卯';
const solarSignScenarios=[
  {basis:'unadjusted 724 Table 4.9',sunSign:'Aquarius'},
  {basis:'precession-updated 724 boundary (historical rates)',sunSign:'Pisces'}
];
const maoAnchorResults=solarSignScenarios.map(x=>({
  ...x,
  ...calculateAscendant(x.sunSign,birthHour,targetAnchor)
}));
assert.equal(bi(targetAnchor),3);
assert.equal(bi(birthHour),1);
assert.equal(maoAnchorResults[0].branchShift,2);
assert.equal(maoAnchorResults[0].zodiacShift,10);
assert.equal(maoAnchorResults[0].resultSign,'Sagittarius');
assert.equal(maoAnchorResults[1].resultSign,'Capricorn');
assert.ok(maoAnchorResults.every(x=>x.resultSign!=='Scorpio'));

const result={
  status:'PASS',
  sourceBasis:{
    primary:'Taisho 1308, vol.21, 452b1-9: 長保元年三月五日 note; 三方主 day/night clause; 以所生時所在宮、充後卯時上宮、以則為本命宮.',
    secondary:'Kotyk 2017 pp.229-230 transcribes 1113 本命位三方主=火金月, 榮祿位三方主=木日土, 福德位三方主=月金火; identifies 本命宮 as Scorpio rising and 本主宮 as Moon sign Sagittarius.',
    laterGloss:'Ming-period Zhang Guo Xing Zong formula, interpreted with the sign/branch coordinate conversion cross-checked against the Xitian Yusi Jing worked example.'
  },
  triplicityMatches:chartTriplicityFields.map(x=>({field:x.field,sign:x.sign,element:x.element,actual:x.actual,expectedNocturnal:triplicity[x.element].night,match:true})),
  natalPresidingSign:{sign:natalPresidingSign,nocturnalTriplicity:triplicity.Fire.night,sameAsTenthPlaceLeoTriplicity:true,interpretation:'Sagittarius and Leo share the fire triplicity; this is a functional correspondence, not proof that 本主宮 and 榮祿位 are the same field.'},
  directionCalibration:{yusiExample,zhangGuoExample,interpretation:'The You-to-Mao example is six steps and cannot distinguish direction because +6 and -6 coincide. The non-symmetric Chen example (Gemini/申 + Chen birth -> Cancer/未) fixes the coordinate conversion.'},
  maoAnchorTest:{birthHour,targetAnchor,chartAscendant:'Scorpio',solarSignScenarios,results:maoAnchorResults,interpretation:'With fixed Mao/East anchor and correct sign-branch conversion, Aquarius gives Sagittarius and Pisces gives Capricorn for a Chou birth; neither reproduces the secondary-source Scorpio ascendant. The earlier Aries/Taurus result was caused by mixing a branch-coordinate offset with a zodiac-sign index and is superseded. The fixed-Mao mismatch remains conditional; seasonal sunrise-anchor variants are tested separately in GZ1266.'},
  assertions:'all passed'
};
console.log(JSON.stringify(result,null,2));
