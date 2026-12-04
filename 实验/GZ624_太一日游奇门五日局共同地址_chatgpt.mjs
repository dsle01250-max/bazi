import {readFileSync} from 'node:fs';
const read=p=>JSON.parse(readFileSync(new URL('../'+p,import.meta.url),'utf8'));
function run(old,prev){
 const mod=(x,n)=>(x%n+n)%n,range=n=>Array.from({length:n},(_,i)=>i),wrap=x=>1+mod(x-1,9);
 const A=[1,8,3,4,9,2,7,6], names=["冬至","立春","春分","立夏","夏至","立秋","秋分","立冬"];
 const sections=range(8).map(s=>{
  const a=A[s],eps=s<4?1:-1;
  const rows=range(45).map(d=>{const q=Math.floor(d/5),r=Math.floor(q/3),u=q%3,K=wrap(a+eps*(r-3*u)),P=wrap(a+d),phase5=d%5,phase9=d%9,phase3=d%3;
   const inv=mod(10*phase9+36*phase5,45);
   const qPal=mod(K-1,9),pPal=mod(P-1,9);
   // Transpose by sorting each temporal list by palace then within-palace occurrence, same palace labels.
   const taiGrouped=5*pPal+Math.floor(d/9);
   const qiGrouped=5*qPal+phase5;
   return {d,q,r,u,K,P,phase5,phase9,phase3,halfHex:Math.floor(d/3),inv,taiGrouped,qiGrouped};});
  const taiToQi=rows.map(x=>rows.find(y=>y.qiGrouped===x.taiGrouped).d);
  const cost=taiToQi.reduce((sum,x,d)=>sum+Math.abs(x-d),0);
  const pairs=new Set(rows.map(x=>`${x.P},${x.K}`)).size;
  const same=rows.filter(x=>x.P===x.K).length;
  const sameByHalf=rows.filter(x=>x.P===x.K&&x.halfHex===Math.floor(taiToQi[x.d]/3)).length;
  const transposition=rows.map(x=>({from:x.d,to:taiToQi[x.d]}));
  return {s,name:names[s],a,eps,rows,pairs,same,sameByHalf,taiToQi,cost,transposition};
 });
 const global=sections.flatMap(z=>z.rows.map(x=>{const t=z.s*45+x.d,idx=mod(t-45,360);return {...x,s:z.s,t,idx,soil:old.days[idx].old,double:old.days[idx].middle};}));
 const evaluate=(key,label)=>{const groups=new Map();for(const x of global){const k=key(x),counts=groups.get(k)||[0,0];counts[Number(x[label])]++;groups.set(k,counts)}const v=[...groups.values()];return {keys:v.length,mixed:v.filter(x=>x[0]&&x[1]).length,best:v.reduce((a,x)=>a+Math.max(...x),0),minSize:Math.min(...v.map(x=>x[0]+x[1])),maxSize:Math.max(...v.map(x=>x[0]+x[1]))}};
 const keys={P:x=>x.P,K:x=>x.K,PK:x=>`${x.P},${x.K}`,phase35:x=>`${x.phase3},${x.phase5}`,phase59:x=>`${x.phase5},${x.phase9}`,sectionP:x=>`${x.s},${x.P}`,sectionK:x=>`${x.s},${x.K}`,sectionPK:x=>`${x.s},${x.P},${x.K}`,sectionPhase59:x=>`${x.s},${x.phase5},${x.phase9}`};
 const classify=Object.fromEntries(Object.entries(keys).map(([k,f])=>[k,{tail:evaluate(f,"soil"),double:evaluate(f,"double")}]));
 // Compare same palace transposition as an actual day reindexing, not as historical conversion.
 const remap=global.map(x=>global[45*x.s+sections[x.s].taiToQi[x.d]]);
 const transport={tailSame:global.filter((x,i)=>x.soil===remap[i].soil).length,doubleSame:global.filter((x,i)=>x.double===remap[i].double).length,tailOverlap:global.filter((x,i)=>x.soil&&remap[i].soil).length,doubleOverlap:global.filter((x,i)=>x.double&&remap[i].double).length};
 const phaseContinuous=range(8).map(s=>({s,palaceReset:A[s],palaceContinuous45:1,palaceContinuous366:wrap(1+[0,46,92,138,183,229,275,321][s])}));
 const assert={sourceReuse:old.oldNew.same===312&&prev.nativeCounts.same===177,fortyfiveCRT:sections.every(s=>s.rows.every(x=>x.inv===x.d)),daily5:sections.every(s=>range(9).every(p=>s.rows.filter(x=>x.P===p+1).length===5)),qimen5:sections.every(s=>range(9).every(p=>s.rows.filter(x=>x.K===p+1).length===5)),jointUnique:sections.every(s=>s.pairs===45),reindexBijection:sections.every(s=>new Set(s.taiToQi).size===45),halfRedundant:global.every(x=>x.phase3===x.phase9%3),fullAddress:classify.sectionPK.tail.keys===360&&classify.sectionPhase59.double.keys===360,globalMask:global.filter(x=>x.soil).length===72&&global.filter(x=>x.double).length===72,transportNotInvariant:transport.tailSame<360&&transport.doubleSame<360};
 return {scope:"Ideal 360 day, winter solstice zero, 45-day sections. Taiyi reanchored at section palace per Zhenjing Zhinan; numerical ascending palace chosen per prior GZ312 candidate; Qimen formula reused from GZ290, not new historic proof. Korean Hao-gu-wa collection is a later textual witness, not independent early provenance. CRT, label-preserving permutation and classification are mathematical, not claim of historical conversion. Soil masks from GZ620 converted from Lichun origin.",sections,classify,transport,phaseContinuous,assert};
}
const out=run(read('原始证据/GZ620_中气双九与季末土旺实际输出_chatgpt.json'),read('原始证据/GZ623_纪元常气半卦与双九实际输出_chatgpt.json'));if(!Object.values(out.assert).every(Boolean))throw Error('assertion');console.log(JSON.stringify(out,null,2));
