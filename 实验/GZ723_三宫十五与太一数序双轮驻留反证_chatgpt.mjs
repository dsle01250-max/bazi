import {readFileSync} from "node:fs";
function experiment(a,b,c,d){
 let checks=0;const ck=v=>{if(!v)throw Error("check "+checks);checks++};const sum=x=>x.reduce((s,n)=>s+n,0),nums=a.counters.pal,tokens=a.counters.tokens;
 const lines=c.native.map(x=>x.line.slice().sort((a,b)=>a-b).join(","));
 let triples=[];for(let i=1;i<=9;i++)for(let j=i+1;j<=9;j++)for(let k=j+1;k<=9;k++)if(i+j+k===15)triples.push([i,j,k]);ck(triples.length===8&&triples.every(x=>lines.includes(x.join(","))));
 const covers=[];for(let i=0;i<8;i++)for(let j=i+1;j<8;j++)for(let k=j+1;k<8;k++)if(new Set([triples[i],triples[j],triples[k]].flat()).size===9)covers.push([triples[i],triples[j],triples[k]]);ck(covers.length===2);
 const through=triples.filter(x=>x.includes(5));ck(through.length===4);const consecutive=nums.map((n,i)=>[n,nums[(i+1)%9],nums[(i+2)%9]]);ck(consecutive.filter(x=>sum(x)===15).length===1);
 const order=nums.slice(),withReturn=[...order,5], E=["水","木","土","金","火"];
 const readPath=order=>order.flatMap(n=>tokens.filter(t=>t.to===n).map(t=>({pal:n,origin:t.origin,id:t.origin+":"+t.i})));
 const single=readPath(order),returnPath=readPath(withReturn);ck(single.length===45&&returnPath.length===50);ck(single.filter(x=>x.origin==="土").length===9&&returnPath.filter(x=>x.origin==="土").length===14);
 let paths=[];for(let rev1 of [false,true])for(let rev2 of [false,true]){
 const seq=[...(rev1?single.slice().reverse():single),...(rev2?single.slice().reverse():single)];let hits=[];for(let phase=0;phase<90;phase++){let soil=Array.from({length:90},(_,i)=>seq[(i+phase)%90].origin==="土");let h=soil.slice(72).filter(Boolean).length;hits.push(h)};paths.push({rev1,rev2,soilPositions:seq.map((x,i)=>x.origin==="土"?i:null).filter(x=>x!==null),hits,best:Math.max(...hits),bestPhases:hits.map((h,i)=>h===Math.max(...hits)?i:null).filter(x=>x!==null),fixed:hits[0]});
 }
 ck(paths[0].best===9);ck(paths.every(x=>x.best<=18));
 const blocks=[order.slice(0,3),order.slice(3,6),order.slice(6,9)].map(x=>({pal:x,weight:sum(x)}));ck(blocks.map(x=>x.weight).join()==="6,15,24");
 const outgoing=order.slice(0,4),incoming=order.slice(5,9);ck(sum(outgoing)===10&&sum(incoming)===30);
 const budgets=[{name:"单次数字访问",visits:order,weight:single.length,source:Object.fromEntries(E.map(e=>[e,single.filter(t=>t.origin===e).length]))},{name:"含末归中",visits:withReturn,weight:returnPath.length,source:Object.fromEntries(E.map(e=>[e,returnPath.filter(t=>t.origin===e).length]))}];
 return {scope:"Frozen GZ613, GZ722, GZ721, GZ615. Weighted duration = palace counters, and end return counted as dwell, both diagnostic not native claims. All triples exact, no historical chronology inferred.",checks,triples,covers,through,consecutive,blocks,budgets,paths,oldGZ615Keys:Object.keys(d),previousLineBest:b.arbitraryWithinLine.best};
}
const load=p=>JSON.parse(readFileSync(new URL("../"+p,import.meta.url),"utf8"));
console.log(JSON.stringify(experiment(...["原始证据/GZ613_五方九筹与休旺双输出实际结果_chatgpt.json","原始证据/GZ722_三宫十五与季土十八日序容量反证实际输出_chatgpt.json","原始证据/GZ721_胡渭十五拆线与六线九十筹反证实际输出_chatgpt.json","原始证据/GZ615_太一两入中宫与纳音实际输出_chatgpt.json"].map(load)),null,2));
