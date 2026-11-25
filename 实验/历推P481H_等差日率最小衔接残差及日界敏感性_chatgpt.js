// P481H actual V8 core; frozen P479B1 d4ae605b4f345152b7f598c1698abed303e5b8db; daily flags bypassed; Node CLI not independently run.
function audit(source){
const c=source.replace(/console\.log\(JSON\.stringify\(run\(\),null,2\)\);\s*$/,"return run();").replace("return {fields,keys,counts:","return {seq,cases,baseRows:base,allRows,branches,newCommon,pairs,counts:").replace("day=daily(mu,e.k,D,Math.round(e.t*760))","day=false").replace("relaxed=dailyRelax(mu,e.k,D,Math.round(e.t*760))","relaxed=false").replace("||baseStat.day!==1228||baseStat.relaxed!==1228","");
const z=new Function(c)(),{seq,cases,baseRows,allRows,branches}=z;
if(z.counts.truth!==186||z.counts.newPairs!==744||z.newCommon.filter(Boolean).length!==1492)throw Error("frozen");
const sum=a=>a.reduce((p,q)=>p+q,0),mod=(x,y)=>((x%y)+y)%y,tol=1e-10,C=2.5,eps=[0,1/760,.025,.05,.1,.2,.3,.5,1];
const groups=[];for(let lo of [724,820])for(let mode of ["raw","F","R","P"])groups.push({lo,mode});
const ids=groups.map(({lo,mode})=>cases.map((c,i)=>c.lo===lo&&c.mode===mode&&z.newCommon[i]?i:-1).filter(i=>i>=0));
function prepare(row,c,kind){
 let e=seq[c.i],start=Math.round(e.t*760),out=[];
 for(let j=0;j<6;j++){let d=row.D[j],v=row.V[j],q=e.k[j],r=d,phase=kind==="phase"?0:mod(start+(kind==="civilHalf"?380:0),760),n=0,S=0;
 while(r>0){let w=Math.min(r,760-phase);S+=n*w;n++;r-=w;phase=0;}
 start+=d;let m=d?v/d:0,sign=Math.sign(m)||1,dir=q*sign,rho=n>1?S/(d*(n-1)):0;
 let N=d?760n*BigInt(v)-BigInt(q)*BigInt(S):0n,B=d?760n*BigInt(d):1n;
 let u=Number(N)/Number(B),b=u+Math.max(0,n-1)*q/760;
 out.push({m:Math.abs(m),sign,dir,rho,fixed:!d||!m||!q||n===1,u,b,N,B,q,n,D:d,V:v,S});
 }return out;
}
function original(st){
 let sign=st.every(o=>o.u*o.sign>=-tol&&o.b*o.sign>=-tol),cap=st.every(o=>Math.max(Math.abs(o.u),Math.abs(o.b))<=C+tol);
 let exact=[true,true,true];for(let j=0;j<5;j++){let a=st[j],b=st[j+1];let end=a.N+BigInt(a.q)*BigInt(Math.max(0,a.n-1))*BigInt(a.D);let u=b.N;
 exact[0]&&=end*b.B===u*a.B;exact[1]&&=(end+BigInt(a.q)*BigInt(a.D))*b.B===u*a.B;exact[2]&&=end*b.B===(u-BigInt(b.q)*BigInt(b.D))*a.B;}
 return {gap:Math.max(...st.slice(0,5).map((a,j)=>Math.abs(a.b-st[j+1].u))),valid:sign&&cap,exact};
}
function project(lo,hi,o){
 let {m,sign,dir,rho,fixed}=o;
 if(sign<0)[lo,hi]=[-hi,-lo];lo=Math.max(lo,0);hi=Math.min(hi,C);
 if(lo>hi+tol||m>C+tol)return null;
 if(fixed){if(m<lo-tol||m>hi+tol)return null;return [sign*m,sign*m];}
 let amin=Math.max(0,(m-rho*C)/(1-rho)),amax=Math.min(C,m/(1-rho));
 if(dir>0)amax=Math.min(amax,m);else amin=Math.max(amin,m);
 lo=Math.max(lo,amin);hi=Math.min(hi,amax);
 if(lo>hi+tol)return null;let x=(m-(1-rho)*hi)/rho,y=(m-(1-rho)*lo)/rho;
 x=Math.max(0,x);y=Math.min(C,y);if(x>y+tol)return null;
 return sign<0?[-y,-x]:[x,y];
}
function reachable(st,e){let lo=-C,hi=C;for(let j=0;j<6;j++){let v=project(lo-(j?e:0),hi+(j?e:0),st[j]);if(!v)return false;[lo,hi]=v;}return true;}
function minimum(st){if(!reachable(st,C))return null;if(reachable(st,0))return 0;let l=0,h=C;for(let j=0;j<18;j++){let m=(l+h)/2;if(reachable(st,m))h=m;else l=m;}return h;}
const range=a=>[Math.min(...a),Math.max(...a)],quant=a=>{let b=a.slice().sort((a,b)=>a-b);return [0,.25,.5,.75,.9,1].map(p=>b[Math.floor(p*(b.length-1))]??null);};
let out={};
for(let kind of ["phase","civil","civilHalf"]){
let models=[baseRows,...allRows],all=[],minL=[],sample=null,exact=[0,0,0],anchorL=[];
for(let [mi,rows] of models.entries()){
let gs=[];for(let [g,ix] of ids.entries()){
let fixed=eps.map(()=>0),free=eps.map(()=>0),origValid=0,origExact=[0,0,0],anchorExact=0,anchorOne=0;
for(let i of ix){
 let st=prepare(rows[i],cases[i],kind),o=original(st);origValid+=+o.valid;o.exact.forEach((v,j)=>origExact[j]+=+v);
 let e=seq[cases[i].i],l=st[e.l],p=st[e.p],N=BigInt(l.n-1),D=BigInt(l.D),S=BigInt(l.S),V=BigInt(l.V),P=BigInt(p.D),W=BigInt(p.V);
 if(l.n>=2){let coeff=e.ty?S:D*N-S;anchorExact+=+(W*coeff===V*N*P);}else anchorOne++;
 for(let [j,t] of eps.entries()){fixed[j]+=+(o.valid&&o.gap<=t+tol);free[j]+=+reachable(st,t);}
 if(mi===0){let mn=minimum(st);if(mn!==null)minL.push(mn);if(kind==="civil"&&cases[i].mode==="raw"&&cases[i].i===19)sample={case:cases[i],fixedGap:o.gap,minGap:mn,st:st.map(({N,B,...s})=>s)};}
}
gs.push({fixed,free,origValid,origExact,anchorExact,anchorOne});
}
all.push(gs);
}
const totals=all.map(gs=>({fixed:eps.map((_,j)=>sum(gs.map(g=>g.fixed[j]))),free:eps.map((_,j)=>sum(gs.map(g=>g.free[j]))),origValid:sum(gs.map(g=>g.origValid)),origExact:[0,1,2].map(j=>sum(gs.map(g=>g.origExact[j]))),anchorExact:sum(gs.map(g=>g.anchorExact))}));
out[kind]={base:totals[0],fixedRange:eps.map((_,j)=>range(totals.slice(1).map(v=>v.fixed[j]))),freeRange:eps.map((_,j)=>range(totals.slice(1).map(v=>v.free[j]))),origExactSum:[0,1,2].map(j=>sum(totals.slice(1).map(v=>v.origExact[j]))),anchorExactSum:sum(totals.slice(1).map(v=>v.anchorExact)),minL:{n:minL.length,quant:quant(minL)},sample,groups:groups.map((g,j)=>({...g,n:ids[j].length,base:all[0][j],freeRange:eps.map((_,k)=>range(all.slice(1).map(v=>v[j].free[k])))})),branches:all.slice(1)};
}
return {eps,C,counts:z.counts,labels:branches.map(b=>b.label),out};
}
console.log(JSON.stringify(audit(require('fs').readFileSync(process.argv[2],'utf8')),null,2));
