// P481K1: conditional continuous day/arc allocation, not a historical reconstruction.
function audit(source){
let c=source.replace(/console\.log\(JSON\.stringify\(run\(\),null,2\)\);\s*$/,"return run();").replace("return {fields,keys,counts:","return {seq,cases,baseRows:base,allRows,branches,newCommon,pairs,metrics,sun,C,wrap,bounds,fields,keys,counts:").replace("day=daily(mu,e.k,D,Math.round(e.t*760))","day=false").replace("relaxed=dailyRelax(mu,e.k,D,Math.round(e.t*760))","relaxed=false").replace("||baseStat.day!==1228||baseStat.relaxed!==1228","");
let z=new Function(c)(),{seq,cases,baseRows,allRows,branches}=z;
if(z.counts.truth!==186||z.counts.newPairs!==744||z.newCommon.filter(Boolean).length!==1492)throw Error("frozen");
let sum=a=>a.reduce((p,q)=>p+q,0),k=360/z.C,cap=2.5,tol=1e-6,clamp=(x,l,h)=>Math.max(l,Math.min(h,x));
// All units ticks. Positive minimum duration/absolute arc one tick, but fractional ticks allowed.
function distribute(x,lo,hi,target){
 let a=x.map((v,i)=>clamp(v,lo[i],hi[i])),d=target-sum(a);
 if(d>tol){for(let i=0;i<a.length;i++){let t=Math.min(d,hi[i]-a[i]);a[i]+=t;d-=t;}}
 else if(d< -tol){for(let i=0;i<a.length;i++){let t=Math.min(-d,a[i]-lo[i]);a[i]-=t;d+=t;}}
 return Math.abs(d)<=tol?a:null;
}
function solve(r,e,T,A,policy){
 let D=r.D.slice(),V=r.V.slice(),sign=j=>j===(e.ty?0:5)?-1:1;
 const free=[0,1,2,3,4,5].filter(j=>j!==e.s&&j!==e.p&&(policy==="all"||policy==="prefix"&&j>e.s||policy==="last"&&j===5));
 const fixed=[0,1,2,3,4,5].filter(j=>!free.includes(j));
 if(fixed.some(j=>j===e.s?D[j]<0||V[j]!==0:D[j]<1||sign(j)*V[j]<1||Math.abs(V[j])>cap*D[j]+tol))return null;
 let t=T-sum(fixed.map(j=>D[j])),a=A-sum(fixed.map(j=>V[j]));
 let p=free.filter(j=>sign(j)===1),n=free.filter(j=>sign(j)===-1);
 let low=Math.max(p.length,(a+n.length)/cap),high=Math.min(t-n.length,t+(a-p.length)/cap);
 if(!p.length){low=Math.max(low,0);high=Math.min(high,0);}
 if(!n.length){low=Math.max(low,t);high=Math.min(high,t);}
 if(low>high+tol)return null;
 let pt=clamp(sum(p.map(j=>D[j])),low,high);
 for(let [g,v] of [[p,pt],[n,t-pt]]){let dd=distribute(g.map(j=>D[j]),g.map(()=>1),g.map(()=>Infinity),v);if(!dd)return null;g.forEach((j,i)=>D[j]=dd[i]);}
 let vv=distribute(free.map(j=>V[j]),free.map(j=>sign(j)===1?1:-cap*D[j]),free.map(j=>sign(j)===1?cap*D[j]:-1),a);
 if(!vv)return null;free.forEach((j,i)=>V[j]=vv[i]);
 let td=Math.abs(sum(D)-T),ad=Math.abs(sum(V)-A);
 if(td>1e-4||ad>1e-4||D.some((d,j)=>j!==e.s&&(d<1-tol||sign(j)*V[j]<1-tol||Math.abs(V[j])>cap*d+tol)))throw Error("witness");
 let b=z.bounds(V.map((v,j)=>D[j]===0?0:v/D[j]),e.k);
 let cont=b.L.every((l,j)=>Math.max(l,-cap)<=Math.min(b.H[j],cap)+1e-10);
 let shift=sum(D.slice(0,e.s))-sum(r.D.slice(0,e.s)),ashift=sum(V.slice(0,e.s))-sum(r.V.slice(0,e.s));
 return {D,V,cont,td,ad,shift,ashift,dc:sum(D.map((v,j)=>Math.abs(v-r.D[j]))),vc:sum(V.map((v,j)=>Math.abs(v-r.V[j])))};
}
const out={};
for(let policy of ["last","prefix","all"]){
 let common=cases.map(()=>true),cc=cases.map(()=>true),stats=[];
 for(let rows of [baseRows,...allRows]){
 let q={valid:0,cont:0,dc:0,vc:0,dlb:0,vlb:0,td:0,ad:0,shift:0,ashift:0,signFailure:0},arr=[];
 for(let i=0;i<cases.length;i++){
 let e=seq[cases[i].i],next=seq[cases[i].i+1],r=rows[i],T=(next.t-e.t)*760,A=sum(r.V)-z.wrap(z.sun(e.t)+sum(r.V)*k/760-z.sun(next.t))*760/k;
 let w=solve(r,e,T,A,policy);common[i]&&=!!w;cc[i]&&=!!w&&w.cont;
 if(!w)continue;q.valid++;q.cont+=+w.cont;q.dc+=w.dc/760;q.vc+=w.vc/760;q.dlb+=Math.abs(T-sum(r.D))/760;q.vlb+=Math.abs(A-sum(r.V))/760;q.td=Math.max(q.td,w.td/760);q.ad=Math.max(q.ad,w.ad/760);q.shift+=Math.abs(w.shift)/760;q.ashift+=Math.abs(w.ashift)/760;
 }
 for(let key of ["dc","vc","dlb","vlb","shift","ashift"])q[key]=q.valid?q[key]/q.valid:null;
 stats.push(q);
 }
 let ps=z.pairs.filter(p=>common[p.j]&&common[p.k]),cs=z.pairs.filter(p=>cc[p.j]&&cc[p.k]);
 out[policy]={base:stats[0],common:common.filter(Boolean).length,commonCont:cc.filter(Boolean).length,pairs:ps.length,pairsCont:cs.length,unique:new Set(ps.map(p=>p.lo+"/"+p.i)).size,uniqueCont:new Set(cs.map(p=>p.lo+"/"+p.i)).size,branchRange:Object.fromEntries(Object.keys(stats[0]).map(key=>{let a=stats.slice(1).map(q=>q[key]).filter(Number.isFinite);return [key,a.length?[Math.min(...a),Math.max(...a)]:null]})),branchStats:stats.slice(1)};
}
return {counts:z.counts,k,cap,minTick:1,policies:["last","prefix","all"],out,labels:branches.map(b=>b.label)};
}

console.log(JSON.stringify(audit(require('fs').readFileSync(process.argv[2],'utf8')),null,2));
