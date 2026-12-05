import {readFileSync} from "node:fs";
function experiment(a,b,c){
 let checks=0;const ck=v=>{if(!v)throw Error("check "+checks);checks++};const sum=x=>x.reduce((s,n)=>s+n,0);
 const E=["水","木","土","金","火"],tokens=a.counters.tokens,lines=b.native.map(x=>x.line);
 const source=line=>Object.fromEntries(E.map(e=>[e,tokens.filter(t=>t.origin===e&&line.includes(t.to)).length]));
 const table=lines.map((line,i)=>({i,line,origins:source(line)}));
 ck(table.every(x=>sum(Object.values(x.origins))===15));
 const pools=[{name:"横纵",ids:[0,1,2,3,4,5]},{name:"四中线",ids:[1,4,6,7]},{name:"四外围线",ids:[0,2,3,5]}].map(x=>({...x,total:x.ids.length*15,origins:Object.fromEntries(E.map(e=>[e,sum(x.ids.map(i=>table[i].origins[e]))])),center:5*x.ids.filter(i=>lines[i].includes(5)).length}));
 ck(pools[0].total===90&&Object.values(pools[0].origins).every(x=>x===18));ck(pools[1].origins.土===24&&pools[2].origins.土===8);
 const soil=table.slice(0,6).map(x=>x.origins.土);ck(soil.join()==="4,5,0,4,5,0");
 let perms=[];function rec(v,rest){if(!rest.length){perms.push(v);return}for(const x of rest)rec([...v,x],rest.filter(y=>y!==x))}rec([],Array.from({length:6},(_,i)=>i));ck(perms.length===720);
 const hist={},strictHist={},witness=[];let best=-1,strictBest=-1,strictWitness=null;
 for(const p of perms){const overlap=soil[p[5]]+Math.min(3,soil[p[4]]);hist[overlap]=(hist[overlap]||0)+1;if(overlap>best){best=overlap;witness.length=0;}if(overlap===best)witness.push(p);
 for(let bits=0;bits<64;bits++){let seq=p.flatMap((i,j)=>{let l=lines[i].slice();if(bits>>j&1)l.reverse();return l.flatMap(n=>tokens.filter(t=>t.to===n).map(t=>t.origin))});const h=seq.slice(72).filter(x=>x==="土").length;strictHist[h]=(strictHist[h]||0)+1;if(h>strictBest){strictBest=h;strictWitness={p,bits,soilPositions:seq.map((x,i)=>x==="土"?i:null).filter(x=>x!==null)}}}
 }
 ck(best===8&&strictBest<=best);ck(sum(Object.values(hist))===720&&sum(Object.values(strictHist))===46080);
 const intersections=Array.from({length:6},(_,i)=>Array.from({length:5},(_,j)=>Math.max(0,Math.min(15*(i+1),18*(j+1))-Math.max(15*i,18*j))));ck(intersections.every(row=>sum(row)===15));ck(Array.from({length:5},(_,j)=>sum(intersections.map(row=>row[j]))).every(x=>x===18));
 const boundaries15=Array.from({length:7},(_,i)=>15*i),boundaries18=Array.from({length:6},(_,i)=>18*i),shared=boundaries15.filter(x=>boundaries18.includes(x));ck(shared.join()==="0,90");
 return {scope:"GZ613 frozen origin tokens, GZ721 lines, GZ627 prior calendar evidence retained. Nominal 90-day control, conditional mapping of one token to one day; no historical calendar reconstruction.",checks,oldGZ627Keys:Object.keys(c),table,pools,soil,arbitraryWithinLine:{hist,best,bestPermutations:witness,minimumMisplaced:18-best,symmetricDifference:36-2*best},palaceOrder:{hist:strictHist,best:strictBest,witness:strictWitness},intersections,boundaries15,boundaries18,shared};
}
const load=p=>JSON.parse(readFileSync(new URL("../"+p,import.meta.url),"utf8"));
console.log(JSON.stringify(experiment(...["原始证据/GZ613_五方九筹与休旺双输出实际结果_chatgpt.json","原始证据/GZ721_胡渭十五拆线与六线九十筹反证实际输出_chatgpt.json","原始证据/GZ627_宣明没日有效计数与九日格实际输出_chatgpt.json"].map(load)),null,2));
