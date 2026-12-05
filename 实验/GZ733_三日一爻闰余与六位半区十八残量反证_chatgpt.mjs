import {readFileSync} from "node:fs";
function experiment(a,b,c){
 let checks=0;const ck=x=>{if(!x)throw Error("check "+checks);checks++},sum=v=>v.reduce((s,x)=>s+x,0),hist=v=>v.reduce((h,x)=>(h[x]=(h[x]||0)+1,h),{}),mod=(x,n)=>(x%n+n)%n;
 const alloc=[28,36,38].map(w=>{let q=Math.floor(w/6),r=w%6,patterns=[];for(let mask=0;mask<64;mask++){let v=Array.from({length:6},(_,i)=>q+(mask>>i&1));if(sum(v)!==w)continue;let halves=Array.from({length:6},(_,i)=>v[i]+v[(i+1)%6]+v[(i+2)%6]);patterns.push({v,halves});}ck(patterns.every(x=>x.halves.every((h,i)=>h+x.halves[(i+3)%6]===w)));return {w,q,r,patterns,hist:hist(patterns.flatMap(x=>x.halves))};});ck(alloc.map(x=>x.patterns.length).join()==="15,1,15");ck(Object.keys(alloc[1].hist).join()==="18");ck(!alloc[0].hist[18]);
 const days=Array.from({length:90},(_,i)=>i),target=days.filter(i=>i>=72),sets=Array.from({length:10},(_,phase)=>days.filter(i=>i%10===phase));ck(sets.every(x=>x.length===9));
 const pairs=[];for(let p=0;p<10;p++)for(let q=0;q<10;q++){let x=new Set(sets[p]),y=new Set(sets[q]),u=new Set([...x,...y]);let hits=target.filter(i=>u.has(i)).length;let consecutive=0,run=0;for(let i of days){run=u.has(i)?run+1:0;consecutive=Math.max(consecutive,run)};pairs.push({p,q,countWithMultiplicity:18,distinct:u.size,hits,consecutive});}
 ck(pairs.every(x=>x.distinct===(x.p===x.q?9:18)));ck(Math.max(...pairs.map(x=>x.hits))===4);ck(Math.max(...pairs.map(x=>x.consecutive))===2);
 const diff=pairs.filter(x=>x.p!==x.q),same=pairs.filter(x=>x.p===x.q);const distinctHist=hist(diff.map(x=>x.hits)),sameHist=hist(same.map(x=>x.hits));ck(diff.length===90);
 const yearly={singleResidual:36,dualDistinctResidual:72,target:72,maximumOverlap:16,minimumMisplaced:56};ck(yearly.maximumOverlap===4*4);
 const yi=b.rows.find(x=>x.name==="颐"),meng=b.rows.find(x=>x.name==="蒙"),gui=b.rows.find(x=>x.name==="归妹");ck(yi.position===4);const sixLineExamples=[yi,meng,gui].map(x=>{let n=a.native.find(y=>y.name===x.name);return {name:x.name,world:x.position,rawCount:n.count,annotation:n.annotation,forward:Array.from({length:6},(_,i)=>mod(x.position-1+i,6)+1),backward:Array.from({length:6},(_,i)=>mod(x.position-1-i,6)+1)};});
 ck(c.counters.tokens.filter(x=>x.origin==="土").length===9);
 return {scope:"Received text three days per line plus residual one and ten days per line. Nested repetition, phase duplication and balanced six-line allocation are diagnostic hypotheses, not historical algorithms. No actual dates or divination.",checks,alloc,pairs,distinctHist,sameHist,yearly,sixLineExamples,sourceSoil9:9,quarter:{oneResidual:9,twoDistinct:18,maxOverlap:4,minimumMisplaced:14}};
}
const load=p=>JSON.parse(readFileSync(new URL("../"+p,import.meta.url),"utf8"));
console.log(JSON.stringify(experiment(...["原始证据/GZ732_京氏积算起数六十循环与步长可达性反证实际输出_chatgpt.json","原始证据/GZ730_京氏建候积算六位与世爻双坐标反证实际输出_chatgpt.json","原始证据/GZ613_五方九筹与休旺双输出实际结果_chatgpt.json"].map(load)),null,2));
