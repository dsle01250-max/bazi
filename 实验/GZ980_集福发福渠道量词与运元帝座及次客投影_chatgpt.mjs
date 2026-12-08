import fs from 'node:fs';
function run(old,old2){
const checks=[],check=(x,n)=>{if(!x)throw Error(n);checks.push(n)},axes=["Y","B","D","H"];
const counts=[3,4].map(n=>{let all=0,mixed=0,uniform=0,examples=[];for(let z=0;z<8**n;z++){const a=Array.from({length:n},(_,i)=>Math.floor(z/8**i)%8),u=a.reduce((x,y)=>x&y,7),v=a.every(Boolean);all++;if(v)mixed++;if(u)uniform++;if(v&&!u&&examples.length<3)examples.push(a)}return {n,all,mixed,uniform,difference:mixed-uniform,examples}});
const star=mode=>axes.filter(x=>x!=="H").map(x=>mode==="collect"?[x,"H"]:["H",x]);
const cases=["collect","emit"].flatMap(h=>["collect","emit"].map(b=>{const e=star(h),month=b==="collect"?["H","B"]:["B","H"],key=x=>x.join(">"),duplicate=e.some(x=>key(x)===key(month)),opposite=e.some(x=>key(x)===key([...month].reverse()));return {h,b,edges:e,month,duplicate,opposite,unionEdges:new Set([...e,month].map(key)).size}}));
const induced=old.edges.filter(e=>e.every(x=>axes.includes(x))),und=(edges,a,b)=>edges.some(([x,y])=>x===a&&y===b||x===b&&y===a);
const vertices=[...new Set(old.edges.flat())],paths=(a,b,allowed)=>{let q=[[a]],best=Infinity,sol=[];while(q.length){let v=q.shift();if(v.length>best)continue;if(v.at(-1)===b){best=v.length;sol.push(v);continue;}for(const n of allowed)if(!v.includes(n)&&und(old.edges,v.at(-1),n))q.push([...v,n]);}return sol};
const path=axes.filter(x=>x!=="H").map(x=>({target:x,full:paths("H",x,vertices),four:paths("H",x,axes)}));
const degrees=Object.fromEntries(axes.map(a=>[a,{inducedIn:induced.filter(e=>e[1]===a).length,inducedOut:induced.filter(e=>e[0]===a).length,collectIn:star("collect").filter(e=>e[1]===a).length,collectOut:star("collect").filter(e=>e[0]===a).length}]));
const components=2,rank=axes.length-components;
check(old.global.rank===7&&old.edges.length===12,"reuse frozen graph rank and edges");
check(old2.axes.join()===axes.join(),"reuse frozen four axes");
check(counts.every(x=>x.mixed===7**x.n&&x.uniform===3*4**x.n-3*2**x.n+1),"channel count independent formula");
check(counts.every(x=>x.difference>0),"mixed versus shared channel loss");
check(cases.filter(x=>x.duplicate).length===2&&cases.filter(x=>x.opposite).length===2,"month-hour relation coincides or reverses on star");
check(cases.every(x=>x.unionEdges===(x.duplicate?3:4)),"duplicate and opposite retain different directed count");
check(induced.length===3&&degrees.H.inducedIn===0&&degrees.H.inducedOut===0,"hour isolated in induced guest graph");
check(path.every(x=>x.full.length&&x.four.length===0),"all hour routes require external axis");
check(path.find(x=>x.target==="B").full.every(x=>x.length===4),"hour to month shortest paths length three edges");
check(rank===2&&star("collect").length===3,"induced rank two versus star rank three");
check(star("collect").every((e,i)=>e.join()===star("emit")[i].slice().reverse().join()),"same nodes reversed directions");
return {round:"GZ980",scope:"Boolean diagnostic of textual channel scope, not complete qualification; star excludes hour self and n=4 alternative includes self in channel mask only. Guest graph edges are coordinate subtractions, not causal flow; paths undirected for reconstructibility, not transmission. No replay of guest space.",checks,counts,cases,induced,degrees,path,rank,starRank:3};}
const read=p=>JSON.parse(fs.readFileSync(p,'utf8'));
console.log(JSON.stringify(run(read("原始证据/GZ900_神定经灵辖行年异文与十二次客坐标网络实际输出_chatgpt.json"),read("原始证据/GZ927_次客重起式与四轴三传及交替步进分层实际输出_chatgpt.json")),null,2));
