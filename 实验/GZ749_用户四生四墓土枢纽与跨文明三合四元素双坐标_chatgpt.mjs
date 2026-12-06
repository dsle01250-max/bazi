import {readFileSync} from "node:fs";
function run(old,magic){
const mod=(a,n)=>(a%n+n)%n,checks=[],ok=(n,b)=>{if(!b)throw Error(n);checks.push(n)};
const E=["木","火","金","水"],W=["火","土","风","水"],B=old.months;
const addresses=B.map((branch,i)=>{let q=Math.floor(i/3),r=i%3,t=mod(q+1-r,4);return {i,branch,q,r,season:E[q],stage:["长生","旺","墓"][r],trine:E[t],t,inverse:3*mod(t-1+r,4)+r}});
ok("CRT all 12",addresses.every(x=>x.inverse===x.i)&&new Set(addresses.map(x=>x.t+"/"+x.r)).size===12);
ok("native seasonal guests",old.seasonal.every((x,q)=>x.firstNextElement===addresses[3*q].trine&&x.lastPreviousElement===addresses[3*q+2].trine));
const month=addresses.map(a=>{let r=old.rows.filter(x=>x.m===a.i);return{...a,trineDays:r.filter(x=>x.human===a.trine).length,soilDays:r.filter(x=>x.human==="土").length,mainDays:r.filter(x=>x.human===a.season).length}});
ok("trine actual residency",month.reduce((s,x)=>s+x.trineDays,0)===160);
const boundary=old.seasonal.map((x,q)=>({from:E[mod(q-1,4)],to:E[q],tail:18,head:x.earlyDuration,total:18+x.earlyDuration,priorEarth:x.priorLateEarth,headEarth:x.sourceEarlyEarth}));
ok("soil boundary 94",boundary.reduce((s,x)=>s+x.total,0)===94);
const counts=Object.fromEntries([...E,"土"].map(e=>[e,old.rows.filter(x=>x.human===e).length]));
const mapping=[];for(const s of [1,-1])for(let b=0;b<12;b++){let a=addresses.map(x=>{let j=mod(s*x.i+b,12);return {i:x.i,j,c:x.trine,w:W[j%4],r:x.r,m:j%3,pol:x.i%2===j%2}});let ren=Object.fromEntries(E.map(e=>[e,[...new Set(a.filter(x=>x.c===e).map(x=>x.w))]]));mapping.push({s,b,trineBijection:Object.values(ren).every(x=>x.length===1)&&new Set(Object.values(ren).flat()).size===4,stageDirect:a.filter(x=>x.r===x.m).length,parity:a.filter(x=>x.pol).length,fireWaterSame:a.filter(x=>["火","水"].includes(x.c)).every(x=>x.w===x.c),ren})}
ok("all D12 trines",mapping.every(x=>x.trineBijection));ok("four stage preserving",mapping.filter(x=>x.stageDirect===12).length===4);ok("no name preserving fire and water",mapping.every(x=>!x.fireWaterSame));
const geom=Array.from({length:360},(_,d)=>{let lon=d+.5,i=Math.floor(mod(lon+45,360)/30),j=Math.floor(lon/30);return {lon,i,j,offset:mod(j-i,12)}});
const offsetHist=Object.fromEntries([...new Set(geom.map(x=>x.offset))].map(k=>[k,geom.filter(x=>x.offset===k).length]));ok("solar interval half offsets",offsetHist[10]===180&&offsetHist[11]===180);
const Q=[[1,0],[1,1],[0,1],[0,0]],qualityGraph=Q.flatMap((a,i)=>Q.map((b,j)=>({i,j,d:a.filter((v,k)=>v!==b[k]).length})).filter(x=>x.i<x.j));ok("Aristotle square no mandatory hub",qualityGraph.filter(x=>x.d===1).length===4&&qualityGraph.filter(x=>x.d===2).length===2);
const counterTotals=Object.fromEntries([...E,"土"].map(e=>[e,2*magic.counters.tokens.filter(x=>x.origin===e).length]));ok("counter layer equal five budgets",Object.values(counterTotals).every(x=>x===18));
return {scope:"Frozen GZ634 exclusive nominal 360-day human-term schedule, not actual historical almanac nor overlapping guest roles. GZ613 token origin budget only, doubling to days unproven. Twelve equal circular addresses, D12 rotations/reflections and direct stage semantic candidate; names not transmission evidence. Tropical degree proxy for Chinese solar-term month 315deg vs Aries0deg; not sidereal Indian dates. Aristotle binary quality graph is distinct physical philosophy.",checks,addresses,month,boundary,counts,mapping,offsetHist,qualityGraph,counterTotals};
}
const read=p=>JSON.parse(readFileSync(new URL("../"+p,import.meta.url),"utf8"));
console.log(JSON.stringify(run(read("原始证据/GZ634_四土生命周期与主客门控实际输出_chatgpt.json"),read("原始证据/GZ613_五方九筹与休旺双输出实际结果_chatgpt.json")),null,2));
