import {readFileSync} from 'node:fs';
function run(old){
const z="子丑寅卯辰巳午未申酉戌亥",g="坤震坎兑艮离巽乾",mod=x=>(x%12+12)%12,Q=x=>g[old.q[x]];
const rows=[2,1].flatMap(c=>old.dihedral.find(x=>x.sign===-1&&x.c===c).joint.map(x=>{let B=z.indexOf(x.b),J=z.indexOf(x.j);return {...x,B,J,c,key:x.a+x.other,pB:B%2,pJ:J%2,phase:(B+J)%2,nextB:mod(B+(c===1?1:0)),nextJ:mod(J-(c===2?1:0))}})).map(x=>({...x,next:Q(x.nextB)+Q(x.nextJ)}));
const classes=Object.groupBy(rows,x=>x.key),collisions=Object.entries(classes).filter(([k,v])=>v.length===2).map(([k,v])=>({k,v,sameB:v[0].B===v[1].B,sameJ:v[0].J===v[1].J,sameNext:v[0].next===v[1].next}));
const unique=(a,f)=>new Set(a.map(f)).size;
const expanded=rows.flatMap(x=>Array.from({length:12},(_,h)=>({...x,h,k:mod(x.J-h),C:mod(x.J+3-h),Cnom:mod(5-x.B-h),G:h>=3&&h<=8?1:0})));
const keys={raw:Object.keys(classes).length,phase:unique(rows,x=>x.key+x.c),b:unique(rows,x=>x.key+x.B),j:unique(rows,x=>x.key+x.J),pB:unique(rows,x=>x.key+x.pB),pJ:unique(rows,x=>x.key+x.pJ),sum:unique(rows,x=>x.key+x.phase),next:unique(rows,x=>x.key+":"+x.next),withK:unique(expanded,x=>x.key+":"+x.k),withKH:unique(expanded,x=>x.key+":"+x.k+":"+x.h),withKHG:unique(expanded,x=>x.key+":"+x.k+":"+x.h+":"+x.G),withKHPhase:unique(expanded,x=>x.key+":"+x.k+":"+x.h+":"+x.c),withKPhase:unique(expanded,x=>x.key+":"+x.k+":"+x.c)};
const slow=rows.filter(x=>x.c===2).map(x=>({B:x.B,J:x.J,afterJ:mod(x.J-1),before:x.key,after:Q(x.B)+Q(mod(x.J-1)),hidden:Q(x.J)===Q(mod(x.J-1))}));
const fast=rows.filter(x=>x.c===1).map(x=>({B:x.B,J:x.J,afterB:mod(x.B+1),before:x.key,after:Q(mod(x.B+1))+Q(x.J),hidden:Q(x.B)===Q(mod(x.B+1))}));
const tests={old:rows.every(x=>Q(x.B)===x.a&&Q(x.J)===x.other&&mod(x.B+x.J)===x.c),classes:keys.raw===16&&collisions.length===8&&Object.values(classes).filter(x=>x.length===1).length===8,split:collisions.filter(x=>x.sameB).length===4&&collisions.filter(x=>x.sameJ).length===4,phase:keys.phase===24&&keys.sum===24,partial:keys.b===20&&keys.j===20&&keys.pB===20&&keys.pJ===20,next:keys.next===24&&collisions.every(x=>!x.sameNext),hidden:slow.filter(x=>x.hidden).length===4&&fast.filter(x=>x.hidden).length===4,rotation:expanded.every(x=>mod(x.C-x.Cnom)===mod(x.c-2)),joint:keys.withK===192&&keys.withKH===240&&keys.withKHG===240,restore:keys.withKPhase===288&&keys.withKHPhase===288};
for(const [k,v] of Object.entries(tests))if(!v)throw Error(k);
return {rows,collisions,keys,slow,fast,expanded,tests};
}
const old=JSON.parse(readFileSync(new URL('../原始证据/GZ1000_三生五鬼共享空间锚与变爻提升及月将双投影实际输出_chatgpt.json',import.meta.url),'utf8'));
console.log(JSON.stringify(run(old),null,2));
