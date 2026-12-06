import {readFileSync} from "node:fs";
function run(f){
const mod=(x,n)=>(x%n+n)%n,ck=[],ok=(n,b)=>{if(!b)throw Error(n);ck.push(n)};
const rows=f.rows,coarse={土:1,火:3,水:5,金:7,木:9},fine={火:1,土:2,木:3,金:4,水:5},from=Object.fromEntries(Object.entries(coarse).map(([e,n])=>[n,e]));
const cycles=[0,30].map(start=>({start,groups:Array.from({length:5},(_,j)=>{let ids=Array.from({length:3},(_,k)=>mod(start+8*(3*j+k),60)).flatMap(d=>[d,d+1]);let sum=ids.reduce((s,i)=>s+rows[i].g+rows[i].b,0),n=[1,3,5,7,9].find(n=>mod(sum-n,5)===0);return {j,ids,names:ids.map(i=>rows[i].pillar),sum,n,element:from[n]}})}));
ok("two 30-member cycles",new Set(cycles.flatMap(c=>c.groups.flatMap(g=>g.ids))).size===60);
ok("five published sums",cycles.every(c=>c.groups.map(g=>g.sum).join()==="82,83,79,80,81"));
ok("cycle coarse 60/60",cycles.every(c=>c.groups.every(g=>g.ids.every(i=>rows[i].element===g.element))));
const anchors=cycles.flatMap(c=>c.groups[4].ids).map(i=>({i,branch:i%12,stem:i%10,pillar:rows[i].pillar})).sort((a,b)=>a.branch-b.branch);
ok("soil anchors all twelve branches",anchors.length===12&&new Set(anchors.map(x=>x.branch)).size===12);
const out=rows.map(r=>{let k=0;while(k<5&&(r.i+12*k)%60!==anchors[r.i%12].i)k++;let n=2*k+1;return {i:r.i,pillar:r.pillar,target:anchors[r.i%12].pillar,steps:k,n,computed:from[n],expected:r.element}});
ok("same branch stop 60/60",out.every(x=>x.computed===x.expected));
let rival=[];for(let dir of [1,-1])for(let inc of [0,1]){const x=rows.map(r=>{let k=0;while(k<5&&mod(r.i+12*k*dir,60)!==anchors[r.i%12].i)k++;let n=2*k+inc;return from[n]===r.element});rival.push({dir,inc,hits:x.filter(Boolean).length})}
ok("exclusive forward inclusive",rival.find(x=>x.dir===1&&x.inc===1).hits===60&&rival.find(x=>x.dir===-1&&x.inc===1).hits===12);
const pairTest=f.pairs.map(p=>{let n=1+2*mod(2-p.s,5);return {i:p.i,s:p.s,n,element:from[n],fine:fine[from[n]],expected:p.direct}});
ok("arithmetic equivalence",pairTest.every(p=>p.element===p.expected));
const coarseSum=Object.values(coarse).reduce((a,b)=>a+b,0),fineSum=Object.values(fine).reduce((a,b)=>a+b,0);
ok("source budgets",coarseSum===25&&fineSum===15&&cycles.every(c=>c.groups.reduce((s,g)=>s+g.sum,0)===405));
return {scope:"Yixuan V-VI and Jao printed 47-48. Step +8 modulo60 groups transcribed from original chart. Soil anchors generated from fifth group, not fit to frozen nayin labels. Count successive stem positions (including input, skipping invalid parity to find same-branch target) is reconstructed interpretation of 從干順數, not independently printed formula. Frozen GZ751 labels compare, same tradition not historical dated chart. Coarse/fine weights not days.",checks:ck,cycles,anchors,out,rival,pairTest,coarse,fine,coarseSum,fineSum};
}
console.log(JSON.stringify(run(JSON.parse(readFileSync(new URL("../"+"原始证据/GZ751_太玄干支别数三十址与纳音四数和合等价实际输出_chatgpt.json",import.meta.url),"utf8"))),null,2));
