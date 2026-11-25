// P481K2D4: minimax positive duration threshold; joint D/V necessary bounds and constructive witnesses.
function auditThreshold(source,previous,d3){
const core=previous.slice(0,previous.indexOf("const out={};"));
const box=d3.slice(d3.indexOf("const E=1e-9"),d3.indexOf("let global=cases.map"));
const append=String.raw`
const gates=[.05,.10,.20,.50,1],steps=18;
function summary(a){let b=a.filter(Number.isFinite).sort((x,y)=>x-y);let q=f=>b.length?b[Math.floor(f*(b.length-1))]:null;return {n:b.length,min:q(0),median:q(.5),p90:q(.9),p95:q(.95),max:q(1),mean:b.length?sum(b)/b.length:null};}
function threshold(d,p,T,P){
 let lower=Math.abs(T/sum(d)-1),upper=.5,trial=attempt(d,p,T,P,lower),calls=1;
 if(trial.state==="ok")return {lo:lower,hi:lower,calls,unresolved:false};
 if(trial.state==="unresolvedSlow")return {lo:lower,hi:upper,calls,unresolved:true};
 if(attempt(d,p,T,P,upper).state!=="ok")throw Error("previous half bound");
 for(let i=0;i<steps;i++){let mid=(lower+upper)/2,g=attempt(d,p,T,P,mid);calls++;if(g.state==="unresolvedSlow")return {lo:lower,hi:upper,calls,unresolved:true};if(g.state==="ok")upper=mid;else lower=mid;}
 return {lo:lower,hi:upper,calls,unresolved:false};
}
function jointNecessary(d,v,p,T,P,f){
 let ml=rates(p,0),mh=rates(p,1),dl=d.map(x=>Math.max(1,x*(1-f))),dh=d.map(x=>x*(1+f)),vl=v.map(x=>Math.max(1,x*(1-f))),vh=v.map(x=>x*(1+f));
 // Each stage must fit both relative boxes and its admissible marginal mean rate.
 let l=dl.map((x,j)=>Math.max(x,vl[j]/mh[j])),h=dh.map((x,j)=>Math.min(x,vh[j]/ml[j]));
 let a=vl.map((x,j)=>Math.max(x,ml[j]*dl[j])),b=vh.map((x,j)=>Math.min(x,mh[j]*dh[j]));
 return !l.some((x,j)=>x>h[j]+tol||a[j]>b[j]+tol)&&T>=sum(l)-tol&&T<=sum(h)+tol&&P>=sum(a)-tol&&P<=sum(b)+tol;
}
function witnessAt(d,v,p,T,P,f,a,b){
 let m=[(a+b)/2,(b+p)/2,p,p/2],l=d.map((x,j)=>Math.max(1,x*(1-f),Math.max(1,v[j]*(1-f))/m[j])),h=d.map((x,j)=>Math.min(x*(1+f),v[j]*(1+f)/m[j]));
 if(l.some((x,j)=>x>h[j]+tol)||sum(l)>T+tol||sum(h)<T-tol)return null;
 function extreme(sign){let x=l.slice(),rem=T-sum(x),order=[0,1,2,3].sort((i,j)=>sign*(m[i]-m[j]));for(let j of order){let t=Math.max(0,Math.min(rem,h[j]-x[j]));x[j]+=t;rem-=t;}return x;}
 let lo=extreme(1),hi=extreme(-1),L=dot(lo,m),H=dot(hi,m);
 if(P<L-tol||P>H+tol)return null;
 let w=H-L>tol?clamp((P-L)/(H-L),0,1):0,x=lo.map((q,j)=>q*(1-w)+hi[j]*w),vv=x.map((q,j)=>q*m[j]);
 let err=Math.max(Math.abs(sum(x)-T),Math.abs(sum(vv)-P));if(err>1e-4||x.some((q,j)=>Math.abs(q/d[j]-1)>f+1e-8||Math.abs(vv[j]/v[j]-1)>f+1e-8||q<1-tol||vv[j]<1-tol))throw Error("joint witness");
 return {err,costD:sum(x.map((q,j)=>Math.abs(q-d[j])))/760,costV:sum(vv.map((q,j)=>Math.abs(q-v[j])))/760};
}
function joint(d,v,p,T,P,f){
 if(!jointNecessary(d,v,p,T,P,f))return {state:"necessaryFail"};
 let g=attempt(d,p,T,P,f);
 if(g.state!=="ok")return {state:g.state==="unresolvedSlow"?"unresolved":"necessaryFail"};
 if(g.v.every((x,j)=>Math.abs(x/v[j]-1)<=f+1e-10))return {state:"ok",err:g.err,costD:g.costD,costV:sum(g.v.map((x,j)=>Math.abs(x-v[j])))/760,source:"durationWitness"};
 // Fixed-rate grid is sufficient only. Include path and 9x9 triangle endpoints.
 for(let i=0;i<=8;i++){let b=p+E+(C-p-E)*i/8;for(let j=0;j<=8;j++){let a=(b-E)*j/8,w=witnessAt(d,v,p,T,P,f,a,b);if(w)return {state:"ok",...w,source:"grid"};}}
 return {state:"unresolved"};
}
const stats=[],global=cases.map(()=>true),maxPos=cases.map(()=>0),maxPosLo=cases.map(()=>0),maxD=cases.map(()=>0),maxRevD=cases.map(()=>0),maxRevV=cases.map(()=>0),maxJointLower=cases.map(()=>0),commonJoint=gates.map(()=>cases.map(()=>true)),jointImpossible=gates.map(()=>cases.map(()=>false)),thresholdUnknown=cases.map(()=>false);
for(let rows of [baseRows,...allRows]){
 let vals={pos:[],posLo:[],allD:[],revD:[],revV:[],necessaryJoint:[],excess:[]},q={global:0,thresholdUnresolved:0,thresholdWidth:0,thresholdCalls:0,levels:gates.map(f=>({f,pos:0,allD:0,revD:0,revV:0,necessaryJoint:0,joint:0,unknown:0,hardFail:0,grid:0,costD:0,costV:0,maxResidual:0}))};
 for(let i=0;i<cases.length;i++){
  let e=seq[cases[i].i],next=seq[cases[i].i+1],r=rows[i],T=(next.t-e.t)*760,V=sum(r.V)-z.wrap(z.sun(e.t)+sum(r.V)*k/760-z.sun(next.t))*760/k,w=solve(r,e,T,V,"rate",false);
  if(!w){global[i]=false;continue;}
  let p=r.V[e.p]/r.D[e.p],D=w.D.slice(),Q=w.V.slice(),old=r.D.slice(),oldV=r.V.slice();
  if(e.ty){D.reverse();Q.reverse();old.reverse();oldV.reverse();}
  let h=2*Math.abs(Q[5])/D[5];if(!(p>E&&p+E<=C&&h>E&&h<=C+E)){global[i]=false;continue;}
  q.global++;let d=old.slice(0,4),v=oldV.slice(0,4),Tp=sum(D.slice(0,4)),P=sum(Q.slice(0,4)),th=threshold(d,p,Tp,P),rd=Math.abs(D[5]/old[5]-1),rv=Math.abs(Q[5]/oldV[5]-1),vd=Math.abs(P/sum(v)-1),lower=Math.max(th.lo,rd,rv,vd),ad=Math.max(th.hi,rd);
  q.thresholdUnresolved+=+th.unresolved;thresholdUnknown[i]||=th.unresolved;q.thresholdWidth=Math.max(q.thresholdWidth,th.hi-th.lo);q.thresholdCalls+=th.calls;
  maxPos[i]=Math.max(maxPos[i],th.hi);maxPosLo[i]=Math.max(maxPosLo[i],th.lo);maxD[i]=Math.max(maxD[i],ad);maxRevD[i]=Math.max(maxRevD[i],rd);maxRevV[i]=Math.max(maxRevV[i],rv);maxJointLower[i]=Math.max(maxJointLower[i],lower);
  for(let [k,x] of Object.entries({pos:th.hi,posLo:th.lo,allD:ad,revD:rd,revV:rv,necessaryJoint:lower,excess:th.hi-Math.abs(Tp/sum(d)-1)}))vals[k].push(x);
  for(let j=0;j<gates.length;j++){
   let f=gates[j],g=q.levels[j],po=attempt(d,p,Tp,P,f).state==="ok";g.pos+=+po;g.allD+=+(po&&rd<=f+1e-10);g.revD+=+(rd<=f+1e-10);g.revV+=+(rv<=f+1e-10);
   if(!po||rd>f+1e-10||rv>f+1e-10||vd>f+1e-10){g.hardFail++;commonJoint[j][i]=false;jointImpossible[j][i]=true;continue;}
   let z0=joint(d,v,p,Tp,P,f);
   if(z0.state==="necessaryFail"){g.hardFail++;commonJoint[j][i]=false;jointImpossible[j][i]=true;continue;}
   g.necessaryJoint++;
   if(z0.state!=="ok"){g.unknown++;commonJoint[j][i]=false;continue;}
   g.joint++;g.grid+=+(z0.source==="grid");g.costD+=z0.costD+Math.abs(D[5]-old[5])/760;g.costV+=z0.costV+Math.abs(Q[5]-oldV[5])/760;g.maxResidual=Math.max(g.maxResidual,z0.err/760);
  }
 }
 for(let g of q.levels){g.costD=g.joint?g.costD/g.joint:null;g.costV=g.joint?g.costV/g.joint:null;}
 q.distributions=Object.fromEntries(Object.entries(vals).map(([k,a])=>[k,summary(a)]));stats.push(q);
}
function mask(a){let ps=z.pairs.filter(p=>a[p.j]&&a[p.k]);return {half:a.filter(Boolean).length,side:[0,1].map(t=>cases.filter((c,i)=>a[i]&&seq[c.i].ty===t).length),pairs:ps.length,unique:new Set(ps.map(p=>p.lo+"/"+p.i)).size};}
if(mask(global).half!==771)throw Error("global regression");
let out=gates.map((f,j)=>{let pos=mask(global.map((v,i)=>v&&maxPos[i]<=f+1e-8)),allD=mask(global.map((v,i)=>v&&maxD[i]<=f+1e-8)),necessary=mask(global.map((v,i)=>v&&!jointImpossible[j][i])),witness=mask(global.map((v,i)=>v&&commonJoint[j][i]));return {f,pos,allD,necessary,witness,unresolved:necessary.half-witness.half,base:stats[0].levels[j],range:Object.fromEntries(["joint","hardFail","unknown","grid","costD","costV","maxResidual"].map(k=>{let a=stats.slice(1).map(q=>q.levels[j][k]).filter(Number.isFinite);return[k,[Math.min(...a),Math.max(...a)]]}))};});
return {counts:z.counts,global:mask(global),out,unknownThreshold:thresholdUnknown.filter(Boolean).length,commonDistributions:Object.fromEntries(Object.entries({pos:maxPos,posLo:maxPosLo,allD:maxD,revD:maxRevD,revV:maxRevV,necessaryJoint:maxJointLower}).map(([k,a])=>[k,summary(a.filter((_,i)=>global[i]))])),base:stats[0].distributions,maxWidth:Math.max(...stats.map(x=>x.thresholdWidth)),stats,labels:branches.map(b=>b.label)};
}
`;
return new Function(core+box+append+";return audit")()(source);
}

console.log(JSON.stringify(auditThreshold(...process.argv.slice(2).map(x=>require('fs').readFileSync(x,'utf8'))),null,2));
