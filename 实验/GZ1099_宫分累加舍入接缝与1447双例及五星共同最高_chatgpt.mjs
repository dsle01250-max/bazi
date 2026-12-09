const input={
  "rateMicro": 9.858404665600602,
  "rateBounds": {
    "lo": 9.858376446242122,
    "hi": 9.858432884959083
  },
  "palaceDays": [
    31,
    31,
    31,
    32,
    31,
    31,
    30,
    30,
    29,
    29,
    30,
    30
  ],
  "names": [
    "白羊",
    "金牛",
    "阴阳",
    "巨蟹",
    "狮子",
    "双女",
    "天秤",
    "天蝎",
    "人马",
    "磨羯",
    "宝瓶",
    "双鱼"
  ],
  "fixedStepArcsec": 5,
  "months": [
    {
      "d": 30,
      "v": 296
    },
    {
      "d": 59,
      "v": 582
    },
    {
      "d": 89,
      "v": 877
    },
    {
      "d": 118,
      "v": 1163
    },
    {
      "d": 148,
      "v": 1459
    },
    {
      "d": 177,
      "v": 1745
    },
    {
      "d": 207,
      "v": 2041
    },
    {
      "d": 236,
      "v": 2327
    },
    {
      "d": 266,
      "v": 2622
    },
    {
      "d": 295,
      "v": 2908
    },
    {
      "d": 325,
      "v": 3204
    },
    {
      "d": 354,
      "v": 3490
    }
  ],
  "days": [
    {
      "d": 1,
      "v": 10
    },
    {
      "d": 2,
      "v": 20
    },
    {
      "d": 3,
      "v": 30
    },
    {
      "d": 4,
      "v": 39
    },
    {
      "d": 5,
      "v": 49
    },
    {
      "d": 6,
      "v": 59
    },
    {
      "d": 7,
      "v": 69
    },
    {
      "d": 8,
      "v": 79
    },
    {
      "d": 9,
      "v": 89
    },
    {
      "d": 10,
      "v": 99
    },
    {
      "d": 11,
      "v": 108
    },
    {
      "d": 12,
      "v": 118
    },
    {
      "d": 13,
      "v": 128
    },
    {
      "d": 14,
      "v": 138
    },
    {
      "d": 15,
      "v": 148
    },
    {
      "d": 16,
      "v": 158
    },
    {
      "d": 17,
      "v": 168
    },
    {
      "d": 18,
      "v": 177
    },
    {
      "d": 19,
      "v": 187
    },
    {
      "d": 20,
      "v": 197
    },
    {
      "d": 21,
      "v": 207
    },
    {
      "d": 22,
      "v": 217
    },
    {
      "d": 23,
      "v": 227
    },
    {
      "d": 24,
      "v": 237
    },
    {
      "d": 25,
      "v": 246
    },
    {
      "d": 26,
      "v": 256
    },
    {
      "d": 27,
      "v": 266
    },
    {
      "d": 28,
      "v": 276
    },
    {
      "d": 29,
      "v": 286
    },
    {
      "d": 30,
      "v": 296
    }
  ],
  "examples": [
    {
      "date": "1447-09-10 J",
      "month": 5,
      "day": 27,
      "apogeeMicro": 19965045
    },
    {
      "date": "1447-09-24 J",
      "month": 6,
      "day": 12,
      "apogeeMicro": 19965183
    }
  ],
  "baseApogee": {
    "Sun": 5361,
    "Saturn": 15288,
    "Jupiter": 10808,
    "Mars": 8104,
    "Venus": 4626,
    "Mercury": 12977
  },
  "firstYearVariants": [
    0,
    58
  ]
};
function run(x){
 const tests=[],assert=(b,s)=>{if(!b)throw Error(s);tests.push(s)};
 const k=x.rateMicro/60;
 const modes=[0,1].map(leap=>{let d=0,stepRounded=0;const rows=x.palaceDays.map((p,i)=>{const len=p+(i===11?leap:0);const a={index:i,palace:x.names[i],d,len,exact:k*d,fixed:i*x.fixedStepArcsec,stepRounded,cumulativeRounded:Math.round(k*d),fixedResidual:i*x.fixedStepArcsec-k*d};d+=len;stepRounded+=Math.round(k*len);return a;});return {leap,rows,yearDays:d,yearEnd:{fixed:60,exact:k*d,stepRounded,cumulativeRounded:Math.round(k*d),fixedResidual:60-k*d},maxPalaceStartResidual:Math.max(...rows.map(a=>Math.abs(a.fixedResidual))),allLocalStepsRoundTo5:rows.every(a=>Math.round(a.len*k)===5),differentAddresses:rows.filter(a=>a.fixed!==a.cumulativeRounded).map(a=>a.index)}});
 const e=x.examples.map(a=>({...a,monthMicro:x.months[a.month-1].v,dayMicro:x.days[a.day-1].v,elapsed:x.months[a.month-1].d+a.day}));const dt=e[1].elapsed-e[0].elapsed,observed=e[1].apogeeMicro-e[0].apogeeMicro,tableDelta=e[1].monthMicro+e[1].dayMicro-e[0].monthMicro-e[0].dayMicro;
 const holdout={examples:e,dt,observedMicro:observed,tableDeltaMicro:tableDelta,continuousMicro:x.rateMicro*dt,tableMinusReportedMicro:tableDelta-observed,continuousMinusReportedMicro:x.rateMicro*dt-observed};
 const offsets=Object.entries(x.baseApogee).map(([name,v])=>({name,baseArcmin:v,commonA1:v*60+1234,commonA2:v*60+1234+55}));const rel=offsets.slice(1).map(a=>({name:a.name,first:a.commonA1-offsets[0].commonA1,second:a.commonA2-offsets[0].commonA2}));
 const variant=x.firstYearVariants.map(v=>({value:v,residualArcsec:v-x.rateMicro/60*(10631/30)}));
 assert(modes[0].yearDays===365&&modes[1].yearDays===366,"native palace year lengths");
 assert(modes.every(a=>a.allLocalStepsRoundTo5),"all 29 to 32 day steps round to 5 arcsec");
 assert(modes[0].differentAddresses.length===5,"repeated rounding differs from cumulative rounding at five addresses");
 assert(modes[0].yearEnd.cumulativeRounded===60&&modes[1].yearEnd.cumulativeRounded===60,"annual rounded endpoint cannot discriminate");
 assert(dt===14&&tableDelta===observed&&observed===138,"second published example differential holdout closes");
 assert(Math.abs(holdout.continuousMinusReportedMicro)<.02,"continuous prior rate predicts published 14-day differential");
 assert(rel.every(a=>a.first===a.second),"shared apogee correction preserves pairwise base offsets (conditional)");
 assert(Math.abs(variant[1].residualArcsec)<.5&&Math.abs(variant[0].residualArcsec)>58,"first-year variants discriminated mathematically");
 return {input:x,modes,holdout,relativeOffsets:rel,variant,tests,initialFailedHypothesis:"expected palace-start continuous residual >1 arcsec; actual .725361; replaced with explicit distinct rounded-address comparison"};
}
console.log(JSON.stringify(run(input),null,2));
