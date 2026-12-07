import fs from 'node:fs';
function run(old){
const rows=old.sample,mod=(x,n)=>((x%n)+n)%n,at=(d,h)=>rows[mod(d,5)*12+h],unique=a=>[...new Set(a)].sort((a,b)=>a-b);
if(rows.length!==60||rows.some((r,i)=>r.i!==i||r.d!==Math.floor(i/12)||r.z!==i%12))throw Error("source");
const days=Array.from({length:420},(_,d)=>d);
const fibers=Array.from({length:7},(_,w)=>Array.from({length:12},(_,h)=>{
const ds=days.filter(d=>d%7===w),han=unique(ds.map(d=>at(d,h).han)),tib=unique(ds.map(d=>at(d,h).tib));
return{w,h,days:ds.length,dayStems:unique(ds.map(d=>d%10)),dayBranches:unique(ds.map(d=>d%12)),han,tib,hanCounts:han.map(k=>ds.filter(d=>at(d,h).han===k).length),tibCounts:tib.map(k=>ds.filter(d=>at(d,h).tib===k).length),matched:ds.filter(d=>at(d,h).han===at(d,h).tib).length};})).flat();
const offsets=Array.from({length:6},(_,k)=>(k+1)*7).map(lag=>{
const pairs=rows.map(({d,z,han,tib})=>({d,h:z,hanDelta:mod(at(d+lag,z).han-han,10),tibDelta:mod(at(d+lag,z).tib-tib,10)}));
return {lag,hanDeltas:unique(pairs.map(x=>x.hanDelta)),tibDeltas:unique(pairs.map(x=>x.tibDelta)),sameHan:pairs.filter(x=>x.hanDelta===0).length,sameTib:pairs.filter(x=>x.tibDelta===0).length,discriminator:pairs.filter(x=>x.hanDelta!==x.tibDelta).length,pairs};});
const controls=Array.from({length:12},(_,h)=>({h,knownDayStem:rows.filter(x=>x.z===h).map(x=>({dayClass:x.d,han:x.han,tib:x.tib})),distinguishes:rows.filter(x=>x.z===h&&x.han!==x.tib).length}));
const checks=[fibers.length===84,fibers.every(f=>f.days===60&&f.dayStems.length===10&&f.dayBranches.length===12),fibers.every(f=>f.han.length===5&&f.hanCounts.every(n=>n===12)),offsets[0].hanDeltas.join()==="4",offsets[4].sameHan===60&&offsets[4].sameTib===60,offsets.filter(x=>x.lag!==35).every(x=>x.sameHan===0),controls.reduce((s,x)=>s+x.distinguishes,0)===rows.filter(x=>x.han!==x.tib).length,offsets[0].discriminator>0];
if(!checks.every(Boolean))throw Error(JSON.stringify({checks,offsets:offsets.map(({pairs,...x})=>x)}));
return{scope:"P2693 catalogue weekday/hour addresses only; historical manuscript date and original glyphs not independently verified; 420-day abstract common cycle, no assignment to historical dates; reuse GZ799 frozen model outputs, not claim Tibetan historical use in P2693. Weekly lookup counterfactual repeats same hour after 7 days. Compare increments to eliminate constant offset; not all nonaffine generators.",fibers,offsets,controls,checks};}
console.log(JSON.stringify(run(JSON.parse(fs.readFileSync(new URL('../原始证据/GZ799_周公孔子月时三数降维与太白阴经五日起干实际输出_chatgpt.json',import.meta.url),'utf8'))),null,2));
