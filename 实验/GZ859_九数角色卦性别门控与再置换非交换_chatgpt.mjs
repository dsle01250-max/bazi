// GZ859 independent research. Replay from repository root.
import fs from 'node:fs';
function experiment(j){
 const p=[0,2,1,9,8,5,6,7,4,3],tri=["","坎","坤","震","巽","","乾","兑","艮","离"],T=(n,s)=>n===5?(s==="m"?"坤":"艮"):tri[n],w=x=>1+((x-1)%9+9)%9,C=[null,3,4,4,0,2,3,1,3,1];
 const rows=j.rows.map(x=>{const a=[x.b,x.v,x.p,x.f];return {year:x.year,n:a,m:a.map(n=>T(n,"m")),f:a.map(n=>T(n,"f")),pf:a.map(n=>T(p[n],"f")),valid:p[a[1]]===w(p[a[0]]-3)&&p[a[2]]===w(p[a[0]]+3)}});
 const unique=fn=>new Set(rows.map(fn)).size;
 const keys={m3:unique(x=>x.m.slice(0,3).join()),f3:unique(x=>x.f.slice(0,3).join()),m4:unique(x=>x.m.join()),f4:unique(x=>x.f.join()),pf4:unique(x=>x.pf.join()),fSingle:unique(x=>x.f[3]),mSingle:unique(x=>x.m[3])};
 const nums=Array.from({length:9},(_,i)=>i+1);
 const offsets=[-3,3].map(d=>({d,e:nums.filter(n=>p[w(n+d)]===w(p[n]+d))}));
 const triples=nums.map(n=>({n,a:[n,w(n-3),w(n+3)],q:[p[n],p[w(n-3)],p[w(n+3)]],fromNewCenter:[p[n],w(p[n]-3),w(p[n]+3)]}));
 const cells=nums.flatMap(a=>nums.map(b=>({a,b,r:(C[b]-C[a]+5)%5,s:(C[p[b]]-C[a]+5)%5})));
 const relationEqual=cells.filter(x=>x.r===x.s).length;
 const checks={old180:rows.length===180,permutation:new Set(p.slice(1)).size===9&&nums.every(n=>p[p[n]]===n),centerGate:T(5,"m")==="坤"&&T(5,"f")==="艮",eightTrigrams:["m","f"].every(s=>new Set(nums.map(n=>T(n,s))).size===8),threeJoint:keys.m3===9&&keys.f3===9,fourLoss:keys.m4===18&&keys.f4===18,windLoss:keys.fSingle===2&&keys.mSingle===2,afterPermutation:keys.pf4===27,nonCommute:offsets.every(x=>x.e.length===0)&&rows.every(x=>!x.valid),relation:relationEqual===27};
 if(Object.values(checks).some(x=>!x))throw Error(JSON.stringify(checks));
 return {scope:"GZ858 conditional same-block wind model only, not complete native marriage algorithm. Role numbers mapped by Berzin's sex-specific center rule; permutation by Moonbeams, 5 fixed by completion of the explicitly disjoint swaps. Applying it to a four-number tuple is a conditional diagnostic, not claim actual author transforms tuple. Generic five-element relation is not full marriage reading.",p,keys,offsets,triples,relationEqual,cells,rows,checks};
}
console.log(JSON.stringify(experiment(JSON.parse(fs.readFileSync('原始证据/GZ858_九宫三元角色取址与运数跨组门控实际输出_chatgpt.json','utf8'))),null,2));
