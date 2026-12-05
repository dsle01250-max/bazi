import {readFileSync} from "node:fs";
function experiment(a,b,c){
let checks=0;const ck=x=>{if(!x)throw Error("check "+checks);checks++},sum=v=>v.reduce((s,n)=>s+n,0),hist=v=>v.reduce((h,n)=>(h[n]=(h[n]||0)+1,h),{}),mod=(x,n)=>(x%n+n)%n;
const rows=a.rows,weights=[6,7,8,9].map(n=>({n,w:n*4}));ck(weights.map(x=>x.w).join()==="24,28,32,36");ck(sum(weights.map(x=>x.w))===120);
const pairs=c.rows.map(r=>{let x=r.names.map(n=>rows.find(q=>q.name===n)),w=x.map(q=>q.count);return {year:r.year,names:r.names,weights:w,sum:sum(w),residual:90-sum(w),fold:r.predicted.foldTotal,rail:r.predicted.railTotal,qi:x.map(q=>q.qiStart),start:x.map(q=>q.start)}});
const pairHist=hist(pairs.map(x=>x.sum)),residualHist=hist(pairs.map(x=>x.residual));ck(pairs.length===32);ck(sum(pairs.map(x=>x.sum))===33*36+31*28);ck(pairs.every(x=>x.residual%4===2));ck(pairs.filter(x=>x.residual===18).length===pairHist[72]);
const pool=b.counters.tokens;ck(pool.length===45);ck(pool.filter(x=>x.origin==="土").length===9);const budget={source:18,nonSoil:72};
const match=pairs.filter(x=>x.sum===72),foldCross=hist(pairs.map(x=>`${x.sum}/${x.fold}`));const pure=rows.filter(x=>x.index===0);ck(pure.every(x=>x.count===36));let opposite=[];
for(let i=0;i<rows.length;i++)for(let j=i+1;j<rows.length;j++){let x=rows[i],y=rows[j];if(mod(x.start-y.start,12)!==6)continue;
 // Each 'candidate pentad' is assumed 5 days, anchored at the stated starting qi.
 const addr=q=>mod(2*mod(q.start,12)+mod(q.start,2),24)*15;
 const mask=q=>new Set(Array.from({length:q.count*5},(_,k)=>mod(addr(q)+k,360)));
 let X=mask(x),Y=mask(y),overlap=[...X].filter(t=>Y.has(t)).length,gap=360-new Set([...X,...Y]).size;ck(gap-overlap===360-5*(x.count+y.count));opposite.push({names:[x.name,y.name],weights:[x.count,y.count],overlap,gap});}
 const oppositeHist=hist(opposite.map(x=>`${x.weights.slice().sort().join("+")}/${x.overlap}/${x.gap}`));ck(opposite.every(x=>x.overlap===0));ck(opposite.every(x=>x.gap===0||x.gap===40||x.gap===80));
 const proposed=[{name:"老阳两次",weights:[36,36]},{name:"老阳少阳",weights:[36,28]},{name:"少阳两次",weights:[28,28]}].map(q=>({...q,residual:90-sum(q.weights),fiveDayTotal:5*sum(q.weights)}));
 return {scope:"GZ730 corrected count model, not raw original counts. GZ613 budget as frozen control. No historical day generation; arbitrary opposite starts and 5-day duration purely diagnostic.",checks,weights,pairs,pairHist,residualHist,foldCross,match:match.map(x=>x.names),budget,proposed,opposite,oppositeHist,rawVariants:[{name:"恒",raw:38,corrected:28},{name:"大畜",raw:28,corrected:36},{name:"归妹",raw:38,corrected:28}]};
}
const load=p=>JSON.parse(readFileSync(new URL("../"+p,import.meta.url),"utf8"));
console.log(JSON.stringify(experiment(...["原始证据/GZ730_京氏建候积算六位与世爻双坐标反证实际输出_chatgpt.json","原始证据/GZ613_五方九筹与休旺双输出实际结果_chatgpt.json","原始证据/GZ727_稽览图折轨三十二行原表与双权重日读实际输出_chatgpt.json"].map(load)),null,2));
