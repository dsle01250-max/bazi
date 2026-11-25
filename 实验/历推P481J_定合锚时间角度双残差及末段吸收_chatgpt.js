// P481J V8 core executed; frozen d4ae605b4f345152b7f598c1698abed303e5b8db; CLI NOT_RUN; daily flags bypassed.
function audit(source){
let c=source.replace(/console\.log\(JSON\.stringify\(run\(\),null,2\)\);\s*$/,"return run();").replace("return {fields,keys,counts:","return {seq,cases,baseRows:base,allRows,branches,newCommon,pairs,metrics,sun,C,wrap,fields,keys,counts:").replace("day=daily(mu,e.k,D,Math.round(e.t*760))","day=false").replace("relaxed=dailyRelax(mu,e.k,D,Math.round(e.t*760))","relaxed=false").replace("||baseStat.day!==1228||baseStat.relaxed!==1228","");
let z=new Function(c)(),{seq,cases,baseRows,allRows,branches}=z;
if(z.counts.truth!==186||z.counts.newPairs!==744||z.newCommon.filter(Boolean).length!==1492)throw Error("frozen");
let k=360/z.C,sum=a=>a.reduce((p,q)=>p+q,0),mean=a=>a.length?sum(a)/a.length:null,range=a=>[Math.min(...a),Math.max(...a)],tol=1e-10;
let out={};
for(let mode of ["reset","D5","V5","DV5","DV5tick"]){
function edit(row,c){let e=seq[c.i],next=seq[c.i+1],D=row.D.slice(),V=row.V.slice(),dt=(next.t-e.t)*760-sum(D),dv=-z.wrap(z.sun(e.t)+sum(V)*k/760-z.sun(next.t))*760/k;
if(mode==="D5"||mode.startsWith("DV"))D[5]+=mode==="DV5tick"?Math.round(dt):dt;
if(mode==="V5"||mode.startsWith("DV"))V[5]+=mode==="DV5tick"?Math.round(dv):dv;
let valid=D[5]>0&&(e.ty?V[5]>0:V[5]<0),cap=valid&&Math.abs(V[5]/D[5])<=2.5+tol;
return {...row,D,V,valid,cap,dt:dt/760,dv:dv/760,timeResidual:next.t-e.t-sum(D)/760,arcResidual:z.wrap(z.sun(e.t)+sum(V)*k/760-z.sun(next.t))};}
let mm=[baseRows,...allRows].map(rows=>rows.map((r,i)=>edit(r,cases[i])));
let common=z.newCommon.map((v,i)=>v&&mm.every(a=>a[i].valid)),commonCap=z.newCommon.map((v,i)=>v&&mm.every(a=>a[i].cap));
let ps=z.pairs.filter(p=>common[p.j]&&common[p.k]),pc=z.pairs.filter(p=>commonCap[p.j]&&commonCap[p.k]);
function stat(a,ix){let v=ix.map(i=>a[i]),ok=v.filter(r=>r.valid);return {n:v.length,valid:ok.length,cap:v.filter(r=>r.cap).length,gapPositive:v.filter(r=>r.dt>tol).length,gapNegative:v.filter(r=>r.dt<-tol).length,dtMAE:mean(v.map(r=>Math.abs(r.dt))),dvMAE:mean(v.map(r=>Math.abs(r.dv))),timeMAE:mean(ok.map(r=>Math.abs(r.timeResidual))),arcMAE:mean(ok.map(r=>Math.abs(r.arcResidual))),timeMax:ok.length?Math.max(...ok.map(r=>Math.abs(r.timeResidual))):null,arcMax:ok.length?Math.max(...ok.map(r=>Math.abs(r.arcResidual))):null};}
let groups=[];
for(let lo of [724,820])for(let alloc of ["raw","F","R","P"]){
let pp=ps.filter(p=>p.lo===lo&&p.mode===alloc),orig=z.metrics(baseRows,pp).slice(1,6),b=z.metrics(mm[0],pp).slice(1,6),scores=mm.slice(1).map(a=>z.metrics(a,pp).slice(1,6)),prev=allRows.map(a=>z.metrics(a,pp).slice(1,6)),ix=cases.map((c,i)=>c.lo===lo&&c.mode===alloc&&z.newCommon[i]?i:-1).filter(i=>i>=0);
groups.push({lo,alloc,n:pp.length,originalL:orig,L:b,range:b.map((_,j)=>pp.length?range(scores.map(a=>a[j])):null),winsOriginal:pp.length?b.map((_,j)=>scores.filter((a,i)=>a[j]<prev[i][j]-tol).length):[],winsL:pp.length?b.map((_,j)=>scores.filter(a=>a[j]<b[j]-tol).length):[],baseBySide:[0,1].map(ty=>stat(mm[0],ix.filter(i=>seq[cases[i].i].ty===ty)))});
}
out[mode]={half:common.filter(Boolean).length,halfCap:commonCap.filter(Boolean).length,pairs:ps.length,pairsCap:pc.length,unique:new Set(ps.map(p=>p.lo+"/"+p.i)).size,uniqueCap:new Set(pc.map(p=>p.lo+"/"+p.i)).size,base:stat(mm[0],cases.map((_,i)=>i)),branchValid:range(mm.slice(1).map(a=>a.filter(r=>r.valid).length)),branchCap:range(mm.slice(1).map(a=>a.filter(r=>r.cap).length)),groups};
}
return {counts:z.counts,k,out,labels:branches.map(b=>b.label)};
}
console.log(JSON.stringify(audit(require('fs').readFileSync(process.argv[2],'utf8')),null,2));
