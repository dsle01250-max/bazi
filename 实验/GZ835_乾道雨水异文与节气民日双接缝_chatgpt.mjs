import fs from 'node:fs';
function run(old){
const rows=old.results.map(m=>{
 const Q=m.qi, seams=m.seams.slice(0,23).map((s,k)=>{
 const t=m.frac+(k+1)*Q, rem=Math.ceil(t-1e-10)-t, next=m.seams[k+1], lastIndex=s.n-2+m.offset, prevRate=1+(s.initial+lastIndex*s.dd)/10000,nextRate=1+next.initial/10000, midnight=s.seam+rem*(prevRate-nextRate);
 const bound=Q/10000, annualRed=m.name==="Jiyuan"?7937/583200:409.05/30000, driftBound=.101*annualRed/24;
 return{k:k+1,t,remaining:rem,qiSeam:s.seam,prevRate,nextRate,midnight,rateOnlyBound:bound,driftBound,exceedsBoth:Math.abs(midnight)>bound+driftBound,overlap:s.seam>1e-10,gap:s.seam< -1e-10,conditionalGapOrOverlapWidth:Math.abs(s.seam),targetDisplacementHalfShi:24*Math.abs(s.seam)/Math.min(prevRate,nextRate)};
 });
 const values=seams.map(s=>s.midnight), lo=Math.min(...values),hi=Math.max(...values);
 return{name:m.name,offset:m.offset,rounding:m.rounding,seams,overlaps:seams.filter(s=>s.overlap).length,gaps:seams.filter(s=>s.gap).length,maxMidnight:Math.max(...values.map(Math.abs)),minimaxResidual:(hi-lo)/2,bestConstant:(hi+lo)/2,exceedsBoth:seams.filter(s=>s.exceedsBoth).length};
});
const diffs=rows.filter(x=>x.name==="Qiandao-derived").map(x=>{const y=rows.find(z=>z.name==="Qiandao-literal-rain"&&z.offset===x.offset&&z.rounding===x.rounding);return{offset:x.offset,rounding:x.rounding,deltas:x.seams.map((s,i)=>({k:s.k,delta:y.seams[i].qiSeam-s.qiSeam,midnightDelta:y.seams[i].midnight-s.midnight})).filter(s=>Math.abs(s.delta)>1e-9)}});
const checks=[rows.length===12,rows.every(r=>r.seams.length===23),rows.every(r=>r.gaps+r.overlaps===23),rows.every(r=>r.minimaxResidual>0),diffs.every(d=>d.deltas.length===2),diffs.every(d=>d.deltas[0].k===4&&Math.abs(d.deltas[0].delta-.0091)<1e-10),diffs.every(d=>d.deltas[1].k===5&&Math.abs(d.deltas[1].delta+.0091)<1e-10),diffs.every(d=>d.deltas.every(x=>Math.abs(x.delta-x.midnightDelta)<1e-10))];if(!checks.every(Boolean))throw Error(JSON.stringify(checks));
return {scope:"Reuse frozen GZ834 seam outputs, not recompute rates. 23 internal boundaries only. Previous-rate extrapolation to next midnight is diagnostic counterfactual, not historical rule; L334 reanchors next midnight. Bound only one final rate quantum per day plus smooth same-frame annual quadratic correction; not compound stage rounding. Gap/overlap applies independent split-at-qi model and not necessarily native civil-day interpolation. Drift bound assumes local same continuous frame, no lodge reset.",rows,diffs,checks};
}
const old=JSON.parse(fs.readFileSync(new URL('../原始证据/GZ834_纪元乾道逐日盈缩与气界接缝实际输出_chatgpt.json',import.meta.url),'utf8'));
console.log(JSON.stringify(run(old),null,2));
