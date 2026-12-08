// GZ939 conditional independent experiment
import {readFileSync} from 'node:fs';
const old=JSON.parse(readFileSync(new URL('../原始证据/GZ614_五方配筹与纳音实际输出_chatgpt.json',import.meta.url),'utf8'));
const prev=JSON.parse(readFileSync(new URL('../原始证据/GZ938_纳音旺位互换与时柱本命角色重锚实际输出_chatgpt.json',import.meta.url),'utf8'));
function solve(old,prev){
const m=(x,n)=>(x%n+n)%n,birth={水:8,火:2,木:11,金:5,土:8},R=old.sex,st=(e,i)=>m(i%12-birth[e],12),weak=[7,9],broad=[1,6,7,9],months=R.flatMap(y=>Array.from({length:12},(_,k)=>{let b=(2+k)%12,s=(2*(y.i%5)+2+k)%10,M=R.find(x=>x.i%12===b&&x.i%10===s);return {y:y.i,M:M.i,F:m(M.i-9,60)}})),idx=Object.fromEntries(R.map(x=>[x.pillar,x.i])),counts={},examples={};
const flags=["self","year","hour"],key=(m,same)=>m+(same?"_same":"_all");
for(let W of [weak,broad]){let name=W.length===2?"strict":"broad";counts[name]={};examples[name]={};for(let model of flags)for(let same of [false,true]){let k=key(model,same);counts[name][k]={n:0,parityDiff:0,elementDiff:0,hours:{}};}
for(let {y,M,F} of months)for(let hrow of prev.dayCandidates){let h=idx[hrow.hour];for(let d of R.filter(d=>(2*(d.i%5)+h%12)%10===h%10).map(d=>d.i)){const inputs=[y,M,d,F],same=R[y].element===R[h].element,pd=y%2!==h%2;
for(let model of flags){if(!inputs.every(i=>W.includes(st(model==="self"?R[i].element:model==="year"?R[y].element:R[h].element,i))))continue;
for(let required of [false,true]){if(required&&!same)continue;let k=key(model,required),c=counts[name][k];c.n++;c.parityDiff+=+pd;c.elementDiff+=+!same;c.hours[R[h].pillar]=(c.hours[R[h].pillar]||0)+1;let e=examples[name];if(!e[k])e[k]=[y,M,d,h,F].map(i=>R[i].pillar);}}}}}
const allowableStages=[-9,-10].map(delta=>({delta,strict:weak.filter(x=>weak.includes(m(x+delta,12))),broad:broad.filter(x=>broad.includes(m(x+delta,12)))}));
const laterExamples=[["丁酉","癸卯","癸卯","辛酉"],["庚子","己卯","癸卯","辛酉"]].map(ps=>{let [y,M,d,h]=ps.map(p=>idx[p]);return {ps,monthLegal:(2*(y%5)+M%12+(M%12<2?12:0))%10===M%10,hourLegal:(2*(d%5)+h%12)%10===h%10,yearNayin:R[y].element,dayNayin:R[d].element,hourNayin:R[h].element,dayHourCross:[st(R[d].element,h),st(R[h].element,d)]}});
const checks={base86400:months.length*prev.dayCandidates.length*12===86400,strictSelf110:counts.strict.self_all.n===110,strictSame22:counts.strict.self_same.n===22,strictUnifiedZero:counts.strict.year_all.n===0&&counts.strict.hour_all.n===0,parity22:counts.strict.self_same.parityDiff===22,broadSelf1176:counts.broad.self_all.n===1176,broadUnified800:counts.broad.year_all.n===800&&counts.broad.hour_all.n===800,monthFetusProof:allowableStages[0].strict.length===0,broadSame160:counts.broad.year_same.n===160&&counts.broad.hour_same.n===160,laterPair:laterExamples.every(x=>x.dayHourCross.join()==="4,4"&&x.hourLegal&&x.monthLegal)};
if(!Object.values(checks).every(Boolean))throw Error(JSON.stringify({checks,laterExamples}));return {scope:"conditional formal columns, not actual historical dates; F=M-9, five tiger/five rat; same element condition from later Sanming self-wang examples, not proven necessary; broad set is sensitivity only; later named examples for gongmou not gongduo",base:months.length*prev.dayCandidates.length*12,counts,examples,allowableStages,laterExamples,checks};
}
console.log(JSON.stringify(solve(old,prev),null,2));
