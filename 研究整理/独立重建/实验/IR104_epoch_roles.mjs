// IR104: civil date label with fractional local day, NOT JD(UT).
// Integer arithmetic in 1/60000 day permits exact 5Y/6.
const U=60000,Y=3652450*6;
const mod=(x,m)=>(x%m+m)%m;
function jdn(y,m,d){const a=Math.floor((14-m)/12),yy=y+4800-a,mm=m+12*a-3;return d+Math.floor((153*mm+2)/5)+365*yy+Math.floor(yy/4)-32083;}
const stem='甲乙丙丁戊己庚辛壬癸',branch='子丑寅卯辰巳午未申酉戌亥';
const dayLabel=d=>{const i=mod(d+49,60);return stem[i%10]+branch[i%12];};
const records=[
{year:1164,rain:jdn(1164,1,26)+20,winter:jdn(1164,12,15),source:'NAOJ 1164 table',scope:'calibration rain; winter consistency'},
{year:1240,rain:jdn(1240,1,26)+19,winter:jdn(1240,12,15),source:'NAOJ 1240 table',scope:'external date-level holdout, not original manuscript'}
];
const n=504,calibration=records[0].rain*U;
const epochs={counterZero:jdn(660,2,15)*U,lunarFirst:jdn(660,2,16)*U,nominalRain:jdn(660,2,18)*U,solarRaw:calibration+3315*6-n*Y,solarEmended:calibration+3335*6-n*Y};
const fmt=x=>(x/U).toFixed(9);
const tests=Object.entries(epochs).map(([name,E])=>{
 const rows=records.flatMap(r=>['rain','winter'].map(event=>{
  const p=E+(r.year-660)*Y+(event==='winter'?Y*5/6:0), day=Math.floor(p/U);
  return {year:r.year,event,predictedLocalDay:fmt(p),observedDay:r[event],predictedLabel:dayLabel(day),observedLabel:dayLabel(r[event]),residualCivilDays:day-r[event]};
 }));
 return {name,epochLocalDay:fmt(E),rows,holdout1240:rows.filter(r=>r.year===1240&&r.residualCivilDays===0).length};
});
const p4071={birth:jdn(930,10,3),reportedCount:22073,spanEpochChoiceDays:(epochs.nominalRain-epochs.counterZero)/U,impliedZero:jdn(930,10,3)-22073,scope:'reuse IR078 failure magnitude; no fit or new origin proposed'};
const out={units:'1/60000 local day; integer part is JDN date label, not UT JD',records,tests,delta:{solarEmendedVsCounterZeroDays:(epochs.solarEmended-epochs.counterZero)/U,solarRawVsCounterZeroDays:(epochs.solarRaw-epochs.counterZero)/U,emendmentMinutes:(epochs.solarEmended-epochs.solarRaw)/U*1440},p4071};
if(tests.find(x=>x.name==='solarRaw').holdout1240!==2||tests.find(x=>x.name==='solarEmended').holdout1240!==2||tests.find(x=>x.name==='nominalRain').holdout1240!==1||tests.find(x=>x.name==='counterZero').holdout1240!==0)throw Error('regression');
console.log(JSON.stringify(out,null,2));
