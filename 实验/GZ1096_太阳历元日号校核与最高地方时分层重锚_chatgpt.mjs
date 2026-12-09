const input={
  "rows": [
    [
      "Hijri solar",
      622,
      3,
      18,
      622,
      3,
      21,
      1948320
    ],
    [
      "Hijri lunar",
      622,
      7,
      16,
      622,
      7,
      19,
      1948440
    ],
    [
      "Sultani solar",
      1437,
      3,
      11,
      1437,
      3,
      20,
      2245992
    ],
    [
      "Sultani lunar",
      1437,
      7,
      5,
      1437,
      7,
      14,
      2246108
    ],
    [
      "Jamal solar",
      1262,
      3,
      13,
      1262,
      3,
      20,
      2182075
    ],
    [
      "Jamal lunar",
      1262,
      11,
      15,
      1262,
      11,
      22,
      2182322
    ],
    [
      "Huihui solar",
      598,
      12,
      20,
      598,
      12,
      22,
      1939831
    ],
    [
      "Huihui lunar",
      598,
      4,
      13,
      598,
      4,
      15,
      1939582
    ],
    [
      "Oepyeon solar",
      599,
      3,
      19,
      599,
      3,
      21,
      1939920
    ],
    [
      "Oepyeon lunar",
      598,
      4,
      11,
      598,
      4,
      13,
      1939578
    ]
  ],
  "nC": 3548.3302777777776,
  "nS": 3548.327025576231,
  "aC": 0.16427456101693472,
  "aS": 0.14091446511953168,
  "dt": -0.02272222222222224,
  "localSolarArcsec": -80.62595541565314,
  "oldEffectiveEpoch": 1939579,
  "oldEpochShift": 8861,
  "oldMeanRate": 3548.3305,
  "oldPhaseResidual": -0.4395,
  "apS": 90.5,
  "apC": 89.35
};
function run(x){
const assert=(b,s)=>{if(!b)throw Error(s);tests.push(s)},tests=[];
function jdn(y,m,d,g){const a=Math.floor((14-m)/12),Y=y+4800-a,M=m+12*a-3;return d+Math.floor((153*M+2)/5)+365*Y+Math.floor(Y/4)+(g?-Math.floor(Y/100)+Math.floor(Y/400)-32045:-32083)}
const rows=x.rows.map(([name,y,m,d,Y,M,D,p])=>({name,j:jdn(y,m,d,false),g:jdn(Y,M,D,true),printed:p,delta:p-jdn(y,m,d,false)}));
assert(rows.every(r=>r.j===r.g),"ten Julian/Gregorian pairs agree");
assert(rows.filter(r=>r.delta===0).length===9,"nine printed JDN agree");
assert(rows[7].delta===2,"Huihui lunar two-day print discrepancy");
assert(x.oldEffectiveEpoch-rows[9].j===1,"old effective epoch separate by one day");
assert(rows[1].j-x.oldEffectiveEpoch===x.oldEpochShift,"reuse 8861-day historical anchor");
const dt=rows[3].j-rows[5].j;
const delta={days:dt,apogeeCReanchored:x.apC+dt*x.aC/3600,apogeeS:x.apS,meanRateOnlyDriftArcsec:dt*(x.nC-x.nS),oneDayArcsec:x.nC,twoDayArcsec:2*x.nC,localTimeArcsec:x.nC*x.dt,localTimeMinutes:x.dt*1440};
delta.apogeeResidualDeg=delta.apogeeCReanchored-delta.apogeeS;
delta.oneDayToLocalRatio=Math.abs(delta.oneDayArcsec/delta.localTimeArcsec);
assert(dt===63786,"paper solar-table epoch day difference");
assert(Math.abs(delta.localTimeArcsec-x.localSolarArcsec)<0.01,"reuse GZ137 solar local-time shift within .01 arcsec");
assert(Math.abs(delta.localTimeArcsec)<100&&delta.oneDayArcsec>3500,"local-time correction cannot mask integer day");
const wrap=x=>((x%1296000)+1296000)%1296000;
const state=(l,a,n,r,t)=>[wrap(l+n*t),wrap(a+r*t)];
const L0=123456,A0=345678,shift=8861;const shifted=state(L0,A0,x.nC,x.aC,shift);
let max=0,wrong=0;for(const t of [-30000,-1,0,1,365,63786]){const orig=state(L0,A0,x.nC,x.aC,t);const same=state(...shifted,x.nC,x.aC,t-shift);const bad=state(shifted[0],A0,x.nC,x.aC,t-shift);for(let i=0;i<2;i++){const d=(a,b)=>Math.abs(wrap(a-b+648000)-648000);max=Math.max(max,d(orig[i],same[i]));wrong=Math.max(wrong,d(orig[i],bad[i]))}}
assert(max<1e-6,"synthetic two-state reanchor identity");
assert(wrong>1000,"negative control missing apogee reanchor");
return {scope:"E1 calendar arithmetic and conditional same-frame model; no historic absolute solar longitude fit",input:x,rows,delta,synthetic:{maxArcsec:max,missingApogeeMaxArcsec:wrong},tests};
}
console.log(JSON.stringify(run(input),null,2));
