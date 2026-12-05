import {readFileSync} from 'node:fs';
function run(old,magic,prev){
let checks=0;const check=x=>{if(!x)throw Error("check "+checks);checks++};const sum=a=>a.reduce((s,v)=>s+v,0),range=a=>[Math.min(...a),Math.max(...a)];
const E=old.budget.map(x=>x.source),base=old.budget.map(x=>x.base.length),remain=base.map(x=>9-x),local=old.budget.map(x=>x.remaining);check(base.join()==="5,5,2,5,5");check(remain.join()==="4,4,7,4,4");check(sum(remain)===23&&sum(local)===12);
function vectors(cap,total){let out=[];function rec(i,left,a){if(i===cap.length){if(left===0)out.push(a);return}for(let n=0;n<=Math.min(left,cap[i]);n++)rec(i+1,left-n,[...a,n])}rec(0,total,[]);return out}
let global=vectors(remain,9),localV=old.distinctCenterVectors;check(localV.every(v=>global.some(a=>a.join()===v.join())));check(global.length===new Set(global.map(v=>v.join())).size);check(localV.length===23);
const choose=(n,k)=>{if(k<0||k>n)return 0n;let z=1n;for(let i=1;i<=k;i++)z=z*BigInt(n-i+1)/BigInt(i);return z};
let globalHist={},localHist={},combHist={},wTotal=0n;
for(let v of global){let z=v.reduce((s,n,i)=>s*choose(remain[i],n),1n);globalHist[v[3]]=(globalHist[v[3]]||0)+1;combHist[v[3]]=(BigInt(combHist[v[3]]||0)+z).toString();wTotal+=z;check(sum(v)===9)}
for(let v of localV)localHist[v[3]]=(localHist[v[3]]||0)+1;check(wTotal===choose(23,9));check(!global.some(v=>v[3]===9));
const oldSoil=magic.counters.tokens.filter(x=>x.origin==="土");check(oldSoil.length===9);const oldCenter=oldSoil.filter(x=>x.to===5).length;check(oldCenter===5);
const palace=["坎","坤","震","巽","中","乾","兑","艮","离"];
const trig=palace.map(x=>x==="中"?old.center:old.trigrams.find(t=>t.name===x).used),loshu=magic.counters.pal;check(sum(trig)===45&&sum(loshu)===45);check(trig.join()==="5,6,5,4,9,3,4,5,4");check(trig.every((v,i)=>v*2>=0));
let loc=[];magic.counters.grid.forEach((row,y)=>row.forEach((n,x)=>loc[n-1]=[x-1,y-1]));let rotations=[];
const complement=[["乾","坤"],["震","巽"],["坎","离"],["艮","兑"]].map(p=>p.map(x=>palace.indexOf(x)+1));const opp=loc.map(([x,y])=>loc.findIndex(([u,v])=>u===-x&&v===-y)+1);check(complement.every(p=>sum(p.map(n=>trig[n-1]))===9));check([1,2,3,4].every(n=>loshu[n-1]+loshu[opp[n-1]-1]===10));
for(let s of [1,-1])for(let k=0;k<4;k++){let map=loc.map(([x,y])=>{x*=s;for(let j=0;j<k;j++)[x,y]=[-y,x];return loc.findIndex(([u,v])=>u===x&&v===y)+1});let perm=Array(9);map.forEach((n,i)=>perm[n-1]=trig[i]);let l1=sum(perm.map((n,i)=>Math.abs(n-loshu[i]))),exact=perm.filter((n,i)=>n===loshu[i]).length,oppCount=complement.filter(([a,b])=>opp[map[a-1]-1]===map[b-1]).length;check(l1%2===0&&oppCount===1);rotations.push({s,k,map,perm,l1,transfer:l1/2,exact,oppCount})}
const sortedCost=sum([...trig].sort((a,b)=>a-b).map((n,i)=>Math.abs(n-[...loshu].sort((a,b)=>a-b)[i])))/2;check(sortedCost>0);check(rotations.every(x=>x.transfer>=sortedCost));
const F=old.trigrams.map(t=>({name:t.name,weight:t.used,lines:t.lines,options:Array.from({length:8},(_,m)=>m).filter(m=>3+3-((m&1)+((m>>1)&1)+((m>>2)&1))===t.used)}));check(F.every(t=>t.options.length===(t.weight===3||t.weight===6?1:3)));
const linePermutations=F.reduce((p,t)=>p*t.options.length,1);check(linePermutations===729);const bijections=36;check(6*6===bijections);
let root=old.sex.reduce((a,x)=>(a[x.root]=(a[x.root]||0)+1,a),{});check(Object.keys(root).length===6&&Object.values(root).every(n=>n===10));check(old.sex.every(x=>x.same));check(prev.soilDest[3]===8&&prev.soilDest[4]===10);
return {scope:"GZ614 second allocation reused. Global pool model frees provenance only after fixed initial 22 placements; local-funded case is earlier conditional assumption. Combinatorial counts not historical probabilities. Position-based comparisons do not assume same operation. Lines weights not sufficient to recover order or calendars.",checks,E,base,remain,local,global,globalHist,localHist,combHist,wTotal:wTotal.toString(),globalBounds:E.map((e,i)=>({e,range:range(global.map(v=>v[i]))})),localBounds:old.bounds,sourceOverlap:{global:range(global.map(v=>v[3])),local:range(localV.map(v=>v[3])),oldCenter,oldSoil:oldSoil.length},trig,loshu,complement,opp,rotations,sortedCost,weightsLine:F,linePermutations,bijections,root,summary:{globalCount:global.length,localCount:localV.length,transfer:range(rotations.map(x=>x.transfer)),exact:range(rotations.map(x=>x.exact)),bestArbitrary:sortedCost,oppCount:1}};
}
console.log(JSON.stringify(run(...process.argv.slice(2,5).map(x=>JSON.parse(readFileSync(x,'utf8'))))));
