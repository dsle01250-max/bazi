// GZ883 independent conditional experiment, run from repository root: node 实验/GZ883_午丑申递生跨边克与墓位依赖反证_chatgpt.mjs
import fs from 'node:fs';
const paths={
  "a": "原始证据/GZ878_三传双向递生递克与四绝合局遁干分层实际输出_chatgpt.json",
  "b": "原始证据/GZ880_天地盘双空与合局局部存留及填实地址反证实际输出_chatgpt.json",
  "c": "原始证据/GZ877_日干墓五行墓角色分层与三传合局覆盖反证实际输出_chatgpt.json"
};
const [a,b,c]=Object.values(paths).map(p=>JSON.parse(fs.readFileSync(p,'utf8')));
function run(a,b,c){
 const checks=[];function ok(x,s){if(!x)throw Error(s);checks.push(s)}
 const el="木火土金水",roles=["兄弟","子息","财","鬼","父母"],rel=(x,y)=>(el.indexOf(y)-el.indexOf(x)+5)%5;
 const old=a.abs.filter(x=>x.t==="午丑申"); const oldByStem=new Map(old.map(x=>[x.s,x]));
 const expected=["乙亥","乙酉","乙未","乙巳","乙卯","丙辰","丁亥","己亥","庚辰","辛亥","壬子","壬寅","壬辰","壬午","壬申","壬戌"];
 const all=b.rows.filter(x=>x.trans==="午丑申");
 const metal=c.rows.find(x=>x.s==="庚");const ji=c.rows.find(x=>x.s==="己");
 const rows=all.map(x=>{const s=x.day[0],e=oldByStem.get(s).day,ps=x.ps;const role=roles[rel(e,"金")];return {day:x.day,k:x.k,kind:x.kind,sourceListed:expected.includes(x.day),role,dayBirth:c.rows.find(y=>y.s===s).dayB==="申",phaseBirth:c.rows.find(y=>y.s===s).phaseB==="申",forwardGeneration:oldByStem.get(s).forwardGeneration,crossControl:rel(ps[0].e,ps[2].e)===2,midIsMetalTomb:ps[1].t===metal.phaseM,endSitsMetalTomb:ps[2].g===metal.phaseM,pattern:x.pattern,skyAll:ps.every(p=>!p.sky),bothAll:ps.every(p=>p.mask===0),endBoth:ps[2].mask===0,midBoth:ps[1].mask===0,firstBoth:ps[0].mask===0,strictCross:ps[0].mask===0&&ps[2].mask===0,strictTomb:ps[1].mask===0&&ps[2].mask===0};});
 const count=(xs,key)=>xs.filter(x=>x[key]).length, hist=(xs,key)=>xs.reduce((o,x)=>(o[x[key]]=(o[x[key]]||0)+1,o),{});
 const ren=rows.filter(x=>x.day[0]==="壬"),missing=expected.filter(d=>!rows.some(x=>x.day===d)),extra=rows.filter(x=>!x.sourceListed).map(x=>x.day),missingAtK=b.rows.filter(x=>missing.includes(x.day)&&x.k===7).map(x=>({day:x.day,trans:x.trans,kind:x.kind,pattern:x.pattern}));
 const totals={n:rows.length,sourceMatch:count(rows,"sourceListed"),patterns:hist(rows,"pattern"),roles:hist(rows,"role"),skyAll:count(rows,"skyAll"),bothAll:count(rows,"bothAll"),endBoth:count(rows,"endBoth"),strictCross:count(rows,"strictCross"),strictTomb:count(rows,"strictTomb"),ren:{n:ren.length,forward:count(ren,"forwardGeneration"),patterns:hist(ren,"pattern"),bothAll:count(ren,"bothAll"),skyAll:count(ren,"skyAll"),endBoth:count(ren,"endBoth"),strictCross:count(ren,"strictCross"),strictTomb:count(ren,"strictTomb")}};
 const roleRows=c.rows.map(x=>({stem:x.s,dayElement:x.e,metalRole:roles[rel(x.e,"金")],dayBirth:x.dayB,phaseBirth:x.phaseB}));
 ok(b.rows.length===720,"frozen 720 rows only");ok(old.length===10,"reuse ten stem forward chain records");ok(rows.length===16,"sixteen frozen 午丑申");ok(rows.every(x=>x.k===7),"same offset seven");ok(rows.every(x=>x.crossControl&&x.midIsMetalTomb&&x.endSitsMetalTomb),"three nominal predicates coexist");ok(rows.every(x=>x.midIsMetalTomb===x.endSitsMetalTomb),"middle and end ground same address in this sequence, not independent");ok(missing.join("")==="乙酉"&&extra.join("")==="甲辰","source roster and model mismatch retained");ok(ren.length===6&&ren.every(x=>x.forwardGeneration&&x.dayBirth&&x.phaseBirth),"all six Ren nominal chains and birth");ok(ji.dayB!==ji.phaseB&&ji.phaseB==="申","Ji birth branch distinguishes layers");ok(totals.ren.bothAll<totals.ren.forward,"void diagnostic differentiates nominal and active chain");ok(new Set(roleRows.map(x=>x.metalRole)).size===5,"fixed end metal gives all five roles across stems");
 return {scope:"conditional frozen source read; no regeneration or prediction",totals,rows,expected,missing,extra,missingAtK,roleRows,checks};
}
console.log(JSON.stringify(run(a,b,c),null,2));
