// GZ851, exact function executed in V8; Node replay from repo root
import fs from 'node:fs';
function experiment(n,g){
 const a=n.sex, E="木火土金水", P={子:"卯",丑:"戌",寅:"巳",卯:"子",辰:"辰",巳:"申",午:"午",未:"丑",申:"寅",酉:"酉",戌:"未",亥:"亥"};
 const relation=(s,t)=>["同","我生","我克","克我","生我"][(E.indexOf(t)-E.indexOf(s)+5)%5];
 const rows=[];for(const s of a)for(const t of a)if(P[s.pillar[1]]===t.pillar[1]){const rel=relation(s.element,t.element),q=rel==="我克"?1:rel==="克我"?0:null,reverse=P[t.pillar[1]]===s.pillar[1];rows.push({s:s.pillar,t:t.pillar,se:s.element,te:t.element,rel,q,reverse,roleHost:q===null?null:Number(q===1),roleGuest:q===null?null:Number(q===0)})}
 const counts={};for(const v of rows)counts[v.rel]=(counts[v.rel]||0)+1;
 const conflicting=rows.filter(v=>v.q!==null), reversible=conflicting.filter(v=>v.reverse);
 const edges=g.hosts.flatMap(h=>h.targets.map(t=>({host:h.p,guest:t,element:h.e,from:h.k,to:h.k==="large"?"small":"large"})));
 const mutual=edges.filter(e=>edges.some(f=>f.host===e.guest&&f.guest===e.host));
 const multi=g.allMasks.reduce((s,n,i)=>s+((i.toString(2).match(/1/g)||[]).length>1?n:0),0);
 const witnesses=g.punish.map(p=>{const v=rows.find(v=>v.s===p.source&&v.t===p.target);return {old:p.relation,new:v?.rel,match:p.relation===v?.rel}});
 const checks={branchPermutation:new Set(Object.values(P)).size===12,rows:rows.length===300,eachRelation:Object.values(counts).length===5&&Object.values(counts).every(v=>v===60),oldFive:witnesses.every(v=>v.match),reverseArcs:rows.filter(v=>v.reverse).length===150,conflicting:conflicting.length===120&&reversible.length===60,roleFlip:conflicting.every(v=>v.roleHost+v.roleGuest===1),doubleFlip:reversible.every(v=>{const w=rows.find(w=>w.s===v.t&&w.t===v.s);return w&&w.q===1-v.q&&w.roleGuest===v.roleHost}),edges:edges.length===48&&mutual.length===40,wood:edges.filter(e=>e.element==="木").length===16&&mutual.filter(e=>e.element==="木").length===8,multi:multi===1424,allMasks:g.allMasks.reduce((a,b)=>a+b,0)===g.total};
 if(Object.values(checks).some(v=>!v))throw Error(JSON.stringify(checks));
 return {scope:"Formal directed branch pairs, explicit subtype edges, frozen aggregate masks. Unlisted reverse edges unknown, not negative. Binary role output encodes local textual preference, not fortune or complete judgment. No real calendar.",P,counts,rows,conflicting:conflicting.length,reversibleConflicting:reversible.length,nonReversibleConflicting:conflicting.length-reversible.length,roleCases:conflicting.length*2,edges,mutualEdges:mutual.length,unknownReverseEdges:edges.filter(e=>!mutual.includes(e)),multi,multiMasks:g.allMasks.map((count,mask)=>({mask,count})).filter(v=>(v.mask.toString(2).match(/1/g)||[]).length>1),witnesses,checks};
}
const n=JSON.parse(fs.readFileSync('原始证据/GZ614_五方配筹与纳音实际输出_chatgpt.json','utf8'));
const g=JSON.parse(fs.readFileSync('原始证据/GZ617_五位置纳音触发与胎元实际输出_chatgpt.json','utf8'));
console.log(JSON.stringify(experiment(n,g),null,2));
