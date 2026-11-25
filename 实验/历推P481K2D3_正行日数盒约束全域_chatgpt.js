// P481K2D3: exact duration-box envelopes, with explicit unresolved slow-corner gate.
function auditBox(source,previous){
const core=previous.slice(0,previous.indexOf("const out={};"));
const append=String.raw`
const E=1e-9,levels=[.05,.10,.20,.50],dot=(a,b)=>sum(a.map((x,i)=>x*b[i]));
function rates(p,t){let a=t*(C-E),b=p+E+t*(C-p-E);return [(a+b)/2,(b+p)/2,p,p/2];}
function boundsBox(d,m,f,T){
 let l=d.map((x,j)=>Math.max(1,x*(1-f),1/m[j])),h=d.map(x=>x*(1+f));
 if(l.some((x,j)=>x>h[j]+tol)||sum(l)>T+tol||sum(h)<T-tol)return null;
 function extrem(dir){
  let x=l.slice(),rem=T-sum(x),ix=[0,1,2,3].sort((i,j)=>dir*(m[i]-m[j]));
  for(let j of ix){let z=Math.max(0,Math.min(rem,h[j]-x[j]));x[j]+=z;rem-=z;}
  if(Math.abs(rem)>1e-4)throw Error("duration fill");
  return x;
 }
 return {l,h,min:extrem(1),max:extrem(-1)};
}
function attempt(d,p,T,P,f){
 let ml=rates(p,0),mh=rates(p,1);
 let slow=boundsBox(d,ml,f,T),fast=boundsBox(d,mh,f,T);
 if(!fast)return {state:"timeOrMinimum"};
 if(!slow)return {state:"unresolvedSlow"};
 let lo=dot(slow.min,ml),hi=dot(fast.max,mh);
 if(P<lo-tol)return {state:"below",gap:(lo-P)/760};
 if(P>hi+tol)return {state:"above",gap:(P-hi)/760};
 // Preferred durations proportional to original, clamped to the slow-corner box.
 // Slow-corner feasibility gives a common duration domain for the path.
 let x=d.map((v,j)=>clamp(v*T/sum(d),slow.l[j],slow.h[j])),rem=T-sum(x);
 for(let j=0;j<4;j++){let z=rem>0?Math.min(rem,slow.h[j]-x[j]):Math.max(rem,slow.l[j]-x[j]);x[j]+=z;rem-=z;}
 if(Math.abs(rem)>1e-4)throw Error("preferred");
 let low=dot(x,ml),high=dot(x,mh),t=0,method="preferred";
 if(P<low-tol){let z=clamp((low-P)/(low-lo),0,1);x=x.map((v,j)=>(1-z)*v+z*slow.min[j]);method="slowMix";}
 else if(P>high+tol){let z=clamp((P-high)/(hi-high),0,1);x=x.map((v,j)=>(1-z)*v+z*fast.max[j]);t=1;method="fastMix";}
 else{t=clamp((P-low)/(high-low),0,1);}
 let m=rates(p,t),v=x.map((a,j)=>a*m[j]),err=Math.max(Math.abs(sum(x)-T),Math.abs(sum(v)-P));
 if(err>1e-4||x.some((a,j)=>a<Math.max(1,d[j]*(1-f))-tol||a>d[j]*(1+f)+tol||v[j]<1-tol))throw Error("box witness");
 return {state:"ok",x,v,err,method,costD:sum(x.map((a,j)=>Math.abs(a-d[j])))/760,rel:Math.max(...x.map((a,j)=>Math.abs(a/d[j]-1)))};
}
let global=cases.map(()=>true),common=levels.map(()=>cases.map(()=>true)),unknown=levels.map(()=>cases.map(()=>false)),stats=[],reasons=levels.map(()=>cases.map(()=>new Set()));
for(const rows of [baseRows,...allRows]){
 let s={global:0,levels:levels.map(f=>({f,ok:0,side:[0,0],fail:{},costD:0,costV:0,posCostD:0,revRel:0,rel:0,maxResidual:0,methods:{},minD:Infinity}))};
 for(let i=0;i<cases.length;i++){
  let e=seq[cases[i].i],next=seq[cases[i].i+1],r=rows[i],T=(next.t-e.t)*760,V=sum(r.V)-z.wrap(z.sun(e.t)+sum(r.V)*k/760-z.sun(next.t))*760/k;
  let w=solve(r,e,T,V,"rate",false);
  if(!w){global[i]=false;for(let c of common)c[i]=false;continue;}
  let p=r.V[e.p]/r.D[e.p],D=w.D.slice(),Q=w.V.slice(),old=r.D.slice(),oldV=r.V.slice();
  if(e.ty){D.reverse();Q.reverse();old.reverse();oldV.reverse();}
  let h=2*Math.abs(Q[5])/D[5];if(!(p>E&&p+E<=C&&h>E&&h<=C+E)){global[i]=false;for(let c of common)c[i]=false;continue;}
  s.global++;
  let d=old.slice(0,4),Tp=sum(D.slice(0,4)),P=sum(Q.slice(0,4));
  let passed=false;
  for(let j=0;j<levels.length;j++){
   let g=attempt(d,p,Tp,P,levels[j]),q=s.levels[j];common[j][i]&&=g.state==="ok";
   if(g.state!=="ok"){if(passed&&g.state!=="unresolvedSlow")throw Error("nesting");q.fail[g.state]=(q.fail[g.state]||0)+1;reasons[j][i].add(g.state);if(g.state==="unresolvedSlow")unknown[j][i]=true;continue;}
   passed=true;q.ok++;q.side[e.ty]++;q.posCostD+=g.costD;q.costD+=g.costD+Math.abs(D[5]-old[5])/760;q.costV+=sum(g.v.map((a,j)=>Math.abs(a-oldV[j])))/760+Math.abs(Q[5]-oldV[5])/760;
   q.revRel=Math.max(q.revRel,Math.abs(D[5]/old[5]-1));q.rel=Math.max(q.rel,g.rel);q.methods[g.method]=(q.methods[g.method]||0)+1;q.minD=Math.min(q.minD,...g.x.map(x=>x/760));q.maxResidual=Math.max(q.maxResidual,g.err/760);
  }
 }
 for(let q of s.levels)for(let k of ["costD","costV","posCostD"])q[k]=q.ok?q[k]/q.ok:null;
 stats.push(s);
}
function mask(a){let ps=z.pairs.filter(p=>a[p.j]&&a[p.k]);return {half:a.filter(Boolean).length,side:[0,1].map(t=>cases.filter((c,i)=>a[i]&&seq[c.i].ty===t).length),pairs:ps.length,unique:new Set(ps.map(p=>p.lo+"/"+p.i)).size};}
if(mask(global).half!==771)throw Error("global regression");
let out=levels.map((f,j)=>{let fail={};for(let i=0;i<cases.length;i++)if(global[i]&&!common[j][i]){let k=[...reasons[j][i]].sort().join("+");fail[k]=(fail[k]||0)+1;}let range=Object.fromEntries(["ok","costD","costV","posCostD","revRel","rel","maxResidual","minD"].map(k=>{let a=stats.slice(1).map(s=>s.levels[j][k]).filter(Number.isFinite);return[k,[Math.min(...a),Math.max(...a)]]}));return {f,common:mask(common[j]),unresolved:unknown[j].filter(Boolean).length,fail,base:stats[0].levels[j],range};});
return {counts:z.counts,global:mask(global),out,stats,labels:branches.map(b=>b.label)};
}
`;
return new Function(core+append+";return audit")()(source);
}

console.log(JSON.stringify(auditBox(...process.argv.slice(2).map(x=>require('fs').readFileSync(x,'utf8'))),null,2));
