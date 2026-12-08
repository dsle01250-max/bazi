// GZ962 复用冻结GZ926结果；非生产共享算子
import fs from 'node:fs';
function experiment(frozen){
 const checks=[];const ck=(n,x)=>{if(!x)throw Error(n);checks.push(n)};
 const z="子丑寅卯辰巳午未申酉戌亥",elements=["水","土","木","木","土","火","火","土","金","金","土","水"],e="木火土金水",mod=(n,m)=>(n%m+m)%m,elem=b=>elements[z.indexOf(b)],shift=(b,r)=>z[mod(z.indexOf(b)+r,12)],rel=(a,b)=>mod(e.indexOf(b)-e.indexOf(a),5),war=(s,g)=>rel(s,g)===2?"内战":rel(g,s)===2?"外战":"非克战";
 const cases=[{source:"功曹乘太阴",sky:"木",general:"金",text:"外战"},{source:"传送乘青龙",sky:"金",general:"木",text:"内战"}].map(x=>({...x,sorted:[x.sky,x.general].sort().join(""),out:war(x.sky,x.general)}));
 const directed=[];for(const s of e)for(const g of e)directed.push({sky:s,general:g,type:war(s,g)});
 const pairs=directed.filter(x=>x.type==="内战").map(x=>({a:x,b:directed.find(y=>y.sky===x.general&&y.general===x.sky)}));
 const contexts=[...new Map(frozen.space.eligible.map(x=>[`${x.r}/${x.initialSky}/${x.initialGround}`,{r:x.r,initialSky:x.initialSky,initialGround:x.initialGround}])).values()];
 const controls=frozen.space.eligible.map(x=>{const same=context=>context.r===x.r&&context.initialSky===x.initialSky;const tr=frozen.allTr.find(t=>t.r===x.r&&t.branches[0]===x.initialSky);const counterYear=x.initialGround,counterSky=shift(counterYear,x.r);return {context:{r:x.r,initialSky:x.initialSky,initialGround:x.initialGround,transmissions:tr?.branches},positive:{yearGround:x.yearGround,yearSky:x.yearSky,water:elem(x.yearSky)==="水"},formalControl:{yearGround:counterYear,yearSky:counterSky,water:elem(counterSky)==="水"},initialThreat:rel(elem(x.initialGround),elem(x.initialSky))===2}});
 ck("explicit_roles_match",cases.every(x=>x.out===x.text));ck("same_unordered_elements",cases[0].sorted===cases[1].sorted);ck("opposite_war",cases[0].out!==cases[1].out);ck("twentyfive_abstract_pairs",directed.length===25);ck("five_inner",pairs.length===5);ck("five_reverse_outer",pairs.every(x=>x.b.type==="外战"));ck("frozen_positive_eight",controls.length===8);ck("four_distinct_contexts",contexts.length===4);ck("fixed_context_threat",controls.every(x=>x.initialThreat));ck("positive_water",controls.every(x=>x.positive.water));ck("control_metal_no_water",controls.every(x=>!x.formalControl.water&&elem(x.formalControl.yearSky)==="金"));ck("transmission_frozen_exists",controls.every(x=>x.context.transmissions?.length===3));ck("same_fixed_projection_different_gate",controls.every(x=>x.positive.water!==x.formalControl.water));ck("year_address_different",controls.every(x=>x.positive.yearGround!==x.formalControl.yearGround));
 return {round:"GZ962",scope:"原文角色关系及旧形式盘投影；未重枚举1728/144，不保证合法四课或人年独立可达；无水仅否定该特定救助接口，不代表无任何救助。25元素对不是25实际盘。",cases,directed,pairs,contexts,controls,assertions:checks};
}
const input=JSON.parse(fs.readFileSync(process.argv[2]||"原始证据/GZ926_天官作用层与行年救助及前后五将对称实际输出_chatgpt.json",'utf8'));
console.log(JSON.stringify(experiment(input),null,2));
