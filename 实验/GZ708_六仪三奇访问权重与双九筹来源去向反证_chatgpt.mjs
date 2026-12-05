import {readFileSync} from 'node:fs';
function run(old,magic,day){
const mod=(x,m)=>(x%m+m)%m,w=x=>1+mod(x-1,9),sum=a=>a.reduce((s,v)=>s+v,0),range=a=>[Math.min(...a),Math.max(...a)];let checks=0;const check=v=>{if(!v)throw Error("check "+checks);checks++};
const dest=Array.from({length:9},(_,i)=>magic.counters.twice.filter(x=>x.to===i+1).length);
const origin=magic.counters.twice.filter(x=>x.origin==="土"),soilDest=Array.from({length:9},(_,i)=>origin.filter(x=>x.to===i+1).length);
check(dest.join()==="2,4,6,8,10,12,14,16,18");check(soilDest.join()==="0,0,0,8,10,0,0,0,0");
const daily=day.countCenter.map(x=>x/4);check(daily.join()==="9,9,9,9,18,9,9,9,9");check(sum(daily)===90);
let loc=[];magic.counters.grid.forEach((row,y)=>row.forEach((n,x)=>loc[n-1]=[x-1,y-1]));let dihedral=[];for(let s of [1,-1])for(let k=0;k<4;k++){let map=loc.map(([x,y])=>{x*=s;for(let j=0;j<k;j++)[x,y]=[-y,x];return loc.findIndex(([u,v])=>u===x&&v===y)+1});check(new Set(map).size===9);dihedral.push(map)}
let rows=[];for(let a of old.rows){
const qi=a.v.filter(x=>x.head===null).map(x=>x.pal),yi=a.v.filter(x=>x.head!==null).map(x=>x.pal),visit=a.v.map(x=>x.count);
check(qi.length===3&&yi.length===6&&sum(qi.map(n=>visit[n-1]))===18);
let cont=Array.from({length:9},()=>10);check(sum(qi.map(n=>cont[n-1]))===30);
let padded=visit.map((v,i)=>v+(yi.includes(i+1)?5:0));check(sum(padded)===90&&sum(qi.map(n=>padded[n-1]))===18);
let transform=dihedral.map(map=>{let q=qi.map(n=>map[n-1]);return {q,magicMass:sum(q.map(n=>dest[n-1])),soilIntersection:sum(q.map(n=>soilDest[n-1])),earthIntersect:q.filter(n=>[2,5,8].includes(n)).length,dailyMass:sum(q.map(n=>daily[n-1]))}});
let corrections=dest.map((v,i)=>v-visit[i]);let deletions=sum(corrections.map(x=>Math.max(-x,0))),add=sum(corrections.map(x=>Math.max(x,0)));check(add-deletions===30);
rows.push({n:a.n,s:a.s,qi,yi,visit,padded,cont,magicMass:sum(qi.map(n=>dest[n-1])),soilIntersection:sum(qi.map(n=>soilDest[n-1])),earthIntersect:qi.filter(n=>[2,5,8].includes(n)).length,dailyMass:sum(qi.map(n=>daily[n-1])),corrections,deletions,add,transform})}
check(rows.length===18);let all=rows.flatMap(x=>x.transform),triples=[];for(let a=1;a<=7;a++)for(let b=a+1;b<=8;b++)for(let c=b+1;c<=9;c++)if(a+b+c===9)triples.push([a,b,c]);check(triples.length===3);
let weights=[];for(let a=0;a<=15;a++)for(let b=0;b<=15;b++)if(6*a+3*b===90&&3*b===18)weights.push([a,b]);check(JSON.stringify(weights)==="[[12,6]]");check(old.rows.every(x=>x.comparison===7));
let new30=Array.from({length:9},(_,i)=>Array.from({length:30},(_,d)=>w(i+1+d))),extraQI=new Set();for(let a of rows)for(let arr of new30)extraQI.add(arr.filter(n=>a.qi.includes(n)).length);check(Math.min(...extraQI)>0);
return {scope:"Prior GZ707 visits, GZ613 doubled token provenance, GZ705 center frequencies. Extensions, role weights and spatial relabeling are diagnostics, not original algorithms. Native Qimen 60 time units are 5 days, not 90 seasonal days.",checks,dest,soilDest,daily,rows,triples,weights,summary:{qiMagic:range(rows.map(x=>x.magicMass)),qiMagicExact:rows.filter(x=>x.magicMass===18).map(x=>({n:x.n,s:x.s,qi:x.qi})),qiMagicD4Exact:all.filter(x=>x.magicMass===18).length,qiSoilIntersection:range(rows.map(x=>x.soilIntersection)),qiSoilD4:range(all.map(x=>x.soilIntersection)),qiEarthIntersect:range(rows.map(x=>x.earthIntersect)),qiEarthD4:range(all.map(x=>x.earthIntersect)),dailyMass:range(rows.map(x=>x.dailyMass)),deletions:range(rows.map(x=>x.deletions)),adds:range(rows.map(x=>x.add)),extraQI:[...extraQI].sort((a,b)=>a-b)}};
}
console.log(JSON.stringify(run(...process.argv.slice(2,5).map(x=>JSON.parse(readFileSync(x,'utf8'))))));
