// P481I actual V8 core. Frozen P479B1 d4ae605b4f345152b7f598c1698abed303e5b8db; diagnostic affine rates; CLI NOT_RUN.
function audit(source){
const c=source.replace(/console\.log\(JSON\.stringify\(run\(\),null,2\)\);\s*$/,"return run();").replace("return {fields,keys,counts:","return {seq,cases,baseRows:base,allRows,branches,newCommon,pairs,counts:").replace("day=daily(mu,e.k,D,Math.round(e.t*760))","day=false").replace("relaxed=dailyRelax(mu,e.k,D,Math.round(e.t*760))","relaxed=false").replace("||baseStat.day!==1228||baseStat.relaxed!==1228","");
const z=new Function(c)(),{seq,cases,baseRows,allRows,branches}=z;
if(z.counts.truth!==186||z.counts.newPairs!==744||z.newCommon.filter(Boolean).length!==1492)throw Error("frozen");
const sum=a=>a.reduce((p,q)=>p+q,0),mod=(x,y)=>((x%y)+y)%y,mean=a=>sum(a)/a.length,C=2.5,tol=1e-10,range=a=>[Math.min(...a),Math.max(...a)];
function prepare(row,c){
let e=seq[c.i];return row.D.map((d,j)=>{
let v=row.V[j],q=e.k[j],D=BigInt(d),V=BigInt(v),Q=BigInt(q),den=d?2n*760n*760n*D:1n,nn=d?2n*760n*760n*V:0n,delta=Q*D*D;
let u=[nn-delta,den],b=[nn+delta,den],m=d?v/d:0;
return {u,b,m,a:q/760,d:d/760,D:d,V:v,q,sign:Math.sign(v)||1,dir:q*Math.sign(v),fixed:!d||!v||!q,first:Number(u[0])/Number(den),last:Number(b[0])/Number(den)};
});}
function eq(a,b){return a[0]*b[1]===b[0]*a[1];}
function project(l,h,o){
let {m,sign,dir,fixed}=o;m=Math.abs(m);
if(sign<0)[l,h]=[-h,-l];l=Math.max(l,0);h=Math.min(h,C);
if(l>h+tol||m>C+tol)return null;
if(fixed){if(m<l-tol||m>h+tol)return null;return [sign*m,sign*m];}
l=Math.max(l,2*m-C);h=Math.min(h,2*m);
if(dir>0)h=Math.min(h,m);else l=Math.max(l,m);
if(l>h+tol)return null;
let a=2*m-h,b=2*m-l;return sign<0?[-b,-a]:[a,b];
}
function solve(st,e,construct=false){
let l=-C,h=C,F=[[l,h]];
for(let j=0;j<6;j++){let o=project(l-(j?e:0),h+(j?e:0),st[j]);if(!o)return null;[l,h]=o;F.push(o);}
if(!construct)return true;
let end=(l+h)/2,edges=[],gap=0,err=0,sign=0,mono=0,peak=0;
for(let j=5;j>=0;j--){let o=st[j],a=o.fixed?o.m:2*o.m-end;
err=Math.max(err,Math.abs((a+end)/2-o.m)*o.d);
sign=Math.max(sign,-o.sign*a,-o.sign*end);
mono=Math.max(mono,-Math.sign(o.q)*(end-a));peak=Math.max(peak,Math.abs(a),Math.abs(end));
edges.unshift([a,end]);if(j){let lo=Math.max(F[j][0],a-e),hi=Math.min(F[j][1],a+e);if(lo>hi+1e-7)throw Error("backward");end=(lo+hi)/2;gap=Math.max(gap,Math.abs(end-a));}}
if(Math.max(err,sign,mono,peak-C,gap-e)>1e-7)throw Error("witness "+[err,sign,mono,peak-C,gap-e]);
return {edges,gap,err,sign,mono,peak};
}
function minimum(st){let l=0,h=C;if(!solve(st,h))return null;if(solve(st,0))return 0;for(let j=0;j<20;j++){let m=(l+h)/2;if(solve(st,m))h=m;else l=m;}return h;}
const eps=[0,1/760,.025,.05,.1,.2,.3,.5,1],keys=[];
for(let lo of [724,820])for(let mode of ["raw","F","R","P"])keys.push({lo,mode});
const ids=keys.map(({lo,mode})=>cases.map((c,i)=>c.lo===lo&&c.mode===mode&&z.newCommon[i]?i:-1).filter(i=>i>=0));
let all=[],quant=[],witnessMax=[0,0,0,0],sample=null;
for(let [mi,rows] of [baseRows,...allRows].entries()){
let gs=[];
for(let [g,ix] of ids.entries()){let fixed=eps.map(()=>0),free=eps.map(()=>0),sign=0,cap=0,exact=0,gap=[],anchor=0,anchorResidual=[];
for(let i of ix){let st=prepare(rows[i],cases[i]),e=seq[cases[i].i],okSign=st.every(o=>o.sign*o.first>=-tol&&o.sign*o.last>=-tol),okCap=st.every(o=>Math.max(Math.abs(o.first),Math.abs(o.last))<=C+tol),gmax=Math.max(...st.slice(0,5).map((o,j)=>Math.abs(o.last-st[j+1].first)));
sign+=+okSign;cap+=+okCap;exact+=+st.slice(0,5).every((o,j)=>eq(o.b,st[j+1].u));gap.push(gmax);
let l=st[e.l],p=st[e.p];anchor+=+(2n*BigInt(l.V)*BigInt(p.D)===BigInt(p.V)*BigInt(l.D));anchorResidual.push(Math.abs(l.V-l.D*p.m/2)/760);
for(let [j,t] of eps.entries()){fixed[j]+=+(okSign&&okCap&&gmax<=t+tol);free[j]+=+!!solve(st,t);}
if(mi===0){let mn=minimum(st);if(mn!==null){quant.push(mn);let w=solve(st,mn,true);for(let [j,k] of ["err","sign","mono","gap"].entries())witnessMax[j]=Math.max(witnessMax[j],k==="gap"?Math.max(0,w.gap-mn):w[k]);if(cases[i].mode==="raw"&&cases[i].i===19)sample={case:cases[i],min:mn,fixedGap:gmax,edges:w.edges,exactGap:w.gap,anchorArcResidual:anchorResidual.at(-1)};}}
}
gs.push({n:ix.length,sign,cap,exact,anchor,anchorMAE:mean(anchorResidual),gapMAE:mean(gap),fixed,free});
}all.push(gs);
}
let totals=all.map(gs=>({fixed:eps.map((_,j)=>sum(gs.map(v=>v.fixed[j]))),free:eps.map((_,j)=>sum(gs.map(v=>v.free[j]))),sign:sum(gs.map(v=>v.sign)),cap:sum(gs.map(v=>v.cap)),exact:sum(gs.map(v=>v.exact)),anchor:sum(gs.map(v=>v.anchor))}));
quant.sort((a,b)=>a-b);
let composed=[];
for(let shift of [0,380])for(let [g,ix] of ids.entries()){
let a={n:0,cross:0,partial:0,full:0,crossFull:0,midAbs:0,midAbsCross:0,midMax:0,arcResidual:0,crossResidual:0,partialFirstDifference:0,partialFirstN:0};
for(let i of ix){let row=baseRows[i],st=prepare(row,cases[i]),start=Math.round(seq[cases[i].i].t*760),d=sum(row.D),ends=[0];for(let v of row.D)ends.push(ends.at(-1)+v);
let acc=0;for(let k=0;k<d;){let w=Math.min(d-k,760-mod(start+k+shift,760)),end=k+w,arc=0,n=0;
for(let j=0;j<6;j++){let l=Math.max(k,ends[j]),r=Math.min(end,ends[j+1]);if(r<=l)continue;let o=st[j];arc+=(r-l)/760*(o.first+o.a*((l+r)/2-ends[j])/760);n++;}
let mid=(k+end)/2,j=0;while(j<5&&mid>=ends[j+1])j++;let mv=st[j].first+st[j].a*(mid-ends[j])/760,diff=Math.abs(arc-mv*w/760);
a.n++;a.cross+=+(n>1);a.partial+=+(w<760);a.full+=+(w===760);a.crossFull+=+(n>1&&w===760);a.midAbs+=diff;a.midMax=Math.max(a.midMax,diff);if(n>1)a.midAbsCross+=diff;else a.crossResidual=Math.max(a.crossResidual,diff);
if(k===0&&w<760&&n===1){let o=st[j],fullFirst=o.first+o.a/2;a.partialFirstDifference+=Math.abs(arc-fullFirst*w/760);a.partialFirstN++;}
acc+=arc;k=end;}
a.arcResidual=Math.max(a.arcResidual,Math.abs(acc-sum(row.V)/760));
}
composed.push({shift,...keys[g],...a,midMAE:a.midAbs/a.n,crossMAE:a.midAbsCross/a.cross,firstMAE:a.partialFirstDifference/a.partialFirstN});
}
return {eps,C,counts:z.counts,base:totals[0],branchRanges:{fixed:eps.map((_,j)=>range(totals.slice(1).map(v=>v.fixed[j]))),free:eps.map((_,j)=>range(totals.slice(1).map(v=>v.free[j]))),sign:range(totals.slice(1).map(v=>v.sign)),cap:range(totals.slice(1).map(v=>v.cap)),exact:range(totals.slice(1).map(v=>v.exact)),anchor:range(totals.slice(1).map(v=>v.anchor))},minL:{n:quant.length,q:[0,.25,.5,.75,.9,1].map(p=>quant[Math.floor(p*(quant.length-1))]),witnessMax},sample,groups:keys.map((v,j)=>({...v,base:all[0][j],ranges:eps.map((_,k)=>range(all.slice(1).map(v=>v[j].free[k])))})),composed,branches:totals.slice(1),labels:branches.map(b=>b.label)};
}
console.log(JSON.stringify(audit(require('fs').readFileSync(process.argv[2],'utf8')),null,2));
