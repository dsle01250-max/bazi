import {readFileSync} from 'node:fs';
const load=p=>JSON.parse(readFileSync(new URL('../'+p,import.meta.url),'utf8'));
function run(old,rows){
 const names=["S","M","Q","F","A"],P=["土","木","火","日","金","水","月"],weights=[5,4,2,3,1];
 const order=(night,opposition)=>[...(night?["M","S"]:["S","M"]),"Q",...(opposition?["F"]:[]),"A"];
 const grid=[];
 for(let night of [false,true])for(let opposition of [false,true])for(let mask=0;mask<32;mask++){
  const eligible=Object.fromEntries(names.map((x,i)=>[x,Boolean(mask&(1<<i))])),o=order(night,opposition),selected=o.find(x=>x==="A"||eligible[x]);
  const code=Object.fromEntries(names.map(x=>[x,0]));o.forEach((x,i)=>{code[x]=(x==="A"||eligible[x])?o.length-i:0});
  const encoded=names.reduce((a,x)=>code[x]>code[a]?x:a);
  grid.push({night,opposition,mask,eligible,order:o,selected,encoded,qualified:eligible[selected]});
 }
 function perm(a){return a.length?a.flatMap((v,i)=>perm(a.filter((_,j)=>i!==j)).map(q=>[v,...q])):[[]]}
 const policies=perm(names).map(o=>({order:o,match:grid.filter(x=>o.find(k=>k==="A"||x.eligible[k])===x.selected).length})).sort((a,b)=>b.match-a.match);
 const summaries=[];for(let night of [false,true])for(let opposition of [false,true]){const g=grid.filter(x=>x.night===night&&x.opposition===opposition);summaries.push({night,opposition,counts:Object.fromEntries(names.map(k=>[k,g.filter(x=>x.selected===k).length])),fallbackNoAspect:g.filter(x=>x.selected==="A"&&!x.qualified).length})}
 const pairs=[];for(let mask=0;mask<32;mask++){const g=grid.filter(x=>x.mask===mask),get=(n,o)=>g.find(x=>x.night===n&&x.opposition===o);pairs.push({mask,dayNightConj:get(false,false).selected!==get(true,false).selected,dayNightOpp:get(false,true).selected!==get(true,true).selected,phaseDay:get(false,false).selected!==get(false,true).selected,phaseNight:get(true,false).selected!==get(true,true).selected})}
 const transitions=Object.fromEntries(["dayNightConj","dayNightOpp","phaseDay","phaseNight"].map(k=>[k,pairs.filter(x=>x[k]).length]));
 const gates=[];
 for(let h=1;h<=12;h++)for(let masculine of [false,true])for(let aspect of [false,true])gates.push({h,masculine,aspect,daySun:aspect&&([10,11].includes(h)||([7,9].includes(h)&&masculine)),nightSun:aspect&&h===1,moon:aspect&&([1,7].includes(h)||([10,11].includes(h)&&!masculine)),syzygy:aspect&&[1,7,10,11].includes(h)});
 const gateCounts=Object.fromEntries(["daySun","nightSun","moon","syzygy"].map(k=>[k,gates.filter(x=>x[k]).length]));
 const dom=["火","金","水","月","日","水","金","火","木","土","土","木"],ex=["日","月",null,"木",null,"水","土",null,null,"火",null,"金"],tri=["日","金","土","金"],E=rows.E.map(x=>x.flatMap(([v,w])=>Array(w).fill(v)));
 const local=d=>{let s=Math.floor(d/30),roles=[dom[s],ex[s],E[s][Math.floor(d%30)],tri[s%4],P[(2+Math.floor(d/10))%7]],v=P.map(p=>roles.reduce((n,x,i)=>n+(p===x?weights[i]:0),0));return{d,roles,v,winner:P.filter((_,i)=>v[i]===Math.max(...v)).join("/")}};
 const a=local(.5),z=local(38.5),others=[local(68.5),local(98.5),local(128.5)];
 const make=(S,M)=>{const loc={S,M,Q:others[0],F:others[1],A:others[2]},sum=P.map((_,i)=>Object.values(loc).reduce((s,l)=>s+l.v[i],0));return {loc,sum,global:P.filter((_,i)=>sum[i]===Math.max(...sum)).join("/"),ordered:"S",localWinner:S.winner}};
 const examples=[make(a,z),make(z,a)];
 const assertions={oldAries:JSON.stringify(a.v)===JSON.stringify(old.examples[0].B),grid128:grid.length===128,lex128:grid.every(x=>x.encoded===x.selected),noStatic:policies[0].match<128,aggregateSame:JSON.stringify(examples[0].sum)===JSON.stringify(examples[1].sum),selectedLocalDiff:examples[0].localWinner!==examples[1].localWinner,phaseSkip:grid.filter(x=>!x.opposition).every(x=>x.selected!=="F")};
 if(Object.values(assertions).some(x=>!x))throw Error(JSON.stringify(assertions));return {scope:"Boolean eligibility masks independent of celestial feasibility; A fallback even without aspect; no lifespan estimation. Day/night and conjunction/opposition order from Moladot III i 8. Local scoring illustrative GZ606 mixed table; no physical birth charts, no accidental bonuses, no complete Ibn Ezra native scoring.",summaries,transitions,gateCounts,gates,grid,staticBest:policies[0].match,bestPolicies:policies.filter(x=>x.match===policies[0].match),policies,examples,assertions}
}
console.log(JSON.stringify(run(load('原始证据/GZ606_尊贵权重异文实际输出_chatgpt.json'),load('原始证据/GZ599_D30与埃及迦勒底界主实际输出_chatgpt.json').rows),null,2));
