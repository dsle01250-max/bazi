// frozen d4ae605b4f345152b7f598c1698abed303e5b8db; actual V8 core; standalone CLI NOT_RUN; daily flags bypassed.
function audit(source){
const c=source.replace(/console\.log\(JSON\.stringify\(run\(\),null,2\)\);\s*$/,"return run();").replace("return {fields,keys,counts:","return {seq,ns,sol,cases,baseRows:base,allRows,branches,pairs,oldCommon,newCommon,fields,keys,counts:").replace("day=daily(mu,e.k,D,Math.round(e.t*760))","day=false").replace("relaxed=dailyRelax(mu,e.k,D,Math.round(e.t*760))","relaxed=false").replace("||baseStat.day!==1228||baseStat.relaxed!==1228","");
const z=new Function(c)(), {seq,ns,sol,cases,pairs,baseRows,allRows,branches}=z;
if(z.counts.truth!==186||z.counts.newPairs!==744||z.newCommon.filter(Boolean).length!==1492)throw Error("frozen");
const k=360/(4441519/12160),sum=a=>a.reduce((p,q)=>p+q,0),mean=a=>sum(a)/a.length,range=a=>[Math.min(...a),Math.max(...a)];
const A=[0,-2353,-4198,-5588,-6564,-7152,-7366,-7152,-6564,-5588,-4198,-2353,0,2353,4198,5588,6564,7152,7366,7152,6564,5588,4198,2353,0].map(v=>v/3040),Y=1110343/3040;
const maxSlope=Math.max(...A.slice(1).map((v,i)=>Math.abs((v-A[i])/(Y/24+v-A[i])))),maxDelta=Math.max(...A)-Math.min(...A);
function rank2(a,b){return a[0]*b[1]-a[1]*b[0];}
const matrix={old:[[1,0],[-1,0]],new:[[1,0],[-1,1]],detNew:rank2([1,0],[-1,1]),oldRank:1,newRank:2}; // output T, A/k
function event(rows,p){let l=rows[p.j],r=rows[p.k];return [(l.D[5]+r.D[0])/760,-(l.V[5]+r.V[0])/760*k];}
const ni=branches.map((b,i)=>[b.label,i]).filter(([n])=>n.startsWith("newDual/")).map(v=>v[1]);
if(ni.length!==96)throw Error("new branch count");
let solar=[];
for(let lo of [724,820]){
let ps=pairs.filter(p=>p.lo===lo&&p.mode==="raw"&&p.new);let rows=ps.map(p=>{
let e=seq[p.i],pre=seq[p.i-1],sg=-1,fp=e.t+sum(e.D.slice(0,e.f)),gp=pre.t+sum(pre.D.slice(0,pre.f)),gr=pre.t+sum(pre.D.slice(0,5));
let f=sg*(sol(e.t)-sol(fp)),g=sg*(sol(gp)-sol(gr));
let [T,A]=event(allRows[ni[0]],p),x=T-(p.r-p.l),y=A-p.arc;
let df=-x,dg=-x-y/k,fs=f+df,gs=g+dg;
let capF=Math.min(maxDelta,maxSlope*Math.abs(fp-e.t)),capG=Math.min(maxDelta,maxSlope*Math.abs(gr-gp));
let spread=Math.max(...ni.map(j=>{let v=event(allRows[j],p);return Math.max(Math.abs(v[0]-T),Math.abs(v[1]-A));}));
return {i:p.i,f,g,x,y,df,dg,fs,gs,capF,capG,spread};
});
const f=rows.map(r=>r.f),g=rows.map(r=>r.g),mf=mean(f),mg=mean(g),vf=mean(f.map(v=>(v-mf)**2)),vg=mean(g.map(v=>(v-mg)**2)),cov=mean(rows.map(r=>(r.f-mf)*(r.g-mg)));
const out=(r,capf,capg)=>Math.abs(r.fs)>capf+2/760||Math.abs(r.gs)>capg+2/760;
solar.push({lo,n:rows.length,f:range(f),g:range(g),corr:cov/Math.sqrt(vf*vg),covDet:vf*vg-cov*cov,maxSpread:Math.max(...rows.map(r=>r.spread)),timeMAE:mean(rows.map(r=>Math.abs(r.x))),arcMAE:mean(rows.map(r=>Math.abs(r.y))),outsideGlobal:rows.filter(r=>out(r,maxDelta,maxDelta)).length,outsideLocal:rows.filter(r=>out(r,r.capF,r.capG)).length,outsideF:rows.filter(r=>Math.abs(r.fs)>r.capF+2/760).length,outsideG:rows.filter(r=>Math.abs(r.gs)>r.capG+2/760).length,requiredF:range(rows.map(r=>r.fs)),requiredG:range(rows.map(r=>r.gs)),rows});
}
// Exact local necessary condition for continuous affine rate through flat->slow->stay (or reversed).
// All durations/arcs already integers in 1/760 units. Zero stay retained as zero-speed point.
function check(row,c){
let e=seq[c.i],p=e.p,l=e.l;
let a=2n*BigInt(row.V[l])*BigInt(row.D[p])-BigInt(row.V[p])*BigInt(row.D[l]);
let residual=Number(a)/(2*row.D[p]*760);
return {ok:a===0n,residual};
}
const groups=[];
for(let lo of [724,820])for(let mode of ["raw","F","R","P"]){
let ix=cases.map((c,i)=>c.lo===lo&&c.mode===mode&&z.newCommon[i]?i:-1).filter(i=>i>=0);
function stat(rows){let a=ix.map(i=>check(rows[i],cases[i]));return {n:a.length,exact:a.filter(v=>v.ok).length,mae:mean(a.map(v=>Math.abs(v.residual))),max:Math.max(...a.map(v=>Math.abs(v.residual)))};}
let b=stat(baseRows),v=allRows.map(stat);
groups.push({lo,mode,base:b,exactRange:range(v.map(x=>x.exact)),maeRange:range(v.map(x=>x.mae)),maxRange:range(v.map(x=>x.max)),branches:v});
}
return {sourceCounts:z.counts,k,maxSlope,maxDelta,matrix,solar,groups,labels:branches.map(b=>b.label)};
}
console.log(JSON.stringify(audit(require('fs').readFileSync(process.argv[2],'utf8')),null,2));
