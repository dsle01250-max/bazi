// P481K2D2: global positive-block envelope for variable D; conditional on historical proxy, not original algorithm.
function auditGlobal(source,previous,d1){
const core=previous.slice(0,previous.indexOf("const out={};"));
const fixed=d1.slice(d1.indexOf("const E=1e-9;"),d1.indexOf("const stats=[],cm="));
const append=String.raw`
function envelope(p,T,t){
 const a=t*(C-E),b=p+E+t*(C-p-E),m=[(a+b)/2,(b+p)/2,p,p/2],l=m.map(v=>Math.max(1,1/v)),R=T-sum(l);
 const jlo=m.indexOf(Math.min(...m)),jhi=m.indexOf(Math.max(...m)),B=sum(l.map((v,j)=>v*m[j]));
 return {a,b,m,l,R,jlo,jhi,lo:B+R*m[jlo],hi:B+R*m[jhi]};
}
function full(r,e,w,T,V){
 let D=w.D.slice(),Q=w.V.slice();if(e.ty){D.reverse();Q.reverse();}
 const p=r.V[e.p]/r.D[e.p],P=sum(Q.slice(0,4)),Tp=sum(D.slice(0,4)),N=-Q[5],h=2*N/D[5];
 if(!(p>E&&p+E<=C&&h>E&&h<=C+E&&N>=1-tol))return {ok:false,reason:"reverseOrParallel"};
 const l=envelope(p,Tp,0),u=envelope(p,Tp,1);
 // All rates weakly increase on the path. min rate p/2 is fixed.
 // If even the slow corner can fit minimum durations, the whole endpoint domain can.
 // Global min: fixed m_min, each other lower-bound excess nondecreasing in its rate.
 // Global max: each fixed-time achievable upper envelope nondecreasing in componentwise rates,
 // because increasing rates relaxes minimum-duration bounds and increases arc at every fixed D.
 if(l.R< -tol)return {ok:false,reason:"smallTimeUnresolved"};
 if(P<l.lo-tol||P>u.hi+tol)return {ok:false,reason:P<l.lo?"belowGlobal":"aboveGlobal",lo:l.lo,hi:u.hi,P};
 let t=0,f=l;
 if(P>l.hi){let L=0,H=1;for(let i=0;i<55;i++){let mid=(L+H)/2,g=envelope(p,Tp,mid);if(g.hi>=P)H=mid;else L=mid;}t=H;f=envelope(p,Tp,t);}
 if(P<f.lo-1e-5||P>f.hi+1e-5)throw Error("interval continuity");
 let dd=f.l.slice(),delta=f.hi-f.lo,weight=delta>tol?clamp((P-f.lo)/delta,0,1):0;
 dd[f.jlo]+=f.R*(1-weight);dd[f.jhi]+=f.R*weight;
 let vv=dd.map((d,j)=>d*f.m[j]);dd.push(D[4],D[5]);vv.push(0,-N);
 if(e.ty){dd.reverse();vv.reverse();}
 const sa=Math.abs(sum(vv.slice(0,e.s))-sum(r.V.slice(0,e.s))),sd=Math.abs(sum(dd.slice(0,e.s))-sum(r.D.slice(0,e.s))),td=Math.abs(sum(dd)-T),ta=Math.abs(sum(vv)-V),res=Math.max(sa,sd,td,ta);
 if(res>1e-4||dd.some((d,j)=>j!==e.s&&(d<1-tol||Math.abs(vv[j])<1-tol||Math.abs(vv[j])>C*d+tol))||Math.abs(vv[e.p]/dd[e.p]-p)>1e-8||!(f.a+E<=f.b+1e-12&&f.b>=p+E-1e-12))throw Error("global witness "+JSON.stringify({res,dd,vv,f}));
 return {ok:true,res,lo:l.lo,hi:u.hi,P,t,costD:sum(dd.map((d,j)=>Math.abs(d-r.D[j])))/760,costV:sum(vv.map((v,j)=>Math.abs(v-r.V[j])))/760,minD:Math.min(...dd.filter((_,j)=>j!==e.s))/760,maxD:Math.max(...dd)/760,slackLo:(P-l.lo)/760,slackHi:(u.hi-P)/760};
}
let cm=cases.map(()=>true),cn=cases.map(()=>true),cf=cases.map(()=>true),cg=cases.map(()=>true),stats=[],reasons=cases.map(()=>new Set()),examples={};
for(const rows of [baseRows,...allRows]){
 let q={aggregate:0,reverse:0,fixed:0,global:0,recovered:0,smallTimeUnresolved:0,belowGlobal:0,aboveGlobal:0,other:0,maxResidual:0,costD:0,costV:0,minD:Infinity,maxD:0,minSlackLo:Infinity,minSlackHi:Infinity,tZero:0};
 for(let i=0;i<cases.length;i++){
  let e=seq[cases[i].i],next=seq[cases[i].i+1],r=rows[i],T=(next.t-e.t)*760,V=sum(r.V)-z.wrap(z.sun(e.t)+sum(r.V)*k/760-z.sun(next.t))*760/k;
  let w=solve(r,e,T,V,"rate",false);cm[i]&&=!!w;if(!w){cn[i]=cf[i]=cg[i]=false;continue;}
  q.aggregate++;let best=solve(r,e,T,V,"rate",true)||w,b=fixedRate(r,e,best,T,V);cf[i]&&=b.ok;q.fixed+=+b.ok;
  let p=r.V[e.p]/r.D[e.p],neg=e.ty?0:5,h=2*Math.abs(best.V[neg])/best.D[neg],rev=h>E&&h<=C+E&&p>E&&p+E<=C;cn[i]&&=rev;
  if(!rev){cg[i]=false;if(b.ok)throw Error("fixed vs reverse");continue;}
  q.reverse++;let g=full(r,e,best,T,V);cg[i]&&=g.ok;
  if(!g.ok){if(b.ok)throw Error("fixed vs full");let f=g.reason;q[f in q?f:"other"]++;reasons[i].add(f);if(!examples[f])examples[f]={case:cases[i],label:stats.length?branches[stats.length-1].label:"L",g};continue;}
  q.global++;q.recovered+=+!b.ok;q.maxResidual=Math.max(q.maxResidual,g.res/760);q.costD+=g.costD;q.costV+=g.costV;q.minD=Math.min(q.minD,g.minD);q.maxD=Math.max(q.maxD,g.maxD);q.minSlackLo=Math.min(q.minSlackLo,g.slackLo);q.minSlackHi=Math.min(q.minSlackHi,g.slackHi);q.tZero+=+(g.t===0);
 }
 for(let key of ["costD","costV"])q[key]/=q.global||1;stats.push(q);
}
function mask(a){let ps=z.pairs.filter(p=>a[p.j]&&a[p.k]);return {half:a.filter(Boolean).length,side:[0,1].map(t=>cases.filter((c,i)=>a[i]&&seq[c.i].ty===t).length),pairs:ps.length,unique:new Set(ps.map(p=>p.lo+"/"+p.i)).size};}
if(mask(cm).half!==835||mask(cn).half!==771||mask(cf).half!==462)throw Error("regression "+JSON.stringify([mask(cm),mask(cn),mask(cf)]));
let hist={};for(let i=0;i<cases.length;i++)if(cn[i]&&!cg[i]){let k=[...reasons[i]].sort().join("+");hist[k]=(hist[k]||0)+1;}
return {counts:z.counts,aggregate:mask(cm),reverse:mask(cn),fixed:mask(cf),global:mask(cg),recoveredCommon:mask(cg.map((v,i)=>v&&!cf[i])),failurePatterns:hist,examples,base:stats[0],ranges:Object.fromEntries(Object.keys(stats[0]).map(k=>{let a=stats.slice(1).map(q=>q[k]).filter(Number.isFinite);return[k,[Math.min(...a),Math.max(...a)]]})),stats,labels:branches.map(b=>b.label)};
}
`;
return new Function(core+fixed+append+";return audit")()(source);
}

console.log(JSON.stringify(auditGlobal(...process.argv.slice(2).map(x=>require('fs').readFileSync(x,'utf8'))),null,2));
