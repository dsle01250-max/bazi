// P481K2D1: fixed-duration exact trapezoid rate feasibility; aggregate failure attribution.
function auditD(source,previous){
let core=previous.slice(0,previous.indexOf("const out={};"));
if(!core.includes("function solve("))throw Error("core");
const append=String.raw`
const E=1e-9;
function fixedRate(r,e,w,T,V){
 let D=w.D.slice(),Q=w.V.slice();
 if(e.ty){D.reverse();Q.reverse();}
 // Canonical order: four positive stages, stationary, one negative.
 // q=[+,-,0,-,0,-], endpoints [a,b,p,p,0,0,-h].
 let p=r.V[e.p]/r.D[e.p],P=sum(Q.slice(0,4)),N=-Q[5],h=2*N/D[5];
 if(!(p>E&&p<=C+E&&h>E&&h<=C+E))return {ok:false,reason:"rateCap",h};
 if(p*D[2]<1-tol||p*D[3]/2<1-tol||N<1-tol)return {ok:false,reason:"minArc",h};
 let a0=D[0]/2,b0=(D[0]+D[1])/2,K=P-p*(D[1]/2+D[2]+D[3]/2);
 // a=(K-b0*b)/a0. Intersect bounds on b.
 let lo=p+E,hi=C;
 function le(co,rhs){if(Math.abs(co)<1e-12){if(rhs< -tol)lo=Infinity;}else if(co>0)hi=Math.min(hi,rhs/co);else lo=Math.max(lo,rhs/co);}
 le(b0,K); // a>=0
 le(-b0,C*a0-K); // a<=C
 le(-(a0+b0),-K-E*a0); // a+eps<=b
 le(b0-a0,K-1); // D0*(a+b)/2>=1
 le(-D[1]/2,p*D[1]/2-1); // D1*(b+p)/2>=1
 if(lo>hi+1e-10||!Number.isFinite(lo))return {ok:false,reason:"positiveShape",h};
 let b=(lo+Math.max(lo,hi))/2,a=(K-b0*b)/a0,u=[a,b,p,p,0,0,-h],vv=D.map((d,j)=>d*(u[j]+u[j+1])/2);
 if(e.ty){vv.reverse();u.reverse();}
 let sa=Math.abs(sum(vv.slice(0,e.s))-sum(r.V.slice(0,e.s))),ta=Math.abs(sum(vv)-V),res=Math.max(sa,ta),min=Math.min(...vv.filter((_,j)=>j!==e.s).map(Math.abs));
 if(res>1e-4||min<1-1e-4||u.some(x=>Math.abs(x)>C+1e-8)||a< -1e-8||a>b+1e-8||b<p-1e-8)throw Error("rate witness "+JSON.stringify({res,min,u,D}));
 return {ok:true,reason:"ok",h,res,maxRate:Math.max(...u.map(Math.abs)),cost:sum(vv.map((x,j)=>Math.abs(x-r.V[j])))/760};
}
const stats=[],cm=cases.map(()=>true),cf=cases.map(()=>true),cn=cases.map(()=>true),failSets=cases.map(()=>new Set()),rawReason=cases.map(()=>new Set()),examples={};
for(const rows of [baseRows,...allRows]){
 let q={aggregate:0,linear:0,reverseNecessary:0,reason:{},linearReason:{},sideAgg:[0,0],sideLinear:[0,0],maxResidual:0,arcCost:0,neededReverseRateMax:0};
 for(let i=0;i<cases.length;i++){
  let e=seq[cases[i].i],next=seq[cases[i].i+1],r=rows[i],T=(next.t-e.t)*760,V=sum(r.V)-z.wrap(z.sun(e.t)+sum(r.V)*k/760-z.sun(next.t))*760/k;
  let pre=Array.from({length:e.s},(_,j)=>j),post=Array.from({length:5-e.s},(_,j)=>j+e.s+1),tpre=sum(pre.map(j=>r.D[j])),vpre=sum(pre.map(j=>r.V[j])),tpost=T-tpre-r.D[e.s],vpost=V-vpre;
  let tneg=e.ty?tpre:tpost,wneg=e.ty?-vpre:-vpost,tpos=e.ty?tpost:tpre,wpos=e.ty?vpost:vpre;
  let flags=[];if(tneg<1-tol)flags.push("reverseTime");if(wneg<1-tol)flags.push("reverseSignOrMinArc");if(wneg>C*tneg+tol)flags.push("reverseMeanCap");if(tpos<4-tol)flags.push("positiveTime");if(wpos<4-tol)flags.push("positiveSignOrMinArc");if(wpos>C*tpos+tol)flags.push("positiveMeanCap");
  let p=r.V[e.p]/r.D[e.p];if(!(p>0&&p<=C+tol))flags.push("parallelRate");
  let w=solve(r,e,T,V,"rate",false);cm[i]&&=!!w;
  let necessary=tneg>=1-tol&&wneg>=1-tol&&2*wneg<=C*tneg+tol;cn[i]&&=necessary;q.reverseNecessary+=+necessary;
  if(!w){if(!flags.length)flags.push("otherGroupBound");for(let f of flags){q.reason[f]=(q.reason[f]||0)+1;failSets[i].add(f);if(!examples[f])examples[f]={case:cases[i],branch:stats.length?branches[stats.length-1].label:"L",tneg:tneg/760,wneg:wneg/760,tpos:tpos/760,wpos:wpos/760,p};}cf[i]=false;continue;}
  if(flags.length)throw Error("necessary flags on feasible");
  q.aggregate++;q.sideAgg[e.ty]++;
  let best=solve(r,e,T,V,"rate",true)||w,b=fixedRate(r,e,best,T,V);cf[i]&&=b.ok;
  if(!b.ok){q.linearReason[b.reason]=(q.linearReason[b.reason]||0)+1;rawReason[i].add(b.reason);}
  else{q.linear++;q.sideLinear[e.ty]++;q.maxResidual=Math.max(q.maxResidual,b.res/760);q.arcCost+=b.cost;}
  q.neededReverseRateMax=Math.max(q.neededReverseRateMax,b.h);
 }
 q.arcCost=q.linear?q.arcCost/q.linear:null;stats.push(q);
}
if(cm.filter(Boolean).length!==835)throw Error("aggregate regression");
function mask(a){let ps=z.pairs.filter(p=>a[p.j]&&a[p.k]);return {half:a.filter(Boolean).length,side:[0,1].map(t=>cases.filter((c,i)=>a[i]&&seq[c.i].ty===t).length),pairs:ps.length,unique:new Set(ps.map(p=>p.lo+"/"+p.i)).size};}
function hist(sets,filter){let h={};sets.forEach((s,i)=>{if(filter(i)){let k=[...s].sort().join("+")||"none";h[k]=(h[k]||0)+1;}});return h;}
const out={counts:z.counts,aggregate:mask(cm),reverseNecessary:mask(cn),linear:mask(cf),aggregatePlusReverse:mask(cm.map((x,i)=>x&&cn[i])),failurePatterns:hist(failSets,i=>!cm[i]),linearFailurePatterns:hist(rawReason,i=>cm[i]&&!cf[i]),examples,base:stats[0],branchRanges:Object.fromEntries(["aggregate","linear","reverseNecessary","maxResidual","arcCost","neededReverseRateMax"].map(k=>{let a=stats.slice(1).map(x=>x[k]).filter(Number.isFinite);return[k,[Math.min(...a),Math.max(...a)]]})),stats,labels:branches.map(b=>b.label)};
return out;
}
`;
return new Function(core+append+";return audit")()(source);
}

console.log(JSON.stringify(auditD(require('fs').readFileSync(process.argv[2],'utf8'),require('fs').readFileSync(process.argv[3],'utf8')),null,2));
