import {readFileSync} from 'node:fs';
const old=JSON.parse(readFileSync(new URL('../原始证据/GZ613_五方九筹与休旺双输出实际结果_chatgpt.json',import.meta.url),'utf8'));
function run(old){
 const G="甲乙丙丁戊己庚辛壬癸",Z="子丑寅卯辰巳午未申酉戌亥",mod=(x,n)=>(x%n+n)%n;
 const groups=[["水","木","甲乙","寅卯辰"],["木","火","丙丁","巳午未"],["火","土","戊己",""],["土","金","庚辛","申酉戌"],["金","水","壬癸","亥子丑"]];
 const budget=groups.map(([source,target,g,z])=>{let base=[...g,...z].map(x=>({label:x,kind:G.includes(x)?"干":"支",n:1+ +(G.includes(x)?G.indexOf(x)%2===1:Z.indexOf(x)%2===0)}));return {source,target,base,used:base.reduce((s,x)=>s+x.n,0),remaining:9-base.reduce((s,x)=>s+x.n,0)}});
 const counts=Object.fromEntries(budget.flatMap(x=>x.base.map(y=>[y.label,y.n]))),bySymbol=Object.fromEntries(budget.flatMap(x=>x.base.map(y=>[y.label,x.source])));
 const defs=[["乾","甲壬","",1,7],["坤","乙癸","",2,0],["震","庚","子午",0,1],["巽","辛","丑未",0,6],["坎","戊","寅申",0,2],["离","己","卯酉",0,5],["艮","丙","辰戌",0,4],["兑","丁","巳亥",0,3]];
 const trigrams=defs.map(([name,g,z,extra,mask])=>{let used=[...g,...z].reduce((s,x)=>s+counts[x],0)+extra,lines=Array.from({length:3},(_,i)=>(mask>>i)&1),lineRod=lines.reduce((s,x)=>s+(x?1:2),0);return{name,g,z,extra,used,lines,lineRod,sourceCounts:[...g,...z].reduce((o,x)=>(o[bySymbol[x]]=(o[bySymbol[x]]||0)+counts[x],o),{})}});
 const sum=trigrams.reduce((s,x)=>s+x.used,0),yangLines=trigrams.flatMap(x=>x.lines).filter(Boolean).length, yinLines=24-yangLines;
 const variant=[];for(let inc of [1,2])for(let dry of [1,2]){let base=22+5*inc+6,used=base+dry+2,center=45-used;variant.push({inc,dry,base,used,center,remaining12:45-base===12,center9:center===9,rodMatch:trigrams.filter(x=>x.used+(inc-1)*[...x.g].filter(g=>G.indexOf(g)%2===1).length+(x.name==="乾"?dry-1:0)===x.lineRod).length})}
 const sourceAllocation=[];for(let a=0;a<budget.length;a++)for(let b=0;b<budget.length;b++)for(let c=b;c<budget.length;c++){let used=budget.map((_,i)=>+(i===a)+ +(i===b)+ +(i===c));if(used.some((v,i)=>v>budget[i].remaining))continue;let center=budget.map((x,i)=>x.remaining-used[i]);sourceAllocation.push({dry:budget[a].source,kun:[budget[b].source,budget[c].source],center});}
 const distinct=[...new Set(sourceAllocation.map(x=>x.center.join(",")))].map(s=>s.split(",").map(Number)),bounds=budget.map((x,i)=>({source:x.source,min:Math.min(...distinct.map(v=>v[i])),max:Math.max(...distinct.map(v=>v[i]))}));
 // conditional reading of opposite branch index and inclusive stem count: primary text examples + all 60 with known standard two-day labels from frozen explicit list.
 const root=[6,7,4,5,2,3,6,7,4,5,2,3],tone={1:"土",3:"火",5:"水",7:"金",9:"木"};
 const standard=["金","火","木","土","金","火","水","土","金","木","水","土","火","木","水","金","火","木","土","金","火","水","土","金","木","水","土","火","木","水"];
 const sex=Array.from({length:60},(_,i)=>{let g=i%10,z=i%12,n=mod(root[z]-g,10)+1;return{i,pillar:G[g]+Z[z],root:G[root[z]],n,element:tone[n],expected:standard[Math.floor(i/2)],same:tone[n]===standard[Math.floor(i/2)]}});
 const examples=["庚子","丙寅","壬戌","壬申","己巳"].map(x=>sex.find(y=>y.pillar===x));
 const assertions={original45:old.counters.tokens.length===45,base22:Object.keys(counts).length===22,base33:Object.values(counts).reduce((s,x)=>s+x,0)===33,rods36:sum===36&&trigrams.every(x=>x.used===x.lineRod),lineBalance:yangLines===12&&yinLines===12,paired9:[["乾","坤"],["震","巽"],["坎","离"],["艮","兑"]].every(pair=>trigrams.filter(x=>pair.includes(x.name)).reduce((s,x)=>s+x.used,0)===9),uniqueTextVariant:variant.filter(x=>x.center9&&x.remaining12&&x.rodMatch===8).length===1,sourceBudget:budget.reduce((s,x)=>s+x.remaining,0)===12&&bounds.find(x=>x.source==="土").max===1,nayin60:sex.every(x=>x.same),examples5:examples.map(x=>x.n).join()==="1,3,5,7,9"};
 if(Object.values(assertions).some(x=>!x))throw Error(JSON.stringify({assertions,failed:sex.filter(x=>!x.same)}));
 return{scope:"Two distinct native 45-counter constructions in Wuxing Dayi. Initial stems and branches allocation by generating phase; extra counter provenance local funding is conditional, parent seeds unknown; line rods interpreted as whole/broken lines. Doubling 36/9 not a native calendrical rule. Nayin cross-check against standard table, not an independent birth chart.",budget,counts,trigrams,sum,center:45-sum,yangLines,yinLines,variant,sourceAllocation,distinctCenterVectors:distinct,bounds,sex,examples,assertions}
}
console.log(JSON.stringify(run(old),null,2));
