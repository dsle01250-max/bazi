// IR088: conditional common rule subset; no fortune prediction or dated historical chart.
const B="子丑寅卯辰巳午未申酉戌亥",S="甲乙丙丁戊己庚辛壬癸",P=[2,4,5,7,5,7,8,10,11,1],E=[4,2,0,0,2,1,1,2,3,3,2,4],SE=[0,0,1,1,2,2,3,3,4,4];
const mod=(x,m=12)=>(x%m+m)%m,T=(x,d)=>mod(x+d),ke=(a,b)=>mod(b-a,5)===2,uniq=a=>[...new Set(a)];
function chart(n,d,policy){
 let s=n%10,b=n%12,p=P[s],u=T(p,d),v=T(b,d);
 let q=[{pos:p,lo:S[s],le:SE[s],up:u},{pos:u,lo:B[u],le:E[u],up:T(u,d)},{pos:b,lo:B[b],le:E[b],up:v},{pos:v,lo:B[v],le:E[v],up:T(v,d)}];
 let base={day:S[s]+B[b],offset:d,lessons:q.map(x=>B[x.up]+"/"+x.lo),positions:q.map(x=>x.pos)};
 if(d===0||d===6)return {...base,mode:"special-blocked",tr:null};
 let low=q.filter(x=>ke(x.le,E[x.up])),high=q.filter(x=>ke(E[x.up],x.le)),c=low.length?low:high,kind=low.length?"下贼":"上克";
 if(!c.length){
  if(p===b)return {...base,mode:"八专待核",tr:null};
  let remote=uniq(q.slice(1).map(x=>x.up)).filter(x=>ke(E[x],SE[s]));kind="神遥克日";
  if(!remote.length){remote=uniq(q.slice(1).map(x=>x.up)).filter(x=>ke(SE[s],E[x]));kind="日遥克神";}
  if(!remote.length)return {...base,mode:"无克无遥待核",tr:null};
  const bi=remote.filter(x=>x%2===s%2); if(remote.length>1&&bi.length)remote=bi;
  if(remote.length!==1)return {...base,mode:"遥克并列待核",tr:null};
  let a=remote[0];return {...base,mode:kind,tr:[a,T(a,d),T(a,2*d)].map(x=>B[x]).join("")};
 }
 let a=uniq(c.map(x=>x.up)),stage=kind;
 if(a.length>1){let bi=a.filter(x=>x%2===s%2);if(bi.length){a=bi;stage+="比用";}}
 let scores=null;
 if(a.length>1){
  const cc=c.filter(x=>a.includes(x.up));
  // Only strictly intervening branches and lodged stems. This convention is a candidate,
  // consistent with the two counts in the Dingmao printed example; not inferred for all versions.
  scores=cc.map(x=>{let depth=0;for(let j=mod(x.pos+1);j!==x.up;j=mod(j+1)){
    const els=[E[j],...P.flatMap((p,i)=>p===j?[SE[i]]:[])];
    depth+=els.filter(e=>low.length?ke(e,E[x.up]):ke(E[x.up],e)).length;}
    return {up:x.up,from:x.pos,depth,rank:mod(x.pos,3)===2?2:mod(x.pos,3)===0?1:0};
  });
  let key=policy==="depth"?"depth":"rank",max=Math.max(...scores.map(x=>x[key]));a=uniq(scores.filter(x=>x[key]===max).map(x=>x.up));stage+="涉害"+policy;
 }
 if(a.length!==1)return {...base,mode:stage+"并列待核",scores,tr:null};
 let x=a[0];return {...base,mode:stage,scores,tr:[x,T(x,d),T(x,2*d)].map(x=>B[x]).join("")};
}
const find=day=>Array.from({length:60},(_,n)=>n).find(n=>S[n%10]+B[n%12]===day);
const examples=[["丁卯","亥","丑","亥酉未"],["庚子","申","戌","午辰寅"],["庚戌","申","辰","辰申子"],["甲午","午","辰","辰午申"],["乙卯","子","寅","亥酉未"]];
const cases=examples.map(([day,g,h,obs])=>({day,g,h,obs,depth:chart(find(day),mod(B.indexOf(g)-B.indexOf(h)),"depth"),rank:chart(find(day),mod(B.indexOf(g)-B.indexOf(h)),"rank")}));
const rows=Array.from({length:60},(_,n)=>Array.from({length:12},(_,d)=>({depth:chart(n,d,"depth"),rank:chart(n,d,"rank")}))).flat();
const complete=rows.filter(r=>r.depth.tr&&r.rank.tr),different=complete.filter(r=>r.depth.tr!==r.rank.tr);
const edges=[];for(let n=0;n<60;n++)for(let d=0;d<12;d++){let a=rows[n*12+d].depth,b=rows[n*12+mod(d+1)].depth;if(a.tr&&b.tr)edges.push({day:a.day,d,a:a.tr,b:b.tr,shift:a.tr.split("").map(c=>B[mod(B.indexOf(c)+1)]).join(""),modeA:a.mode,modeB:b.mode});}
const hist=policy=>Object.fromEntries([...new Set(rows.map(x=>x[policy].mode))].map(k=>[k,rows.filter(r=>r[policy].mode===k).length]));
const caseScore=policy=>({match:cases.filter(x=>x[policy].tr===x.obs).length,unresolved:cases.filter(x=>x[policy].tr===null).length,contrary:cases.filter(x=>x[policy].tr!==null&&x[policy].tr!==x.obs).length});
const result={scope:"conditional common rule subset; depth/rank candidates, unresolved cases retained; examples from one transmitted book, not dated historical charts",cases,caseScore:{depth:caseScore("depth"),rank:caseScore("rank")},summary:{total:rows.length,depthResolved:rows.filter(r=>r.depth.tr).length,rankResolved:rows.filter(r=>r.rank.tr).length,bothResolved:complete.length,policyDiff:different.length,edges:edges.length,sameInitial:edges.filter(e=>e.a[0]===e.b[0]).length,sameAll:edges.filter(e=>e.a===e.b).length,rigidShift:edges.filter(e=>e.shift===e.b).length,modeChange:edges.filter(e=>e.modeA!==e.modeB).length},hist:{depth:hist("depth"),rank:hist("rank")},different,edges,compactRows:rows.map(r=>[r.depth.day,r.depth.offset,r.depth.lessons,r.depth.mode,r.depth.tr,r.rank.mode,r.rank.tr])};
if(result.summary.total!==720||result.summary.policyDiff!==17||result.summary.sameAll!==0||result.summary.rigidShift!==0||result.caseScore.depth.match!==3||result.caseScore.rank.contrary!==2)throw Error("regression");
console.log(JSON.stringify(result));
