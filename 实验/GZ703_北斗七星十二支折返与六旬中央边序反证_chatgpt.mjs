import {readFileSync} from 'node:fs';
// GZ703 independent consumer; node script old702.json old613.json
function run(old,counters){
const B="子丑寅卯辰巳午未申酉戌亥",S="甲乙丙丁戊己庚辛壬癸",mod=(x,m)=>(x%m+m)%m,star=b=>7-Math.abs(6-mod(b,12));
let checks=0;const check=v=>{if(!v)throw Error("check "+checks);checks++};
const named=["子","丑亥","寅戌","卯酉","辰申","巳未","午"],elements=["水","水土","木土","金木","金土","火土","火"];
for(let i=0;i<12;i++){check(named[star(i)-1].includes(B[i]));check(star(i)+star(i+6)===8)}
const rows=Array.from({length:60},(_,d)=>{let q=Math.floor(d/10),b=d%12,s=d%10,n=star(b);return {d,pillar:S[s]+B[b],q,b,s,n,central:s===4||s===5,element:elements[n-1]}});
const freq=xs=>Array.from({length:7},(_,i)=>xs.filter(n=>n===i+1).length),all=freq(rows.map(x=>x.n)),mid=freq(rows.filter(x=>x.central).map(x=>x.n));
check(JSON.stringify(all)===JSON.stringify([5,10,10,10,10,10,5]));check(JSON.stringify(mid)===JSON.stringify([1,2,2,2,2,2,1]));
let pairs=old.pairs.map(x=>{let center=[...x.center].map(b=>star(B.indexOf(b))),lone=[...x.lone].map(b=>star(B.indexOf(b))),outer=[...x.outer].map(b=>star(B.indexOf(b)));check(center.every((n,i)=>n+lone[i]===8));check(Math.abs(center[0]-center[1])===1);return {head:x.head,central:x.center,center,lone,outer,edge:Math.min(...center),sum:center[0]+center[1]}});
check(new Set(pairs.map(x=>x.edge)).size===6);
const group=(arr,key)=>{let m=new Map;for(let x of arr){let k=key(x);m.set(k,(m.get(k)||0)+1)}return m};
const keys=["star","star+stem","star+xun","star+stem+xun","star+direction","star+stem+direction"];
const f=[x=>x.n,x=>x.n+"|"+x.s,x=>x.n+"|"+x.q,x=>[x.n,x.s,x.q].join("|"),x=>x.n+"|"+(x.b<=6?0:1),x=>[x.n,x.s,x.b<=6?0:1].join("|")];
let addr=f.map((fn,i)=>{let g=group(rows,fn),h={};for(let v of g.values())h[v]=(h[v]||0)+1;return {key:keys[i],unique:g.size,multiplicity:h}});
check(addr[1].unique===35&&addr[5].unique===60&&addr[3].unique===60);
let masks=[];for(let m=0;m<128;m++){let days=rows.filter(x=>m>>(x.n-1)&1).length*6;masks.push({mask:m,days});check(days%30===0)}
check(!masks.some(x=>x.days===72));
let nominal=[];for(let p=0;p<60;p++){let z=Array.from({length:360},(_,d)=>{let a=rows[(d+p)%60];return {...a,season:Math.floor(d/90),soil:d%90>=72}});
function metric(key){let m=new Map;for(let x of z){let k=key(x),v=m.get(k)||[0,0];v[+x.soil]++;m.set(k,v)}let cells=[...m.values()],dp=Array(73).fill(-100000);dp[0]=0;for(let [n,y] of cells)for(let k=72;k>=n+y;k--)dp[k]=Math.max(dp[k],dp[k-n-y]+y);return {error:cells.reduce((a,v)=>a+Math.min(...v),0),best:dp[72]<0?null:dp[72]}}
let earth=z.filter(x=>x.element.includes("土")),cent=z.filter(x=>x.central);check(earth.length===240&&cent.length===72);
nominal.push({p,earthSoil:earth.filter(x=>x.soil).length,centralSoil:cent.filter(x=>x.soil).length,metrics:[metric(x=>x.n),metric(x=>x.n+"|"+x.central),metric(x=>x.n+"|"+x.q),metric(x=>x.season+"|"+x.n+"|"+x.q)]})}
let range=a=>[Math.min(...a),Math.max(...a)],sum=a=>a.reduce((s,v)=>s+v,0);
const weights=counters.counters.twice.filter(x=>x.origin==="土");check(weights.length===18);check(weights.filter(x=>x.to===5).length===10);
return {scope:"Volume 2 endpoints + volume 4 explicit branch affiliations establish seven-position folded map. GZ702 center/void/lone addresses reused; GZ613 counters reused. Nominal 360-day projections are conditional, not historical day-reading. No star 8/9 inserted. Direction convention b<=6 ascending, otherwise descending; endpoints unique.",checks,named,elements,rows,all,mid,pairs,addr,masks,nominal,summary:{starSum12:sum(Array.from({length:12},(_,i)=>star(i))),starSum60:sum(rows.map(x=>x.n)),centerSum:sum(rows.filter(x=>x.central).map(x=>x.n)),edgeSums:pairs.map(x=>x.sum),earthDays:240,earthOverlap:range(nominal.map(x=>x.earthSoil)),centerOverlap:range(nominal.map(x=>x.centralSoil)),metrics:Array.from({length:4},(_,i)=>({error:range(nominal.map(x=>x.metrics[i].error)),best:range(nominal.map(x=>x.metrics[i].best??-1))})),weights:{soil:weights.length,center:10,outward:8}}};
}
console.log(JSON.stringify(run(...process.argv.slice(2,4).map(x=>JSON.parse(readFileSync(x,'utf8'))))));
