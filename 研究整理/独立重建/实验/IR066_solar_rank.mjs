// IR066: exact solar rank lattice; historical lunar month lengths and winter anchor external.
const D=8400*360,Y=3068055,mod=(x,m)=>(x%m+m)%m;
function lattice(y,round=Math.floor,phase=true){
 const n=7070138+y-822,r=phase?mod(n*Y,8400)*360:0;
 return {y,r,days:Array.from({length:361},(_,k)=>round((r+k*Y)/D)-round(r/D))};
}
function misses(ds){return ds.slice(0,-1).flatMap((v,i)=>ds[i+1]-v===2?[v+1]:[])}
const records=[
 {year:998,lengths:[30,30,29,30,30,29],winter:[11,26],miss:[[7,1],[9,11],[11,21]],qi:[[15,7,8],[16,7,23],[17,8,8],[18,8,23],[19,9,8],[20,9,24],[21,10,10],[22,10,25],[23,11,10],[25,12,11],[26,12,26]],equinox:[8,23],sunrise:[8,25]},
 {year:999,lengths:[30,29,30,30,30,29],winter:[11,7],miss:[[8,5],[10,15],[12,25]],qi:[[16,7,4],[17,7,19],[18,8,4],[19,8,20],[20,9,6],[21,9,21],[22,10,6],[23,10,22],[25,11,22],[26,12,7],[27,12,22]],equinox:[8,4],sunrise:[8,7]}
];
const obs=records.map(r=>{
 const offset=([m,d])=>r.lengths.slice(0,m-7).reduce((a,b)=>a+b,0)+d-1;
 const anchor=offset(r.winter),rel=a=>offset(a)-anchor;
 const predict=(round,phase)=>{
  const a=lattice(r.year,round,phase).days,b=lattice(r.year+1,round,phase).days;
  const dates=a.slice(0,-1).map(x=>x-a[360]).concat(b);
  const mm=misses(a).map(x=>x-a[360]).concat(misses(b));
  const low= -anchor,high=r.lengths.reduce((s,x)=>s+x,0)-anchor;
  const expected=mm.filter(x=>x>=low&&x<high);
  return {miss:expected,missingExact:expected.join(',')===r.miss.map(rel).join(','),missMatches:r.miss.filter(x=>expected.includes(rel(x))).length,
    qi:r.qi.map(([k,m,d])=>({k,observed:rel([m,d]),predicted:k<24?a[k*15]-a[360]:b[(k-24)*15]})),
    equinoxPlus2:dates[dates.indexOf(rel(r.equinox))+2],recordedSunrise:rel(r.sunrise),fixedPlus2:rel(r.equinox)+2};
 };
 return {year:r.year,anchor:r.winter,observedMissing:r.miss.map(rel),native:predict(Math.floor,true),ceil:predict(Math.ceil,true),zeroEpoch:predict(Math.floor,false)};
});
const histogram={year:{},gap:{},season:{},soil:{},stemDrift:{}};const inc=(h,k)=>h[k]=(h[k]??0)+1;
let totalMiss=0,totalRank=0,soilSame=0,allExact=true,allContiguous=true,soilChange=0;
for(let y=862;y<=1684;y++){
 const a=lattice(y).days,b=lattice(y+1).days,miss=misses(a);
 inc(histogram.year,a[360]);totalMiss+=miss.length;totalRank+=360;
 const ds=a.slice(0,-1).concat(b.map(x=>x+a[360]));
 for(let j=0;j<miss.length-1;j++)inc(histogram.gap,miss[j+1]-miss[j]);
 const next=misses(b)[0]+a[360];inc(histogram.gap,next-miss.at(-1));
 allExact&&=miss.length===a[360]-360&&new Set(a.slice(0,-1)).size===360;
 allContiguous&&=a.slice(1).every((x,i)=>[1,2].includes(x-a[i]));
 for(let k=0;k<4;k++){const s=27+90*k,e=s+18;
  const length=ds[e]-ds[s];inc(histogram.soil,length);inc(histogram.season,ds[e+72]-ds[e]);
  soilSame+=+(length===18);soilChange+=+(length!==18);
 }
 for(let k=0;k<6;k++)inc(histogram.stemDrift,a[60*(k+1)]-a[60*k]-60);
}
const checks={solarYear360:allExact,gaps1or2:allContiguous,missingInterval69or70:Object.keys(histogram.gap).every(k=>['69','70'].includes(k)),historicalMissing:obs.every(r=>r.native.missingExact),historicalQi:obs.every(r=>r.native.qi.every(q=>q.predicted===q.observed)),historicalCeil:obs.every(r=>r.ceil.missingExact),historicalZeroPhase:obs.every(r=>r.zeroEpoch.missingExact),rankSunrise:obs.every(r=>r.native.equinoxPlus2===r.native.recordedSunrise),civilSunrise:obs.every(r=>r.native.fixedPlus2===r.native.recordedSunrise),allSoil18Civil:soilChange===0,sexagenaryPreservedByRank:Object.keys(histogram.stemDrift).every(k=>k==='0')};
console.log(JSON.stringify({scope:'exact rational solar lattice, 862–1684 conditional calendar cycles; 998/999 winter dates and month lengths from published transcriptions; no independent lunar calendar reconstruction',yearDays:Y/8400,stepDays:Y/D,obs,histogram,totalMiss,totalRank,soilSame,soilChange,checks},null,2));
