import {readFileSync} from 'node:fs';
// GZ702: new consumers of GZ634, GZ613, GZ701; no re-run of old engines
function run(old,counters,hist){
const B="子丑寅卯辰巳午未申酉戌亥",S="甲乙丙丁戊己庚辛壬癸",mod=(x,m)=>(x%m+m)%m;
let checks=0;const check=v=>{if(!v)throw Error("check "+checks);checks++};
const Q=["辰","未","戌","丑"],stage=["王","衰病","死","葬","受气","受气","胎","养","生","沐浴","冠带","临官"];
const src=["申酉 戌 亥 子 丑 寅 卯 辰 巳 午 未","亥子 丑 寅 卯 辰 巳 午 未 申 酉 戌","寅卯 辰 巳 午 未 申 酉 戌 亥 子 丑","巳午 未 申 酉 戌 亥 子 丑 寅 卯 辰"],srcStages=["受气","胎","养","生","沐浴","冠带","临官","王","衰病","死","葬"];
let matrix=src.map((str,q)=>{let a=Array(12);str.split(" ").forEach((s,i)=>[...s].forEach(b=>{let j=B.indexOf(b);check(!a[j]);a[j]=srcStages[i]}));return a});
for(let q=0;q<4;q++)for(let j=0;j<12;j++){check(matrix[q][j]===stage[mod(j-B.indexOf(Q[q]),12)]);check(matrix[q][j]===old.four[q].months.find(x=>x.m===B[j]).stage)}
const rotations=[];for(let q=0;q<4;q++){let hits=[];for(let sign of [1,-1])for(let k=0;k<12;k++)if(matrix[0].every((_,i)=>matrix[q][mod(sign*i+k,12)]===matrix[0][i]))hits.push([sign,k]);check(hits.length===1&&hits[0][0]===1&&hits[0][1]===q*3);rotations.push(hits)}
const elements=["木","火","金","水"].map((el,q)=>{let v=Array.from({length:12},(_,j)=>old.stage[mod(old.months.indexOf(B[j])-old.lifeStart[el],12)]==="长生"?"生":old.stage[mod(old.months.indexOf(B[j])-old.lifeStart[el],12)]);let h=Array.from({length:12},(_,k)=>v[mod(B.indexOf(Q[q])-1+k,12)]);return {el,aligned:h,match:h.filter((v,i)=>v===stage[i]).length}});
check(elements.every(x=>x.match===8));
const general=["王","衰病","死","葬","受气","胎","养","寄行","生","沐浴","冠带","临官"];
let generalMatches=general.filter((v,i)=>v===stage[i]).length;check(generalMatches===9);
let pairs=[],allCenter=[],allLone=[];const pair=s=>[mod(s,12),mod(s+1,12)];
for(let k=0;k<6;k++){let first=mod(10*k,12),center=pair(first+4),lone=pair(first+10),outer=Array.from({length:10},(_,i)=>mod(first+i,12)).filter(x=>!center.includes(x));let voids=center.slice();
check(center.every((x,i)=>mod(x+6,12)===lone[i]));check(new Set([...outer,...voids,...lone]).size===12);check(outer.length===8);
let stq=x=>Math.floor(mod(x-2,12)/3);
pairs.push({k,head:"甲"+B[first],center:center.map(x=>B[x]).join(""),lone:lone.map(x=>B[x]).join(""),outer:outer.map(x=>B[x]).join(""),quarters:center.map(stq),stemPairs:center.map((x,i)=>S[i+4]+B[x])});allCenter.push(...center);allLone.push(...lone)}
check(new Set(allCenter).size===12&&new Set(allLone).size===12);
const pairKeys=new Set(pairs.map(x=>x.center));const symmetry=Array.from({length:12},(_,k)=>pairs.filter(x=>pairKeys.has([...x.center].map(c=>B[mod(B.indexOf(c)+k,12)]).join(""))).length);
check(symmetry.every((x,k)=>x===(k%2?0:6)));
const sameQuarter=pairs.filter(x=>x.quarters[0]===x.quarters[1]).length;check(sameQuarter===4);
let nominal=[];for(let p=0;p<60;p++){let count=[0,0],over=[0,0],same=0,opp=0;for(let d=0;d<360;d++){let i=(d+p)%60,s=i%10,q=Math.floor(d/90),soil=d%90>=72;if(s===4||s===5){count[s-4]++;if(soil){over[s-4]++;same+=+(q%2===s-4);opp+=+(q%2!==s-4)}}}check(count[0]===36&&count[1]===36);check(same+opp===over[0]+over[1]);nominal.push({p,count,over,same,opp})}
let historical=[];for(let a of hist.rows){let count=[0,0],same=0,opp=0;for(let d=a.day1;d<a.day2;d++){let p=mod(a.p0+d-a.day0,60),s=p%10;if(s===4||s===5){count[s-4]++;same+=+(a.q%2===s-4);opp+=+(a.q%2!==s-4)}}check(same+opp===count[0]+count[1]);historical.push({year:a.year,q:a.q,count,same,opp})}
const sum=a=>a.reduce((s,v)=>s+v,0),range=a=>[Math.min(...a),Math.max(...a)];
let weights=counters.counters.twice,sourceSoil=weights.filter(x=>x.origin==="土"),central=sourceSoil.filter(x=>x.to===5).length,outward=sourceSoil.filter(x=>x.to===4).length;check(central===10&&outward===8);check(sourceSoil.length===18);
return {scope:"Original four-earth matrix reused GZ634 and checked against independent transcription of Kyoto/Wikisource; native central stem transfer example extended algebraically to six xun, not independent six examples. Nominal central days and seasonal soil not same calendar gate. GZ701 historical soil windows only, later seasonal polarity counterfactual. GZ613 counters reused without day conversion.",checks,matrix,rotations,elements,generalMatches,pairs,symmetry,sameQuarter,addressCounts:{branchSlots:72,matched:60,outer:48,center:12,lone:12,void:12},weights:{sourceSoil:sourceSoil.length,central,outward},nominal,nominalSummary:{overlap:range(nominal.map(x=>sum(x.over))),same:range(nominal.map(x=>x.same)),opposite:range(nominal.map(x=>x.opp))},historical,historicalSummary:{overlap:sum(historical.map(x=>sum(x.count))),same:sum(historical.map(x=>x.same)),opposite:sum(historical.map(x=>x.opp)),stem:[0,1].map(i=>sum(historical.map(x=>x.count[i])))}};
}
console.log(JSON.stringify(run(...process.argv.slice(2,5).map(x=>JSON.parse(readFileSync(x,'utf8'))))));
