import {readFileSync} from "node:fs";
function run(magic,human,hetu,prior){
const checks=[],ok=(n,b)=>{if(!b)throw Error(n);checks.push(n)},mod=(n,k)=>(n%k+k)%k;
const ring=hetu.ring,rot=(n,k)=>n===5||n===10?n:ring[mod(ring.indexOf(n)+2*k,8)];
const corner={4:["辰","巳"],2:["未","申"],6:["戌","亥"],8:["丑","寅"]};
const nativeBranch={水:"丑",木:"亥",土:"巳",金:"未"},positions=magic.counters.orig.map(([e,p,d,n])=>({e,p,d,n,stay:9-n,branch:nativeBranch[e]??null}));
ok("native complement nine",positions.every(x=>x.stay===x.p&&(x.d===null||x.d===x.n&&x.p+x.d===9)));
const originByDest=Object.fromEntries(positions.flatMap(x=>[[x.p,x.e],...(x.d===null?[]:[[x.d,x.e]])]));
ok("destination recovers origin",Object.keys(originByDest).length===9&&magic.counters.tokens.every(x=>originByDest[x.to]===x.origin));
const selected=positions.filter(x=>x.d!==null).map(x=>({...x,adjacent:corner[x.d],role:prior.addresses.find(a=>a.branch===x.branch).stage,branchIndex:"子丑寅卯辰巳午未申酉戌亥".indexOf(x.branch),trine:prior.addresses.find(a=>a.branch===x.branch).trine}));
ok("all four native corners one yin branch each",new Set(selected.map(x=>x.d)).size===4&&selected.every(x=>x.adjacent.includes(x.branch)&&x.branchIndex%2===1));
ok("two birth two grave",selected.filter(x=>x.role==="长生").length===2&&selected.filter(x=>x.role==="墓").length===2);
const A=n=>n<=8?9-n:n,T=n=>1+mod(n-1+5,10),all=Array.from({length:10},(_,i)=>i+1);
function components(fs){let seen=new Set(),cs=[];for(let n of all){if(seen.has(n))continue;let q=[n],c=[];seen.add(n);while(q.length){let x=q.shift();c.push(x);for(let f of fs){let y=f(x);if(!seen.has(y)){seen.add(y);q.push(y)}}}cs.push(c.sort((a,b)=>a-b))}return cs}
const comp=components([A,T]),withRot=components([A,T,n=>rot(n,1)]);
ok("two involutions disconnected",comp.map(x=>x.join(",")).join("|")==="1,3,6,8|2,7|4,5,9,10"&&withRot.length===1);
const compose=all.map(n=>({n,A:A(n),T:T(n),AT:A(T(n)),TA:T(A(n)),commute:A(T(n))===T(A(n))}));
const order=[];let seen=new Set();for(let n of all){if(seen.has(n))continue;let c=[],x=n;do{c.push(x);seen.add(x);x=A(T(x))}while(x!==n);order.push(c)}
ok("noncommuting operators",compose.filter(x=>x.commute).length===6);
const rotations=Array.from({length:4},(_,k)=>{let x=positions.map(a=>({...a,src:rot(a.p,k),dest:a.d===null?null:rot(a.d,k)}));let grid=Object.fromEntries(x.flatMap(a=>[[a.src,a.stay],...(a.dest===null?[]:[[a.dest,a.n]])]));return {k,grid,soil:x.find(x=>x.e==="土"),destinations:x.map(a=>({origin:a.e,src:a.src,dest:a.dest})),samePalaceNumbers:Object.entries(grid).filter(([p,n])=>+p===n).length}});
ok("four rotations retain center split",rotations.every(x=>x.soil.src===5&&x.soil.stay===5&&x.soil.n===4)&&new Set(rotations.map(x=>x.soil.dest)).size===4);
const boundaries=prior.boundary.map((b,q)=>{let pair=Object.entries(corner).find(([p,a])=>a[1]===human.seasonal[q].first);let p=+pair[0];let x=rotations.find(x=>x.soil.dest===p);return {q,from:b.from,to:b.to,corner:p,branches:pair[1],rotation:x.k,nominalSplit:[10,8],nativeSplit:[b.tail,b.head],soilTotal:b.total,additional:b.total-18}});
ok("rotated soil reaches every boundary",new Set(boundaries.map(x=>x.rotation)).size===4&&boundaries.every(x=>x.additional>0));
const weights=boundaries.map(b=>({q:b.q,old:b.nativeSplit,new:b.nominalSplit,assignments:[{order:"center-tail",error:Math.abs(10-b.nativeSplit[0])+Math.abs(8-b.nativeSplit[1])},{order:"corner-tail",error:Math.abs(8-b.nativeSplit[0])+Math.abs(10-b.nativeSplit[1])}]}));
return {scope:"GZ613 counter transfers frozen, source labels and destination weights distinct. Yin branch identification follows explicit text and later compass grouping; source does not say transfers physically rotate seasonally. A is constructed undirected completion of four split pairs on 1..8, 9/10 fixed, not ancient reversible operation. Rotations and time allocations conditional; no 9-counter day readout.",checks,positions,originByDest,selected,comp,withRot,compose,order,rotations,boundaries,weights};
}
const read=p=>JSON.parse(readFileSync(new URL("../"+p,import.meta.url),"utf8"));
console.log(JSON.stringify(run(...["原始证据/GZ613_五方九筹与休旺双输出实际结果_chatgpt.json","原始证据/GZ634_四土生命周期与主客门控实际输出_chatgpt.json","原始证据/GZ747_用户土数加五阴阳对合与九宫双态及季土时间判别实际输出_chatgpt.json","原始证据/GZ749_用户四生四墓土枢纽与跨文明三合四元素双坐标实际输出_chatgpt.json"].map(read)),null,2));
