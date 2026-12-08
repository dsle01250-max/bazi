// GZ968 independent delta, frozen GZ614/GZ754 inputs
import fs from 'node:fs';
const calc = function(old,prior){
const mod=(n,m)=>(n%m+m)%m, checks=[], check=(n,b)=>{if(!b)throw Error(n);checks.push(n)};
const lookup=new Map(old.sex.map(x=>[x.i,x]));const track=prior.cycles.map(c=>c.groups.flatMap(g=>g.ids.filter((_,i)=>i%2===0).map((d,i)=>({d,w:g.ids[2*i+1],name:lookup.get(d).pillar,wife:lookup.get(g.ids[2*i+1]).pillar,element:g.element,group:g.j,stage:i}))));
const edges=track.map(t=>t.map((v,k)=>({...v,next:t[(k+1)%15].d,nextName:t[(k+1)%15].name,wifeBranch:v.w%12,direction:v.w%12<6?"下生":"上生",offsetFromWife:mod(t[(k+1)%15].d-v.w,60),offsetFromHusband:mod(t[(k+1)%15].d-v.d,60),closure:k===14})));
const pairs=edges[0].map((a,i)=>({a:a.name,b:edges[1][i].name,element:a.element,directionA:a.direction,directionB:edges[1][i].direction,rootA:lookup.get(a.d).root,rootB:lookup.get(edges[1][i].d).root,nA:lookup.get(a.d).n,nB:lookup.get(edges[1][i].d).n,shift:mod(edges[1][i].d-a.d,60)}));
const buckets={};for(const row of old.sex){const k=row.root+":"+row.n;(buckets[k]??=[]).push(row.i)}
const addresses=new Set(old.sex.map(row=>row.root+":"+row.n+":"+Math.floor((row.i%12)/6)));
const variant=[36,24,52].map(i=>({i,pillar:lookup.get(i).pillar,element:lookup.get(i).element}));
const canonical=[36,44,52].map(i=>({i,pillar:lookup.get(i).pillar,element:lookup.get(i).element}));
const steps=a=>a.slice(1).map((x,i)=>mod(x.i-a[i].i,60));
const directionCounts=edges.map(e=>Object.fromEntries(["下生","上生"].map(k=>[k,e.filter(x=>x.direction===k).length])));
check("reuse prior two tracks each 15 pairs",track.length===2&&track.every(t=>t.length===15));
check("30 shift on every paired husband",pairs.every(x=>x.shift===30));
check("same root count and element",pairs.every(x=>x.rootA===x.rootB&&x.nA===x.nB));
check("wife to son offset +7 (inclusive eighth)",edges.flat().every(x=>x.offsetFromWife===7));
check("husband to son offset +8",edges.flat().every(x=>x.offsetFromHusband===8));
check("all counterpart birth directions flip",pairs.every(x=>x.directionA!==x.directionB));
check("direction counts 10/5 vs 5/10",directionCounts[0]["下生"]===10&&directionCounts[1]["下生"]===5);
check("root plus count has 30 fibers of size two offset30",Object.keys(buckets).length===30&&Object.values(buckets).every(a=>a.length===2&&a[1]-a[0]===30));
check("add branch half bit recovers 60",addresses.size===60);
check("canonical soil chain preserves phase and +8",canonical.every(x=>x.element==="土")&&steps(canonical).every(x=>x===8));
check("literal variant both wrong steps and middle fire",variant[1].element==="火"&&steps(variant).every(x=>x!==8));
return {round:"GZ968",scope:"Frozen GZ754 orbit membership and GZ614 counts; new direction labels derive from source wife's branch half, including mathematical closure edge; no acoustic frequency or historical date assertion",checks,edges,pairs,directionCounts,rootCountFibers:buckets,addressCountWithHalfBit:addresses.size,variant:{literal:variant,steps:steps(variant),canonical,canonicalSteps:steps(canonical)}}};
const old=JSON.parse(fs.readFileSync('原始证据/GZ614_五方配筹与纳音实际输出_chatgpt.json','utf8'));
const prior=JSON.parse(fs.readFileSync('原始证据/GZ754_翼玄隔八纳音与十二土锚顺数停止原术复原实际输出_chatgpt.json','utf8'));
console.log(JSON.stringify(calc(old,prior),null,2));
