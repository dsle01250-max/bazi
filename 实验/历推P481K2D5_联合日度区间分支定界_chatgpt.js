// P481K2D5: rigorous-form interval relaxation, finite numerical search; no outward-rounded interval arithmetic.
function auditInterval(source,previous,d3,d4){
const core=previous.slice(0,previous.indexOf("const out={};"));
const box=d3.slice(d3.indexOf("const E=1e-9"),d3.indexOf("let global=cases.map"));
const joint=d4.slice(d4.indexOf("function jointNecessary("),d4.indexOf("const stats=[],global="));
const append=String.raw`
const gates=[.05,.10,.20,.50,1],budget=512,depthMax=30,guard=1e-5;
function relax(d,v,p,T,P,f,bl,bh,tl,th){
 let mlo=[(tl*(bl-E)+bl)/2,(bl+p)/2,p,p/2],mhi=[(th*(bh-E)+bh)/2,(bh+p)/2,p,p/2];
 let vl=v.map(x=>Math.max(1,x*(1-f))),vh=v.map(x=>x*(1+f)),l=d.map((x,i)=>Math.max(1,x*(1-f),vl[i]/mhi[i])),h=d.map((x,i)=>Math.min(x*(1+f),vh[i]/mlo[i]));
 if(l.some((x,i)=>x>h[i]+guard)||T<sum(l)-guard||T>sum(h)+guard)return false;
 // Exact two-sum relaxation with independent slopes within the interval.
 // min sum max(vlo,mlo*D), convex piecewise linear; max sum min(vhi,mhi*D), concave.
 function extreme(maximum){
  let base=0,segs=[];
  for(let i=0;i<4;i++){
   let len=Math.max(0,h[i]-l[i]),m=maximum?mhi[i]:mlo[i],a=maximum?vh[i]:vl[i],cross=clamp(a/m-l[i],0,len);
   base+=maximum?Math.min(a,m*l[i]):Math.max(a,m*l[i]);
   if(maximum){segs.push([m,cross],[0,len-cross]);}else{segs.push([0,cross],[m,len-cross]);}
  }
  segs.sort((a,b)=>maximum?b[0]-a[0]:a[0]-b[0]);let rem=Math.max(0,T-sum(l));
  for(let [m,len] of segs){let add=Math.min(rem,len);base+=add*m;rem-=add;}
  return base;
 }
 return P>=extreme(false)-guard&&P<=extreme(true)+guard;
}
function refine(d,v,p,T,P,f){
 let stack=[[p+E,C,0,1,0]],nodes=0,pruned=0,depth=0,unresolved=false;
 while(stack.length&&nodes<budget){
  let [bl,bh,tl,th,k]=stack.pop();nodes++;depth=Math.max(depth,k);
  if(!relax(d,v,p,T,P,f,bl,bh,tl,th)){pruned++;continue;}
  let b=(bl+bh)/2,t=(tl+th)/2,w=witnessAt(d,v,p,T,P,f,t*(b-E),b);
  if(w)return {state:"ok",nodes,pruned,depth,...w};
  if(k>=depthMax){unresolved=true;continue;}
  // Split dimension with larger possible mean-rate range.
  if((bh-bl)*(1+th)>=(th-tl)*(bh-E)){stack.push([b,bh,tl,th,k+1],[bl,b,tl,th,k+1]);}
  else stack.push([bl,bh,t,th,k+1],[bl,bh,tl,t,k+1]);
 }
 return {state:stack.length||unresolved?"unresolved":"infeasible",nodes,pruned,depth};
}
let global=cases.map(()=>true),hard=gates.map(()=>cases.map(()=>false)),common=gates.map(()=>cases.map(()=>true)),stats=[],failure100=cases.map(()=>new Set()),ex100=[],unresolvedIds=[];
for(let rows of [baseRows,...allRows]){
 let label=stats.length?branches[stats.length-1].label:"L",s={label,global:0,levels:gates.map(f=>({f,oldOK:0,oldUnknown:0,oldHard:0,recovered:0,certified:0,remaining:0,nodes:0,maxNodes:0,maxDepth:0,maxResidual:0,rootPruned:0}))};
 for(let i=0;i<cases.length;i++){
  let e=seq[cases[i].i],next=seq[cases[i].i+1],r=rows[i],T=(next.t-e.t)*760,V=sum(r.V)-z.wrap(z.sun(e.t)+sum(r.V)*k/760-z.sun(next.t))*760/k,w=solve(r,e,T,V,"rate",false);
  if(!w){global[i]=false;continue;}
  let p=r.V[e.p]/r.D[e.p],D=w.D.slice(),Q=w.V.slice(),old=r.D.slice(),oldV=r.V.slice();
  if(e.ty){D.reverse();Q.reverse();old.reverse();oldV.reverse();}
  let h=2*Math.abs(Q[5])/D[5];if(!(p>E&&p+E<=C&&h>E&&h<=C+E)){global[i]=false;continue;}
  s.global++;let d=old.slice(0,4),v=oldV.slice(0,4),Tp=sum(D.slice(0,4)),P=sum(Q.slice(0,4)),rd=Math.abs(D[5]/old[5]-1),rv=Math.abs(Q[5]/oldV[5]-1),vd=Math.abs(P/sum(v)-1);
  for(let j=0;j<gates.length;j++){
   let f=gates[j],q=s.levels[j],po=attempt(d,p,Tp,P,f).state==="ok",reasons=[];
   if(!po)reasons.push("positiveD");if(rd>f+1e-10)reasons.push("reverseD");if(rv>f+1e-10)reasons.push("reverseV");if(vd>f+1e-10)reasons.push("positiveTotalV");
   let a=reasons.length?{state:"necessaryFail"}:joint(d,v,p,Tp,P,f);
   if(a.state==="necessaryFail"){
    q.oldHard++;hard[j][i]=true;common[j][i]=false;
    if(f===1){if(!reasons.length)reasons.push("positiveBoxNecessary");for(let k of reasons)failure100[i].add(k);if(ex100.length<10)ex100.push({case:cases[i],label,reasons,rd,rv,vd,originalReverseV:oldV[5]/760,targetReverseV:Q[5]/760});}
    continue;
   }
   if(a.state==="ok"){q.oldOK++;continue;}
   q.oldUnknown++;let z0=refine(d,v,p,Tp,P,f);q.nodes+=z0.nodes;q.maxNodes=Math.max(q.maxNodes,z0.nodes);q.maxDepth=Math.max(q.maxDepth,z0.depth);
   if(z0.state==="ok"){q.recovered++;q.maxResidual=Math.max(q.maxResidual,z0.err/760);}
   else if(z0.state==="infeasible"){q.certified++;q.rootPruned+=+(z0.nodes===1);hard[j][i]=true;common[j][i]=false;}
   else{q.remaining++;common[j][i]=false;unresolvedIds.push([stats.length,i,j,z0.nodes,z0.depth]);}
  }
 }
 stats.push(s);
}
function mask(a){let ps=z.pairs.filter(p=>a[p.j]&&a[p.k]);return {half:a.filter(Boolean).length,side:[0,1].map(t=>cases.filter((c,i)=>a[i]&&seq[c.i].ty===t).length),pairs:ps.length,unique:new Set(ps.map(p=>p.lo+"/"+p.i)).size};}
if(mask(global).half!==771)throw Error("global regression");
let out=gates.map((f,j)=>{
 let a=stats.map(s=>s.levels[j]),keys=["oldOK","oldUnknown","oldHard","recovered","certified","remaining","nodes","rootPruned"],totals=Object.fromEntries(keys.map(k=>[k,sum(a.map(q=>q[k]))]));
 return {f,totals,base:a[0],range:Object.fromEntries([...keys,"maxNodes","maxDepth","maxResidual"].map(k=>[k,[Math.min(...a.slice(1).map(q=>q[k])),Math.max(...a.slice(1).map(q=>q[k]))]])),commonPossible:mask(global.map((v,i)=>v&&!hard[j][i])),commonWitness:mask(global.map((v,i)=>v&&common[j][i]))};
});
let hist={};for(let i=0;i<cases.length;i++)if(global[i]&&failure100[i].size){let k=[...failure100[i]].sort().join("+");hist[k]=(hist[k]||0)+1;}
if(out.map(x=>x.commonWitness.half).join("/")!=="0/0/0/42/756"||out.map(x=>x.commonPossible.half).join("/")!=="0/0/0/42/756")throw Error("common regression");
return {counts:z.counts,global:mask(global),budget,depthMax,guard,out,failure100:hist,examples100:ex100,unresolvedIds,stats};
}
`;
return new Function(core+box+joint+append+";return audit")()(source);
}

console.log(JSON.stringify(auditInterval(...process.argv.slice(2).map(x=>require('fs').readFileSync(x,'utf8'))),null,2));
