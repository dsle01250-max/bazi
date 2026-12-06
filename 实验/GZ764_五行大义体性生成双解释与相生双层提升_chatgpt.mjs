import {readFileSync} from 'node:fs';
function run(g,m){
const checks=[],ok=(s,v)=>{if(!v)throw Error(s);checks.push(s)};
const body={木:["温柔","曲直","少阳"],火:["明热","炎上","太阳"],土:["含散持实","稼穑","中"],金:["强冷","从革","少阴"],水:["寒虚","润下","太阴"]};
const rows=g.pairs.map(x=>({element:x.element,birth:x.a,completion:x.b,body:body[x.element][0],function:body[x.element][1],position:body[x.element][2],birthParity:x.polA,completionParity:x.polB,seasonMonth:x.element==="土"?null:m.branches.filter(y=>y.sourceMain===x.element).map(y=>y.branch),localEarth:x.element==="土"?"中":m.branches.find(y=>y.residual===x.element).branch}));
ok("source five functional outputs and frozen numeric pairs",rows.every(x=>x.completion===x.birth+5)&&new Set(rows.map(x=>x.function)).size===5);
const monthOrder=["水","木","火","金"],groups=monthOrder.map(e=>{const x=rows.find(y=>y.element===e);return{element:e,branches:[...x.seasonMonth,x.localEarth],base:x.birth,localSoil:5,result:x.completion}});
ok("Chang Cong four directional groups cover twelve branches",new Set(groups.flatMap(x=>x.branches)).size===12&&groups.every(x=>x.branches.length===3&&x.result===x.base+x.localSoil));
const z=rows.map(x=>x.birth),global=(d)=>z.map(x=>x+5+d),local=(d)=>z.map((x,i)=>x+5+d[i]),base=global(0);
ok("Zheng and Chang baseline identical",JSON.stringify(base)===JSON.stringify(local([0,0,0,0,0])));
// Conditional perturbations, not a historical prediction: shared vs independently indexed earth term.
const shocks=rows.map((x,i)=>({earth:x.localEarth,globalDelta:global(1).map((v,j)=>v-base[j]),localDelta:local(z.map((_,j)=>+(j===i))).map((v,j)=>v-base[j])}));
ok("common parameter affects all outputs, local input only one",shocks.every(x=>x.globalDelta.reduce((s,v)=>s+v,0)===5&&x.localDelta.reduce((s,v)=>s+v,0)===1));
const cycles={generation:["水","火","木","金","土"],production:["木","火","土","金","水"],season:["木","火","金","水"]};
const pairs=Object.fromEntries(rows.map(x=>[x.element,[x.birth,x.completion]]));
const edges=cycle=>cycle.map((x,i)=>[x,cycle[(i+1)%cycle.length]]);
const same=(a,b)=>a[0]===b[0]&&a[1]===b[1];
const contracted=Object.fromEntries(Object.entries(cycles).map(([k,v])=>[k,v.filter(x=>x!=="土")]));
const overlap=(a,b)=>edges(a).filter(x=>edges(b).some(y=>same(x,y))).length;
ok("production without soil matches seasonal cyclic order, number order does not",overlap(contracted.production,cycles.season)===4&&overlap(contracted.generation,cycles.season)<4);
const production=edges(cycles.production).map(([from,to])=>({from,to,birthParityFlip:pairs[from][0]%2!==pairs[to][0]%2}));
ok("four production edges flip birth-number parity, one does not",production.filter(x=>x.birthParityFlip).length===4);
const S=(n,preserveParity)=>{const row=rows.find(x=>n===x.birth||n===x.completion),target=cycles.production[(cycles.production.indexOf(row.element)+1)%5],p=pairs[target];return preserveParity?p.find(x=>x%2===n%2):p[+(n===row.completion)]};
const T=n=>n<=5?n+5:n-5;
const lifts=Array.from({length:10},(_,i)=>i+1).map(n=>({n,sStage:S(n,false),sParity:S(n,true),commuteStage:S(T(n),false)===T(S(n,false)),commuteParity:S(T(n),true)===T(S(n,true))}));
ok("two distinct typed lifts commute with frozen completion involution",lifts.every(x=>x.commuteStage&&x.commuteParity)&&lifts.filter(x=>x.sStage===x.sParity).length===2);
ok("both lifts close after five production steps",lifts.every(x=>[false,true].every(k=>Array.from({length:5}).reduce(n=>S(n,k),x.n)===x.n)));
const monthDiagnostic=groups.map(x=>({element:x.element,months:x.branches,wholeMonth:[60,30],seasonal:[72,18],boundaryShift:12}));
ok("month grouping is not a duration rule",monthDiagnostic.every(x=>x.wholeMonth[1]-x.seasonal[1]===12));
return {scope:"Kyoto v1 L7–20/23–30/42–45 and v2 L7–8; source witness 1892 pp4,9–11. Frozen GZ747 numeric pairs, GZ763 residual and main addresses. Local independent perturbation and two lifts are conditional identifiability constructions, not historical equations. Numeric order not physical temporal succession. Month diagnostic assumes equal nominal months only, not actual calendar.",checks,rows,groups,base,shocks,cycles,contracted,generationEdgeOverlap:overlap(contracted.generation,cycles.season),productionEdgeOverlap:4,production,lifts,monthDiagnostic};
}
const g=JSON.parse(readFileSync(new URL("../原始证据/GZ747_用户土数加五阴阳对合与九宫双态及季土时间判别实际输出_chatgpt.json",import.meta.url),'utf8'));
const m=JSON.parse(readFileSync(new URL("../原始证据/GZ763_五行大义体杂支干杂方位杂多层读出反证实际输出_chatgpt.json",import.meta.url),'utf8'));
console.log(JSON.stringify(run(g,m),null,2));
