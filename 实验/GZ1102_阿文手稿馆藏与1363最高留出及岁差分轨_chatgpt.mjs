const input={
  "k": 0.1643067444266767,
  "oldRateBoundsMicro": {
    "lo": 9.858376446242122,
    "hi": 9.858432884959083
  },
  "yearSolar": 365.2421874,
  "yearLunar": 354.3666666666667,
  "A0": 321660,
  "A1": 327680,
  "dates": {
    "holdout": [
      1363,
      3,
      10
    ],
    "candidate660": [
      1262,
      11,
      15
    ],
    "earlierStart": [
      1238,
      8,
      1
    ],
    "earlierEnd": [
      1238,
      8,
      31
    ]
  },
  "venus": 277560,
  "precession": {
    "arabicMinutes": 4,
    "years": 5,
    "yearRate73": 49.31506849315068
  }
};
function run(x){const tests=[],assert=(b,s)=>{if(!b)throw Error(s);tests.push(s)};const jd=([y,m,d])=>{let a=Math.floor((14-m)/12);y+=4800-a;m+=12*a-3;return d+Math.floor((153*m+2)/5)+365*y+Math.floor(y/4)-32083};const anchor=jd(x.dates.holdout),delta=x.A1-x.A0;const rates=[{name:"frozen Huihui",k:x.k},{name:"60 arcsec per solar year",k:60/x.yearSolar},{name:"60 arcsec per lunar year",k:60/x.yearLunar},{name:"73 solar years per degree",k:3600/73/x.yearSolar},{name:"4 arcmin per 5 lunar years",k:48/x.yearLunar}];const grid=Object.entries(x.dates).filter(([n])=>n!=="holdout").map(([n,date])=>{const dt=anchor-jd(date);return {name:n,jdn:jd(date),dt,models:rates.map(r=>({name:r.name,pred:r.k*dt,res:r.k*dt-delta}))}});const implied=rates.map(r=>({name:r.name,days:delta/r.k,jdn:anchor-delta/r.k}));const prec={lunarAsSolar:48,converted:48*x.yearSolar/x.yearLunar,oneDegree73Solar:3600/73,differencePerCentury:(48*x.yearSolar/x.yearLunar-48)*100};const separation=(x.A0-x.venus)/3600;
assert(delta===6020,"new secondary-source solar apogee differential 6020 arcsec");assert(grid[0].dt>36000&&grid[0].dt<37000,"candidate date interval about century");assert(Math.abs(grid[0].models[0].res)<30,"frozen rate candidate residual <30 arcsec");assert(grid.slice(1).every(a=>Math.abs(a.models[0].res)>1300),"1238 August conditional negative control");assert(Math.abs(grid[0].models[3].res)>1000,"separate precession not interchangeable");assert(Math.abs(grid[0].models[2].res)>100,"60 per lunar year not interchangeable");assert(separation===12.25,"sun Venus base difference matches 12 deg 15 arcmin");return {input:x,anchor,delta,rates,grid,implied,prec,separation,tests};}
console.log(JSON.stringify(run(input),null,2));
