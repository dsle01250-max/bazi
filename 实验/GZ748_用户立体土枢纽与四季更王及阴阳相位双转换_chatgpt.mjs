import {readFileSync} from "node:fs";
function run(prev,old){
 const checks=[],ok=(n,b)=>{if(!b)throw Error(n);checks.push(n)},mod=(x,n)=>(x%n+n)%n;
 const E=["木","火","金","水"],P=["阳","阴"],N=Object.fromEntries(prev.pairs.map(x=>[x.element,{[x.polA]:x.a,[x.polB]:x.b}]));
 const source=Array.from({length:8},(_,i)=>({i,q:Math.floor(i/2),p:i%2,from:E[Math.floor(i/2)],to:E[(Math.floor(i/2)+1)%4],inNumber:N[E[Math.floor(i/2)]][P[i%2]],outNumber:N[E[(Math.floor(i/2)+1)%4]][P[i%2]]}));
 let bestPhase=0,bestSigned=0,phaseWitness=null,signedWitness=null;
 for(let k=0;k<256;k++){let z=source.map((_,i)=>(k>>i)&1);for(let a=0;a<4;a++)for(let b=0;b<4;b++){let hits=source.filter((x,i)=>[a,b][z[i]]===(x.q+1)%4).length;if(hits>bestPhase){bestPhase=hits;phaseWitness={z,a,b}}}for(let a=0;a<8;a++)for(let b=0;b<8;b++){let hits=source.filter((x,i)=>[a,b][z[i]]===2*((x.q+1)%4)+x.p).length;if(hits>bestSigned){bestSigned=hits;signedWitness={z,a,b}}}}
 ok("two soil labels cannot decode four distinct next phases",bestPhase===4&&bestSigned===2);
 const recovered=source.map(x=>({...x,soilNumber:N["土"][P[x.p]],hiddenSeason:x.q,decoded:2*((x.q+1)%4)+x.p}));ok("context preserved all eight",new Set(recovered.map(x=>x.hiddenSeason+"/"+x.soilNumber)).size===8&&recovered.every(x=>x.decoded===2*((x.q+1)%4)+x.p));
 const shifts=source.map(x=>({from:x.from,to:x.to,polarity:P[x.p],a:x.inNumber,b:x.outNumber,diff:mod(x.outNumber-x.inNumber,10),via:[x.inNumber,N["土"][P[x.p]],x.outNumber]}));
 ok("plus-five alone cannot change phase",shifts.every(x=>x.diff%5!==0));
 const points=prev.pairs.flatMap(x=>[{n:x.a,xyz:[x.posA%3-1,1-Math.floor(x.posA/3),x.polA==="阳"?1:-1]},{n:x.b,xyz:[x.posB%3-1,1-Math.floor(x.posB/3),x.polB==="阳"?1:-1]}]);
 const pt=n=>points.find(x=>x.n===n).xyz,dist=(a,b)=>pt(a).reduce((s,v,i)=>s+(v-pt(b)[i])**2,0),T=n=>1+mod(n-1+5,10);
 let bad=[];for(let a=1;a<=10;a++)for(let b=a+1;b<=10;b++)if(dist(a,b)!==dist(T(a),T(b)))bad.push({a,b,Ta:T(a),Tb:T(b),before:dist(a,b),after:dist(T(a),T(b))});
 ok("rigid lift refuted",dist(5,4)===6&&dist(10,9)===5&&bad.length>0);
 const groups=[];for(let k=0;k<4;k++)for(let p=0;p<2;p++){let order=1;while(mod(k*order,4)!==0||mod(p*order,2)!==0)order++;groups.push({k,p,order})}
 ok("independent rotation flip no order 8",Math.max(...groups.map(x=>x.order))===4);
 const twists=Array.from({length:16},(_,mask)=>{let q=0,p=0,steps=0;do{p^=(mask>>q)&1;q=(q+1)%4;steps++}while((q||p)&&steps<9);return {mask,steps}});ok("eight closure and eight doubled",twists.filter(x=>x.steps===4).length===8&&twists.filter(x=>x.steps===8).length===8);
 const baseline=prev.orders[1].seq.flatMap(n=>Array(9).fill(prev.pairs.find(x=>x.a===n||x.b===n).element));
 const rows=Array.from({length:360},(_,d)=>{const q=Math.floor(d/90),i=d%90,active=i<72;return{d,q,dayInSeason:i,main:active?E[q]:"土",stage:active?"主气":"寄旺",pol:i<36||i>=72&&i<81?"阳":"阴",previousRepeated:baseline[i]}});
 const counts=Object.fromEntries([...E,"土"].map(e=>[e,rows.filter(x=>x.main===e).length]));
 const agreement=rows.filter(x=>x.main===x.previousRepeated).length,soilMatch=rows.filter(x=>x.main==="土"&&x.previousRepeated==="土").length;
 ok("equal annual budgets not equal schedules",Object.values(counts).every(x=>x===72)&&agreement===144&&soilMatch===72&&Object.entries(old.stats.fourSoil.counts).every(([e,n])=>counts[e]===n));
 const perSeason=E.map((e,q)=>({q,element:e,agree:rows.filter(x=>x.q===q&&x.main===x.previousRepeated).length,states:["阳"+e,"阴"+e,"阳土","阴土"],durations:[36,36,9,9]}));
 ok("four seasons agree 36 each",perSeason.every(x=>x.agree===36));
 return {scope:"Conditional computational state model, not literal ancient 3D geometry. Four seasonal successors from textual calendar order. Soil memoryless encodings exhaustive arbitrary two labels; signed target assumes preserved polarity for diagnostic. Geometry chosen Lo Shu xy + parity z. 36+36+9+9 is assumed, not attested. 360 nominal days. Reuse GZ747 pair order and GZ668 budgets.",checks,source,bestPhase,bestSigned,phaseWitness,signedWitness,recovered,shifts,points,rigidMismatches:bad,groups,twists,rows,counts,agreement,soilMatch,perSeason};
}
const read=p=>JSON.parse(readFileSync(new URL("../"+p,import.meta.url),"utf8"));
console.log(JSON.stringify(run(read("原始证据/GZ747_用户土数加五阴阳对合与九宫双态及季土时间判别实际输出_chatgpt.json"),read("原始证据/GZ668_四季寄王定位分层与虚实客气反证实际输出_chatgpt.json")),null,2));
