// P481K2-A/B/C: exact aggregate feasibility and attainability of separate L1 lower bounds.
function audit(source){
let c=source.replace(/console\.log\(JSON\.stringify\(run\(\),null,2\)\);\s*$/,"return run();").replace("return {fields,keys,counts:","return {seq,cases,baseRows:base,allRows,branches,newCommon,pairs,metrics,sun,C,wrap,bounds,fields,keys,counts:").replace("day=daily(mu,e.k,D,Math.round(e.t*760))","day=false").replace("relaxed=dailyRelax(mu,e.k,D,Math.round(e.t*760))","relaxed=false").replace("||baseStat.day!==1228||baseStat.relaxed!==1228","");
let z=new Function(c)(),{seq,cases,baseRows,allRows,branches}=z;
if(z.counts.truth!==186||z.counts.newPairs!==744||z.newCommon.filter(Boolean).length!==1492)throw Error("frozen");
const sum=a=>a.reduce((p,q)=>p+q,0),k=360/z.C,C=2.5,tol=1e-6,clamp=(x,l,h)=>Math.max(l,Math.min(h,x));
// All groups are same-sign. x = parallel stage duration (zero dummy if absent).
// Free stages: D_i in [l,h], W_i in [a,b], W_i<=C*D_i.
// Max aggregate W at fixed total D is min(sum b_eff, sum c0 + C*(D-sum l_eff)).
function group(r,e,g,T,W,sg,lock,mono){
 let oldD=sum(g.map(j=>r.D[j])),oldW=sum(g.map(j=>sg*r.V[j])),p=g.includes(e.p)?e.p:-1;
 let slope=p<0?0:sg*r.V[p]/r.D[p],lo=0,hi=Infinity,free=[];
 if(p>=0&&(!(slope>0)||slope>C+tol))return null;
 for(let j of g){
  let d=r.D[j],w=sg*r.V[j],dl=1,dh=Infinity,wl=1,wh=Infinity;
  if(lock==="prefix"||(lock==="fixedP"&&j===p)){dl=dh=d;wl=wh=w;}
  if(mono){
   if(T-oldD>tol)dl=Math.max(dl,d);else if(T-oldD< -tol)dh=Math.min(dh,d);else{dl=Math.max(dl,d);dh=Math.min(dh,d);}
   if(W-oldW>tol)wl=Math.max(wl,w);else if(W-oldW< -tol)wh=Math.min(wh,w);else{wl=Math.max(wl,w);wh=Math.min(wh,w);}
  }
  if(j===p){lo=Math.max(lo,dl,wl/slope);hi=Math.min(hi,dh,wh/slope);}
  else{dl=Math.max(dl,wl/C);wh=Math.min(wh,C*dh);if(dl>dh+tol||wl>wh+tol)return null;free.push({j,dl,dh,wl,wh,c0:Math.min(wh,C*dl)});}
 }
 if(p<0)hi=0;
 const L=sum(free.map(x=>x.dl)),H=sum(free.map(x=>x.dh)),A=sum(free.map(x=>x.wl)),B=sum(free.map(x=>x.wh)),B0=sum(free.map(x=>x.c0));
 // T-x in [L,H]; W-slope*x in [A,B]; W-slope*x <= B0+C*(T-x-L).
 lo=Math.max(lo,T-H);hi=Math.min(hi,T-L);
 function le(a,b){if(Math.abs(a)<1e-12){if(b< -tol)lo=Infinity;}else if(a>0)hi=Math.min(hi,b/a);else lo=Math.max(lo,b/a);}
 le(slope,W-A);le(-slope,B-W);le(C-slope,B0+C*(T-L)-W);
 if(lo>hi+tol||!Number.isFinite(lo))return null;
 let x=clamp(p>=0?r.D[p]:0,lo,Math.max(lo,hi)),d=free.map(o=>o.dl),rem=T-x-L;
 // Allocate capacity-producing duration first, then any remaining duration.
 for(let j=0;j<free.length;j++){let o=free[j],a=Math.max(0,Math.min(o.dh,o.wh/C)-d[j]),v=Math.min(Math.max(0,rem),a);d[j]+=v;rem-=v;}
 for(let j=0;j<free.length;j++){let v=Math.min(Math.max(0,rem),free[j].dh-d[j]);d[j]+=v;rem-=v;}
 let w=free.map(o=>o.wl),rW=W-slope*x-A;
 for(let j=0;j<free.length;j++){let v=Math.min(Math.max(0,rW),Math.max(0,Math.min(free[j].wh,C*d[j])-w[j]));w[j]+=v;rW-=v;}
 if(Math.abs(rem)>1e-4||Math.abs(rW)>1e-4)throw Error("capacity witness "+JSON.stringify({g,T,W,lo,hi,rem,rW}));
 let ans=free.map((o,j)=>({j:o.j,d:d[j],v:sg*w[j]}));if(p>=0)ans.push({j:p,d:x,v:sg*slope*x});
 if(ans.some(o=>o.d<1-tol||sg*o.v<1-tol||Math.abs(o.v)>C*o.d+tol)||Math.abs(sum(ans.map(o=>o.d))-T)>1e-4||Math.abs(sum(ans.map(o=>sg*o.v))-W)>1e-4)throw Error("witness");
 return ans;
}
function solve(r,e,T,V,policy,mono){
 let pre=Array.from({length:e.s},(_,j)=>j),post=Array.from({length:5-e.s},(_,j)=>j+e.s+1),Dpre=sum(pre.map(j=>r.D[j])),Vpre=sum(pre.map(j=>r.V[j])),Dpost=T-Dpre-r.D[e.s],Vpost=V-Vpre;
 let sg=e.ty?-1:1;
 let a=group(r,e,pre,Dpre,sg*Vpre,sg,policy==="prefixFixed"?"prefix":policy==="fixedP"?"fixedP":"rate",mono);
 let b=group(r,e,post,Dpost,-sg*Vpost,-sg,policy==="rate"?"rate":"fixedP",mono);
 if(!a||!b)return null;
 let D=r.D.slice(),v=r.V.slice();for(let o of [...a,...b]){D[o.j]=o.d;v[o.j]=o.v;}
 let dr=sum(D.map((x,j)=>Math.abs(x-r.D[j]))),vr=sum(v.map((x,j)=>Math.abs(x-r.V[j])));
 let dl=Math.abs(T-sum(r.D)),vl=Math.abs(V-sum(r.V));
 if(mono&&(Math.abs(dr-dl)>1e-4||Math.abs(vr-vl)>1e-4))throw Error("L1");
 let p=e.p,pr=Math.abs(v[p]/D[p]-r.V[p]/r.D[p]),td=Math.abs(sum(D)-T),vd=Math.abs(sum(v)-V),sa=Math.abs(sum(D.slice(0,e.s))-Dpre),sv=Math.abs(sum(v.slice(0,e.s))-Vpre);
 if(Math.max(td,vd,sa,sv)>1e-4||pr>1e-8)throw Error("anchor");
 let bounds=z.bounds(v.map((x,j)=>D[j]===0?0:x/D[j]),e.k),cont=bounds.L.every((l,j)=>Math.max(l,-C)<=Math.min(bounds.H[j],C)+1e-10);
 return {dr,vr,dl,vl,td,vd,sa,sv,pr,cont,parallelChange:Math.abs(D[p]-r.D[p]),D,V:v};
}
const out={};
for(let policy of ["prefixFixed","fixedP","rate"]){
 let common=cases.map(()=>true),commonLB=cases.map(()=>true),commonCont=cases.map(()=>true),stats=[];
 for(let rows of [baseRows,...allRows]){
 let q={valid:0,lowerBound:0,contWitness:0,lowerBoundCont:0,dr:0,vr:0,dl:0,vl:0,extraD:0,extraV:0,parallelChange:0,td:0,vd:0,sa:0,sv:0,pr:0,side:[0,0],sideLB:[0,0],failed:[]};
 for(let i=0;i<cases.length;i++){
  let e=seq[cases[i].i],next=seq[cases[i].i+1],r=rows[i],T=(next.t-e.t)*760,V=sum(r.V)-z.wrap(z.sun(e.t)+sum(r.V)*k/760-z.sun(next.t))*760/k;
  let w=solve(r,e,T,V,policy,false),m=w?solve(r,e,T,V,policy,true):null;
  common[i]&&=!!w;commonLB[i]&&=!!m;let best=m||w;commonCont[i]&&=!!best&&best.cont;
  if(!w)continue;q.valid++;q.side[e.ty]++;if(m){q.lowerBound++;q.sideLB[e.ty]++;q.lowerBoundCont+=+m.cont;}
  q.contWitness+=+best.cont;
  if(!m&&q.failed.length<5)q.failed.push({i,case:cases[i],D:r.D,V:r.V,T,targetV:V,extraD:(w.dr-w.dl)/760,extraV:(w.vr-w.vl)/760});
  for(let key of ["dr","vr","dl","vl","parallelChange"])q[key]+=best[key]/760;
  q.extraD+=(best.dr-best.dl)/760;q.extraV+=(best.vr-best.vl)/760;
  for(let key of ["td","vd","sa","sv"])q[key]=Math.max(q[key],best[key]/760);q.pr=Math.max(q.pr,best.pr);
 }
 for(let key of ["dr","vr","dl","vl","extraD","extraV","parallelChange"])q[key]=q.valid?q[key]/q.valid:null;stats.push(q);
 }
 let ps=z.pairs.filter(p=>common[p.j]&&common[p.k]),lbs=z.pairs.filter(p=>commonLB[p.j]&&commonLB[p.k]),cs=z.pairs.filter(p=>commonCont[p.j]&&commonCont[p.k]);
 out[policy]={base:stats[0],common:common.filter(Boolean).length,commonLB:commonLB.filter(Boolean).length,commonCont:commonCont.filter(Boolean).length,pairs:ps.length,pairsLB:lbs.length,pairsCont:cs.length,unique:new Set(ps.map(p=>p.lo+"/"+p.i)).size,uniqueLB:new Set(lbs.map(p=>p.lo+"/"+p.i)).size,side:[0,1].map(t=>cases.filter((c,i)=>common[i]&&seq[c.i].ty===t).length),branchRange:Object.fromEntries(Object.keys(stats[0]).filter(key=>typeof stats[0][key]==="number").map(key=>{let a=stats.slice(1).map(q=>q[key]).filter(Number.isFinite);return [key,[Math.min(...a),Math.max(...a)]]})),branchStats:stats.slice(1)};
}
return {counts:z.counts,cap:C,k,out,labels:branches.map(b=>b.label)};
}

console.log(JSON.stringify(audit(require('fs').readFileSync(process.argv[2],'utf8')),null,2));
