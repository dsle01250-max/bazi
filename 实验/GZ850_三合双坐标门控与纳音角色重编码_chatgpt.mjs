import {readFileSync} from 'node:fs';
function run(nayin,guest,trines){
 const mod=(x,n)=>(x%n+n)%n,R=n=>Array.from({length:n},(_,i)=>i),checks=[],ck=(n,v)=>{if(!v)throw Error(n);checks.push(n)};
 const B="子丑寅卯辰巳午未申酉戌亥",CN=["水","金","火","木"],W=["火","土","风","水"],roles=[["土","水","木"],["金","月","火"],["日","木","土"],["金","火","月"]],stages=["旺","墓","生"],sex=nayin.sex;
 ck("frozen natal and trine input coverage",sex.length===60&&sex.every(x=>x.same)&&trines.addresses.length===12&&trines.addresses.every(x=>CN[mod(x.i+2,4)]===x.trine));
 const coord=R(12).map(b=>({b,branch:B[b],z:mod(10-b,12),trine:CN[b%4],west:W[mod(10-b,4)],stage:stages[b%3],day:roles[b%4],night:[roles[b%4][1],roles[b%4][0],roles[b%4][2]]}));
 const gates=[1,2].map(c=>{const rows=coord.map(x=>{let g=mod(c-x.b,12);return {...x,g,gbranch:B[g],rawGroup:CN[g%4],rawStage:stages[g%3],rawRoles:roles[g%4],correctGroup:CN[mod(c-g,4)],correctStage:stages[mod(c-g,3)],correctRoles:roles[mod(c-g,4)]}});
 return {c,rows,groupMap:Object.fromEntries(rows.map(x=>[x.rawGroup,x.trine])),stageMap:Object.fromEntries(rows.map(x=>[x.rawStage,x.stage])),rawGroupHits:rows.filter(x=>x.rawGroup===x.trine).length,correct:rows.every(x=>x.correctGroup===x.trine&&x.correctStage===x.stage&&x.correctRoles.join()===x.day.join())}});
 ck("phase-aware inverse restores group stage and role fields",gates.every(x=>x.correct));
 ck("same-name raw groups misleading",gates.map(x=>x.rawGroupHits).join()==="0,6");
 ck("fixed group relabel fails at held-out phase",gates[1].rows.every(x=>gates[0].groupMap[x.rawGroup]!==x.trine));
 ck("fixed stage relabel fails at held-out phase",gates[1].rows.every(x=>gates[0].stageMap[x.rawStage]!==x.stage));
 const cross=sex.map(x=>{let b=x.i%12;return {i:x.i,pillar:x.pillar,b,group:CN[b%4],stage:stages[b%3],N:x.element}});
 function hist(fields){const m=new Map();for(const x of cross){let k=fields.map(f=>x[f]).join(",");m.set(k,(m.get(k)||0)+1)}return {fields,keys:m.size,hist:[...m.values()].reduce((o,v)=>(o[v]=(o[v]||0)+1,o),{})}}
 const partitions=[["N"],["group"],["N","group"],["N","stage"],["N","group","stage"],["N","b"]].map(hist);
 ck("group stage Nayin joint address unique",partitions[4].keys===60&&partitions[4].hist[1]===60&&partitions[5].keys===60);
 ck("nayin and trine group cross independent",partitions[2].keys===20&&partitions[2].hist[3]===20&&partitions[3].keys===15&&partitions[3].hist[4]===15);
 const lifts=gates.map(({c})=>{let rows=[],maps={};for(let y=0;y<5;y++)for(let m=0;m<12;m++){let b=mod(m+2,12),g=mod(c-b,12),q=mod(2+12*y+m,60),p=mod(2+12*y+mod(g-2,12),60),u=sex[q].element,v=sex[p].element;rows.push({y,m,b,g,q,p,u,v,old:sex[q].pillar,new:sex[p].pillar});(maps[u]??={})[v]=(maps[u][v]||0)+1}return {c,rows,maps,same:rows.filter(x=>x.u===x.v).length,images:Object.values(maps).map(x=>Object.keys(x).length),bijective:new Set(rows.map(x=>x.p)).size===60}});
 ck("pillar lifts bijective but nayin projection not fixed label map",lifts.every(x=>x.bijective&&x.images.every(v=>v>1))&&lifts.map(x=>x.same).join()==="40,20");
 ck("joint address permits phase-aware nayin reconstruction",lifts.every(x=>x.rows.every(y=>{let z=cross.filter(w=>w.N===y.u&&w.b===y.b);return z.length===1&&z[0].i===y.q})));
 const triggers=guest.woodPairs.filter(x=>x.explicit&&x.trigger);ck("native same-element subtype directions preserved",triggers.length===16&&triggers.filter(x=>x.output==="大").length===8&&triggers.filter(x=>x.output==="小").length===8);
 return {scope:"Frozen GZ749/GZ614/GZ616. b=Zi0; z=10-b conditional equal address coordinate from GZ261. g=c-b is GZ199 symbolic model; candidate year-preserving month pillar lift is not native six-ren stem prescription. New tests: phase-dependent labels and roles, joint Nayin address and noncommuting projection. No historical date or chart.",coord,gates,partitions,cross,lifts,guestTriggers:triggers,checks};
}
console.log(JSON.stringify(run(...["原始证据/GZ614_五方配筹与纳音实际输出_chatgpt.json","原始证据/GZ616_生死覆写与纳音主客实际输出_chatgpt.json","原始证据/GZ749_用户四生四墓土枢纽与跨文明三合四元素双坐标实际输出_chatgpt.json"].map(p=>JSON.parse(readFileSync(new URL('../'+p,import.meta.url),'utf8')))),null,2));
