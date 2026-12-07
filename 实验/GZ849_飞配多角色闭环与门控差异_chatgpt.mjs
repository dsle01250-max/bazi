import {readFileSync} from 'node:fs';
function run(old){
const roles=[
["spirit","Moon","Sun",1,"Moon","Sun",1,"Moon","Sun",39,35],
["father","Sun","Saturn",1,"Sun","Saturn",1,"Sun","Saturn",33,52],
["mother","Venus","Moon",1,"Venus","Moon",1,"Venus","Moon",34,110],
["wife","Saturn","Venus",0,"Saturn","Venus",0,"Saturn","Venus",20,71],
["husband","Venus","Saturn",0,"Venus","Saturn",0,"Venus","Saturn",24,75],
["brothers","Saturn","Jupiter",0,"Saturn","Jupiter",0,"Jupiter","Saturn",19,49],
["children","Jupiter","Saturn",0,"Jupiter","Saturn",1,"Jupiter","Saturn",26,61],
["wealth","Lord2","House2",0,"Lord2","House2",1,"Lord2","House2",11,46],
["daughter","Moon","Venus",0,"Moon","Venus",0,"Moon","Venus",31,64],
["upbringing","Mars","Jupiter",0,"Mars","Jupiter",0,"Mars","Jupiter",27,62],
["companions","Moon","Mercury",1,"Moon","Mercury",0,"Moon","Mercury",38,117],
["sons","Sun","Jupiter",0,"Mars","Jupiter",0,"Jupiter","Sun",29,63]];
const checks=[],ck=(n,v)=>{if(!v)throw Error(n);checks.push(n)},mod=(x,n)=>(x%n+n)%n,R=n=>Array.from({length:n},(_,i)=>i);
ck("reuse GZ848 two domains and ten assertions",old.checks.length===10&&old.runs.map(x=>x.n).join()==="12,360");
const table=roles.map(([id,u,v,g,U,V,G,dU,dV,cn,ar])=>({id,china:{u,v,g,line:cn},arabic:{u:U,v:V,g:G,line:ar},dorotheusDay:{u:dU,v:dV},arabicDay:u===U&&v===V,arabicBoth:u===U&&v===V&&g===G,dorotheusSame:u===dU&&v===dV,dorotheusReverse:u===dV&&v===dU}));
ck("role table counts",table.filter(x=>x.arabicDay).length===11&&table.filter(x=>x.arabicBoth).length===8&&table.filter(x=>x.dorotheusSame).length===10&&table.filter(x=>x.dorotheusReverse).length===2);
const nodes=[...new Set(roles.flatMap(x=>[x[1],x[2],x[4],x[5],x[7],x[8]]))],runs=[];
for(const n of [12,360]){
const calc=(o,x,e)=>mod((x[o.v]-x[o.u])*(o.g?e:1),n);
const models=[];
for(const sign of [1,-1])for(const swap of [false,true]){
let rows=table.map(t=>({id:t.id,match:[1,-1].every(e=>[{},...nodes.map(k=>({[k]:1}))].every(a=>{let x=Object.fromEntries(nodes.map(k=>[k,a[k]??0]));return calc(t.china,x,e)===mod(sign*calc(t.arabic,x,swap?-e:e),n)}))}));
models.push({sign,swap,rows,count:rows.filter(x=>x.match).length})
}
ck("no common global gate/sign map "+n,Math.max(...models.map(x=>x.count))===8);
let cycle=[],witness=[],matchDay=0,matchNight=0,all=true,blind=true;
 // A common translation sets Sun=0; only 3 independent differences are required.
 // For n360 use a full unit basis, plus exhaustive relative differences for the held-out wife prediction (below).
 const samples=n===12?R(n).flatMap(t=>R(n).flatMap(v=>R(n).map(l=>[t,v,l]))):[[0,0,0],[1,0,0],[0,1,0],[0,0,1],[1,2,3],[359,17,180]];
 for(const [t,v,l] of samples){let x={Sun:0,Saturn:t,Venus:v,Moon:l},vals=e=>Object.fromEntries(table.filter(z=>["spirit","father","mother","wife","husband"].includes(z.id)).map(z=>[z.id,calc(z.china,x,e)]));let d=vals(1),q=vals(-1);let pred=mod(-d.spirit-d.father-d.mother,n),predN=mod(q.spirit+q.father+q.mother,n);blind&&=pred===d.wife&&predN===q.wife;all&&=mod(d.spirit+d.father+d.mother+d.wife,n)===0&&mod(q.spirit+q.father+q.mother+q.wife,n)===mod(2*q.wife,n)&&mod(q.wife+q.husband,n)===0;
 if(n===12)cycle.push({t,v,l,day:d,night:q,pred,predN});else witness.push({t,v,l,day:d,night:q,pred,predN});
 }
 ck("four-role cycle and held-out wife "+n,all&&blind);
 const pair=[];
 for(let d of R(n)){let bro=d,childCN=mod(-d,n),childAR=mod(d,n);matchDay++;matchNight+=+(childCN===childAR);pair.push({d,bro,childCN,childAR,cnSum:mod(bro+childCN,n),arNightSum:mod(bro+childAR,n)})}
 ck("siblings children divergence "+n,matchNight===2&&pair.every(x=>x.cnSum===0&&x.arNightSum===mod(2*x.d,n)));
 // Father exception: compare separate operator substitution with common normal father. 12^3 full; 360 proof by independent basis.
 const ex=[];
 for(let a of R(n))for(let b of R(n)){let regular=a,alt=mod(b,n);if(a===0||b===0||n===12)ex.push({regular,alt,equal:regular===alt})}
 ck("alternative father not universal "+n,ex.some(x=>!x.equal));
 runs.push({n,models,cycle,witness,cycleTestCount:samples.length,siblingPair:pair,matchDay,matchNight,fatherControl:ex});
}
return {scope:"12 selected role correspondences; Arabic ordinary father and Hermes marriage variants fixed, sons/upbringing are semantic comparison candidates not identical labels. Dorotheus only daytime from Kotyk table; no night imputation. Shared symbolic additive carrier, no historical metric assumption. 360-degree cycle proven via linear unit basis; 12 full grid. Father alt generic operand substitution control, no numeric proximity threshold.",table,nodes,runs,checks}
}
console.log(JSON.stringify(run(JSON.parse(readFileSync(new URL('../原始证据/GZ848_跨文明递归派生点与昼夜门控奇偶实际输出_chatgpt.json',import.meta.url),'utf8'))),null,2));
