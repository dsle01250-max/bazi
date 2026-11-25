// Frozen P479B1 blob d4ae605b4f345152b7f598c1698abed303e5b8db; actual V8, standalone CLI NOT_RUN. Daily flags bypassed.
function invariantAudit(source){
let code=source.replace(/console\.log\(JSON\.stringify\(run\(\),null,2\)\);\s*$/,"return run();").replace("return {fields,keys,counts:","return {seq,cases,baseRows:base,allRows,branches,pairs,metrics,oldCommon,newCommon,fields,keys,counts:").replace("day=daily(mu,e.k,D,Math.round(e.t*760))","day=false").replace("day=daily(mu,e.k,D,Math.round(e.t*760)),relaxed=dailyRelax(mu,e.k,D,Math.round(e.t*760))","day=false,relaxed=false").replace("relaxed=dailyRelax(mu,e.k,D,Math.round(e.t*760))","relaxed=false").replace("||baseStat.day!==1228||baseStat.relaxed!==1228","");
let needle="ns[i].ov[0]+=f;ns[j].od[5]+=f;";
if(!code.includes(needle))throw Error("source");
let r=new Function(code)(),q=new Function(code.replace(needle,needle+"\nif(e.ty===1&&prev.ty===0){let ff=sg*(sol(e.t)-sol(e.t+sum(e.D.slice(0,e.s)))),df=ff-f;ns[i].sv[0]+=df;ns[j].sd[5]+=df;ns[i].ov[0]+=df;ns[j].od[5]+=df;}"))();
const k=360/(4441519/12160),sum=a=>a.reduce((x,y)=>x+y,0),mae=a=>sum(a.map(Math.abs))/a.length;
const branches=r.branches.map((b,i)=>[b.label,i]).filter(([b])=>b.startsWith("oldSparse/"));
if(branches.length!==96)throw Error("old branch count");
function event(rows,p){let l=rows[p.j],rr=rows[p.k];return [(l.D[5]+rr.D[0])/760,-(l.V[5]+rr.V[0])/760*k];}
let output=[];
for(let lo of [724,820]){
let ps=r.pairs.filter(p=>p.lo===lo&&p.mode==="raw"&&p.new);let id=branches[0][1],e=ps.map(p=>{let a=event(r.allRows[id],p),b=event(q.allRows[id],p),t=p.r-p.l,v=p.arc;return [p.i,a[0]-t,a[1]-v,b[0]-t,b[1]-v,(b[0]-a[0])+(b[1]-a[1])/k];});
let maxSpread=0;
for(let [,j] of branches)for(let p of ps){let a=event(r.allRows[j],p),b=event(r.allRows[id],p),c=event(q.allRows[j],p),d=event(q.allRows[id],p);maxSpread=Math.max(maxSpread,...a.map((v,i)=>Math.abs(v-b[i])),...c.map((v,i)=>Math.abs(v-d[i])));}
let both=e.filter(a=>Math.abs(a[3])<Math.abs(a[1])-1e-10&&Math.abs(a[4])<Math.abs(a[2])-1e-10).length;
output.push({lo,n:e.length,k,maxSpread,maxInvariantDrift:Math.max(...e.map(a=>Math.abs(a[5]))),oppositeResidualSigns:e.filter(a=>a[1]*a[2]<0).length,sameResidualSigns:e.filter(a=>a[1]*a[2]>0).length,zeroResidual:e.filter(a=>a[1]*a[2]===0).length,bothImprovedActual:both,timeMAE0:mae(e.map(a=>a[1])),arcMAE0:mae(e.map(a=>a[2])),timeMAE1:mae(e.map(a=>a[3])),arcMAE1:mae(e.map(a=>a[4])),jointL1Before:mae(e.map(a=>Math.abs(a[1])+Math.abs(a[2])/k)),jointL1After:mae(e.map(a=>Math.abs(a[3])+Math.abs(a[4])/k)),unrestrictedLowerBound:mae(e.map(a=>a[1]+a[2]/k)),rows:e});
}
return {fields:["eventIndex","timeError0Days","arcError0Deg","timeError1Days","arcError1Deg","invariantDriftDays"],output};
}
console.log(JSON.stringify(invariantAudit(require('fs').readFileSync(process.argv[2],'utf8')),null,2));
