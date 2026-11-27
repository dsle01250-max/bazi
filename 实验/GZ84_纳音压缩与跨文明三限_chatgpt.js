// run with Node
function run(){const mod=(x,n)=>(x%n+n)%n, F="火孛木金土月水炁計羅",stems="甲乙丙丁戊己庚辛壬癸",bs="子丑寅卯辰巳午未申酉戌亥",ref="金火木土金火水土金木水土火木水金火木土金火水土金木水土火木水",N=(s,b)=>({1:"土",3:"火",5:"水",7:"金",9:"木"})[1+mod([6,7,4,5,2,3][b%6]-s,10)],H=(y,b)=>mod(2*y+2+mod(b-2,12),10),lu=[2,3,5,6,5,6,8,9,11,0],ma=b=>mod(2-3*(b%4),12);
let match=0,full=new Map(),nonly=new Map(),nb=new Map(),ns=new Map(),name=new Map(),modes={lu:new Map(),ma:new Map()};const add=(map,k,v)=>{if(!map.has(k))map.set(k,new Map());const t=map.get(k);t.set(v,(t.get(v)||0)+1)};
for(let i=0;i<60;i++){let s=i%10,b=i%12,n=N(s,b);match+=+(n===ref[Math.floor(i/2)]);add(full,n,s);add(nonly,n,F[s]);add(nb,n+bs[b],F[s]);add(ns,n+stems[s],bs[b]);add(name,Math.floor(i/2),F[s]);for(const [k,p] of [["lu",lu[s]],["ma",ma(b)]]){let x=H(s,p);add(modes[k],N(x,p),F[x])}}
const sum=m=>({keys:m.size,distinctCounts:[...new Set([...m.values()].map(a=>a.size))].sort((a,b)=>a-b),best:[...m.values()].reduce((n,a)=>n+Math.max(...a.values()),0),rows:Object.fromEntries([...m].map(([k,v])=>[k,Object.fromEntries(v)]))});
const china=["土水木","日木土","金月火","火金月"],dor=["土水木","日木土","金月火","金火月"];
const group=[0,2,1,3];let day=0,unordered=0,firstNight=0,swapAll=0,rotateAll=0;for(let b=0;b<12;b++){const g=group[b%4],c=china[g],d=dor[g];day+=+[...c].every((v,i)=>v===d[i]);unordered+=+([...c].sort().join("")===[...d].sort().join(""));firstNight+=+(c[1]===d[1]);swapAll+=+(c[1]+c[0]+c[2]===d[1]+d[0]+d[2]);rotateAll+=+(c[1]+c[2]+c[0]===d[1]+d[0]+d[2])}
return {match,nonly:sum(nonly),nb:sum(nb),ns:sum(ns),name:sum(name),lu:sum(modes.lu),ma:sum(modes.ma),trip:{day,unordered,firstNight,swapAll,rotateAll}}}
console.log(JSON.stringify(run(),null,2));
