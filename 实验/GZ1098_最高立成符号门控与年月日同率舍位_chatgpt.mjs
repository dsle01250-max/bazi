const input={
  "day": [
    10,
    20,
    30,
    39,
    49,
    59,
    69,
    79,
    89,
    99,
    108,
    118,
    128,
    138,
    148,
    158,
    168,
    177,
    187,
    197,
    207,
    217,
    227,
    237,
    246,
    256,
    266,
    276,
    286,
    296
  ],
  "month": [
    [
      4,
      56
    ],
    [
      9,
      42
    ],
    [
      14,
      37
    ],
    [
      19,
      23
    ],
    [
      24,
      19
    ],
    [
      29,
      5
    ],
    [
      34,
      1
    ],
    [
      38,
      47
    ],
    [
      43,
      42
    ],
    [
      48,
      28
    ],
    [
      53,
      24
    ],
    [
      58,
      10
    ]
  ],
  "yearRateInterval": {
    "lo": 58.224666666666664,
    "hi": 58.225
  },
  "yearRateFit": 58.22453846153846,
  "total630": 1747,
  "small29": 1689,
  "small30": 1747,
  "total660": 0,
  "zeroYearPaper": 0,
  "zeroYearCodex": 58,
  "baseApogee": 321660
};
function run(x){const tests=[],assert=(v,s)=>{if(!v)throw Error(s);tests.push(s)};const day=x.day.map((v,i)=>({d:i+1,v})),month=x.month.map(([s,u],i)=>({d:Math.ceil((i+1)/2)*30+Math.floor((i+1)/2)*29,v:s*60+u}));const bounds=r=>({lo:Math.max(...r.map(a=>(a.v-.5)/a.d)),hi:Math.min(...r.map(a=>(a.v+.5)/a.d))});const yr={lo:x.yearRateInterval.lo*60/(10631/30),hi:x.yearRateInterval.hi*60/(10631/30)};const d=bounds(day),m=bounds(month),both=bounds([...day,...month]);const join={lo:Math.max(yr.lo,both.lo),hi:Math.min(yr.hi,both.hi)};const stats=(r,k)=>{const v=r.map(a=>({...a,res:a.v-k*a.d}));return {n:v.length,max:Math.max(...v.map(a=>Math.abs(a.res))),rms:Math.sqrt(v.reduce((s,a)=>s+a.res*a.res,0)/v.length),outside:v.filter(a=>Math.abs(a.res)>.5+1e-10)}};const k=(both.lo+both.hi)/2;const gate={signedBefore:-x.total630+x.small29,absoluteBefore:x.total630+x.small29,signedAtCarry:-x.total630+x.small30,absoluteAtCarry:x.total630+x.small30,after:x.total660};gate.signedCarryJump=gate.after-gate.signedAtCarry;gate.absoluteCarryJump=gate.after-gate.absoluteAtCarry;assert(day.length===30&&month.length===12,"42 source rows");assert(d.lo<=d.hi&&m.lo<=m.hi,"individual rounding intervals nonempty");assert(both.lo<=both.hi,"common day/month micro rounding feasible");assert(join.lo<=join.hi,"common rate with 59 prior year rows feasible");assert(gate.signedCarryJump===0&&gate.absoluteCarryJump===-3494,"signed block closure; magnitude negative control");assert(x.zeroYearPaper!==x.zeroYearCodex,"first small-year electronic variant retained");const shared=(join.lo+join.hi)/2;return {input:x,day,month,bounds:{day:d,month:m,both,year:yr,join},sharedMicroPerDay:shared,sharedArcsecPerDay:shared/60,sharedArcsecPerLunarYear:shared/60*(10631/30),sharedAnnualArcsec:shared/60*365.2421874,dayStats:stats(day,shared),monthStats:stats(month,shared),gate,palace30days:shared/60*30,palace31days:shared/60*31,palace29days:shared/60*29,tests};}
console.log(JSON.stringify(run(input),null,2));
