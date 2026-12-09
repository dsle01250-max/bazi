import {readFileSync} from 'node:fs';
function run(old){
const z="子丑寅卯辰巳午未申酉戌亥",mod=(x,n=12)=>(x%n+n)%n,seq=Array.from({length:12},(_,i)=>i);
const P=Array.from("卯戌子未酉亥辰寅巳午丑申").map(v=>z.indexOf(v));
const seen=new Set(),cycles=[];for(let i of seq){if(seen.has(i))continue;let c=[],j=i;while(!seen.has(j)){seen.add(j);c.push(j);j=P[j]}cycles.push(c)}
const affine=[];for(let a of seq)for(let b of seq)affine.push({a,b,hits:seq.filter(x=>P[x]===mod(a*x+b)).length});let max=Math.max(...affine.map(x=>x.hits)),best=affine.filter(x=>x.hits===max);
const blocks=[2,3,4,6].map(n=>({n,classes:Array.from({length:n},(_,r)=>[...new Set(seq.filter(x=>x%n===r).map(x=>P[x]%n))]),violations:seq.filter(x=>P[mod(x+n)]%n!==P[x]%n).length}));
const off=seq.map(y=>mod(P[y]-y)),freq=Object.fromEntries(seq.map(x=>[x,off.filter(v=>v===x).length]));
const gate=[];for(let J of seq)for(let Y of seq){let T=P[Y],h=mod(J+Y-T),reverse=mod(J+T-Y);gate.push({J,Y,T,h,reverse,sky:mod(Y+J-h),inverse:mod(Y+h-J)})}
const A=[3,11,1,7,5],B=[3,11,9,7,5],days=Array.from({length:10},(_,g)=>({g,aAdjacent:A[Math.floor(g/2)],aFive:A[g%5],bFive:B[g%5]}));
const role=old.rows.map(x=>({m:x.m, Qianjin:{ghost:x.ghost,doctor:x.monthly},Hama:{doctor:x.ghost,BianQue:x.monthly}}));
const hamaTime=seq.map(h=>({h,doctor:mod(h+2),wu:mod(h+8),teacher:mod(h+9)}));
const hamaYear=seq.map(y=>({y,doctor:mod(y+2),earthWu:mod(y+8),qianjin:mod(y-3)}));
const stats={max,unitMax:Math.max(...affine.filter(x=>[1,5,7,11].includes(x.a)).map(x=>x.hits)),cycleLengths:cycles.map(x=>x.length).sort((a,b)=>a-b),offsets:[...new Set(off)].length,gateAgree:gate.filter(x=>x.h===x.reverse).length,agreeYears:seq.filter(x=>mod(2*off[x])===0).map(x=>z[x]),dayPairAgreement:days.filter(x=>x.aFive===x.bFive).length,adjacentAgreement:days.filter(x=>x.aAdjacent===x.bFive).length,roleDifference:role.filter(x=>x.Qianjin.doctor!==x.Hama.doctor).length};
const tests={permutation:new Set(P).size===12,cycles:cycles.flat().length===12&&cycles.every(c=>c.every((x,i)=>P[x]===c[(i+1)%c.length])),affine:max<12,block:blocks.every(x=>x.violations>0),gate:gate.every(x=>x.sky===x.T),reverse:gate.every(x=>mod(x.Y+x.reverse-x.J)===x.T),agree:gate.every(x=>(x.h===x.reverse)===(mod(2*(x.T-x.Y))===0)),days:stats.dayPairAgreement===8,roles:role.every(x=>mod(x.Qianjin.doctor-x.Hama.doctor)===6),hamaTime:hamaTime.every(x=>mod(x.wu-x.doctor)===6&&mod(x.teacher-x.doctor)===7),hamaYear:hamaYear.every(x=>mod(x.doctor-x.qianjin)===5)};
for(let [k,v] of Object.entries(tests))if(!v)throw Error(k);
return {P,cycles,affineMax:best,blocks,off,freq,gate,days,role,hamaTime,hamaYear,stats,tests};
}
const old=JSON.parse(readFileSync(new URL('../原始证据/GZ996_千金天医式盘多锚与九十二部人神同年约束实际输出_chatgpt.json',import.meta.url),'utf8'));
console.log(JSON.stringify(run(old),null,2));
