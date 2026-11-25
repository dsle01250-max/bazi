// Executed V8 core; Node CLI not run.
function run(){
const U=3040,S=1110343,N=96961740,Y=S/U,epoch=1985484.1973611112,mod=(x,y)=>((x%y)+y)%y,frac=mod(N*S,U)/U;
const A=[0,-2353,-4198,-5588,-6564,-7152,-7366,-7152,-6564,-5588,-4198,-2353,0,2353,4198,5588,6564,7152,7366,7152,6564,5588,4198,2353,0].map(x=>x/U),knots=A.map((x,i)=>i*Y/24+x);
function sol(t){let x=mod(t-frac,Y),i=0;while(i<23&&x>knots[i+1])i++;return A[i]+(A[i+1]-A[i])*(x-knots[i])/(knots[i+1]-knots[i]);}
function jdate(y){let yy=y+4799;return 1+Math.floor((153*10+2)/5)+365*yy+Math.floor(yy/4)-32083-.5-epoch;}
function make(name,v){
const M=name==="M",R=M?35227972:177503012,d=M?13678:3053,rs=M?[643,585,501,391,255,93]:[255,231,198,156,105,45],dh=M?[16+715/760,12,9,6,3,11]:[41+719/760,171,12,v==="43"?43:42,8,10,v==="7"?7:6],vh=M?[33+715/760,17,9,4,0,-6]:[52+719/760,206,12,31,0,-5,-5],K=M?[286/287,286/287,495/194,496/195,497/196,498/197,500/198,498/198,497/196,496/195,493/194,286/287,286/287]:[797/209,791/209,515/156,515/137,515/92,515/86,515/84,515/83,515/84,515/86,515/92,515/137,515/156,797/209,797/209],ids=M?[[1,4,3],[4,1,2]]:[[1,4,3],[5,2,3]],qh=M?[22,-50,0,-76,0,-31]:[16/3,-9/5,0,-10,0,-9,15];
const P=R/(100*U),T=(S+d/100)/U,Q=T/4,L=T/24,c=2*rs[1]-rs[0]-rs[2],B=[0,...rs.slice(0,4).map((r,i)=>(r+rs[i+1])/2+c/4)];B[0]=2*rs[0]-B[1];B.push(2*rs[4]-B[4],0);B[6]=2*rs[5]-B[5];const cs=[0];rs.forEach(r=>cs.push(cs.at(-1)+r));
function G(x){x=mod(x,T);let i=Math.floor(x/Q),z=x-i*Q;if(i%2)z=Q-z;let j=Math.min(5,Math.floor(z/L)),u=(z-j*L)/L;return(cs[j]+B[j]*u+(B[j+1]-B[j])*u*u/2)*(i<2?1:-1);}
let ev=[],D0=Math.floor(N*S/U),h=dh.length;
for(let n=N-3;n<N+123;n++){let dn=Math.floor(n*S/U),lim=Math.floor((n+1)*S/U)-dn,O=mod(n*d,111037975)/(100*U),first=Number((BigInt(R)-(BigInt(dn)*BigInt(100*U))%BigInt(R))%BigInt(R))/(100*U),ty=+(first>=P/2),x=first-ty*P/2;
while(x<lim){let p=dn-D0+x,xx=x-O,cor=G(xx)*K[0]/760*(M?1:2),t=p+cor+sol(p+cor),D=ty?dh.slice().reverse():dh.slice(),V=ty?vh.slice().reverse():vh.slice(),nom=D.slice(),bd=[0];D.forEach(v=>bd.push(bd.at(-1)+v));let bb=bd.map((v,j)=>-G(xx+t-p+v)*K[ty*h+j]/760);
for(let j=0;j<h;j++){let delta=bb[j+1]-bb[j];D[j]+=delta;if(V[j]!==0)V[j]+=delta;}
let [f,s,l]=ids[ty];if(M)D[f]=nom[f];V[l]+=D[s]-nom[s];let k=ty?qh.slice().reverse().map(x=>-x):qh.slice();ev.push({t,D,V,k,ty});x+=P/2;ty=1-ty;}}
return ev;}
function alloc(D,mode){const b=[0];D.forEach(x=>b.push(b.at(-1)+x));let total=b.at(-1),whole=Math.floor(total/760)*760,z=D.slice();if(mode==="raw")return z;
if(mode==="F")z=D.map((_,i)=>(Math.floor(b[i+1]/760)-Math.floor(b[i]/760))*760);
if(mode==="R")z=D.map((_,i)=>(Math.ceil((b[i+1]-total)/760)-Math.ceil((b[i]-total)/760))*760);
if(mode==="P"){z=D.map(x=>Math.floor(x/760)*760);for(let i=0;i<D.length;i+=2){let j=Math.min(i+2,D.length),target=(Math.floor(b[j]/760)-Math.floor(b[i]/760))*760,cur=z.slice(i,j).reduce((a,b)=>a+b,0),ix=Array.from({length:j-i},(_,h)=>i+h).sort((a,b)=>(D[b]%760)-(D[a]%760)||a-b);for(let h=0;h<(target-cur)/760;h++)z[ix[h]]+=760;}}
z[z.length-1]+=total-whole;if(z.reduce((a,b)=>a+b,0)!==total||z.some(x=>x<=0))throw Error("alloc");return z;}
const tol=1e-10;
// Every stage imposes independent bounds on its left and right boundary; strict epsilon is a sufficient numerical witness.
function bounds(mu,q,eps){
let L=Array(mu.length+1).fill(-Infinity),H=Array(mu.length+1).fill(Infinity);
const low=(j,x)=>L[j]=Math.max(L[j],x),high=(j,x)=>H[j]=Math.min(H[j],x),fix=(j,x)=>{low(j,x);high(j,x);};
for(let j=0;j<mu.length;j++){let m=mu[j],k=q[j];if(m===0||k===0){fix(j,m);fix(j+1,m);continue;}for(let e of [j,j+1]){if(m>0)low(e,0);else high(e,0);}
if(k>0){high(j,m-eps);low(j+1,m+eps);}else{low(j,m+eps);high(j+1,m-eps);}}
return {L,H,bad:L.map((x,j)=>x>H[j]+tol?j:-1).filter(j=>j>=0)};}
function clip(poly,a,b,c){let o=[];for(let i=0;i<poly.length;i++){let p=poly[i],r=poly[(i+1)%poly.length],f=a*p[0]+b*p[1]-c,g=a*r[0]+b*r[1]-c;if(f<=tol)o.push(p);if((f<=tol)!==(g<=tol)){let t=f/(f-g);o.push([p[0]+t*(r[0]-p[0]),p[1]+t*(r[1]-p[1])]);}}return o;}
// Weighted daily rate model. Endpoints are first and last daily rates; require adjacent daily rates equal.
// A large finite speed bound is unnecessary on the continuous interval test, but is used here as a separately reported diagnostic.
function daily(mu,q,D,start,cap,eps=0){
let [lo,hi]=[-cap,cap],firstBad=-1;let history=[];
for(let j=0;j<mu.length;j++){let m=mu[j],k=q[j],d=D[j],w=[],rem=d,phase=mod(start,760);while(rem){let n=Math.min(rem,760-phase);w.push(n);rem-=n;phase=0;}start+=d;
let poly=[[lo,-cap],[hi,-cap],[hi,cap],[lo,cap]];
let cons=[];if(m===0||k===0)cons=[[1,0,m],[-1,0,-m],[0,1,m],[0,-1,-m]];
else {if(m>0)cons.push([-1,0,0],[0,-1,0]);else cons.push([1,0,0],[0,1,0]);
let a=w[0]/d,b=w.at(-1)/d;
if(w.length===1)cons.push([1,0,m],[-1,0,-m],[0,1,m],[0,-1,-m]);
else if(k>0)cons.push([1,-1,-eps],[1-b,b,m],[-a,-(1-a),-m]);
else cons.push([-1,1,-eps],[a,1-a,m],[-(1-b),-b,-m]);}
for(const [a,b,c] of cons){poly=clip(poly,a,b,c);if(!poly.length)break;}
if(!poly.length){firstBad=j;break;}
lo=Math.min(...poly.map(p=>p[1]));hi=Math.max(...poly.map(p=>p[1]));history.push([lo,hi]);}
return {ok:firstBad<0,firstBad,history};}
let groups=[],counterexamples=[],all={halves:0,stages:0,tests:0};const modes=["raw","F","R","P"];
for(const [name,v] of [["M","raw"],["V","raw"],["V","7"],["V","43"]]){
let ev=make(name,v);
for(const [lo,hi] of [[724,762],[820,839]]){
let es=ev.slice(0,-1).filter((e,i)=>e.t<jdate(hi+1)&&ev[i+1].t>jdate(lo));all.halves+=es.length;all.stages+=es.length*es[0].D.length;
for(const ver of name==="M"?["common"]:["new","old"])for(const mode of modes){
let g={name,v,lo,ver,mode,n:es.length,weak:0,strict:0,exactConstant:0,unresolved:0,daily4:0,daily16:0,dailyStrict16:0,firstConflict:{},dailyFirst:{},minGap:Infinity,maxGap:0};
for(const e of es){let D=alloc(e.D.map(x=>Math.round(x*760)),mode),V=e.V.map(x=>Math.round(x*760)),mu=V.map((x,i)=>x/D[i]),q=e.k.slice();if(ver==="old")q[e.ty?0:q.length-1]*=-1;
let weak=bounds(mu,q,0),strict=bounds(mu,q,1e-9);all.tests++;
if(!weak.bad.length){g.weak++;if(!strict.bad.length)g.strict++;else{
 // Resolve the degenerate equal-average case by propagating required constant stages.
 let k=q.slice(),r=weak,changed=true;while(changed&&!r.bad.length){changed=false;for(let i=0;i<k.length;i++){if(k[i]===0||mu[i]===0)continue;let forced=j=>Math.abs(r.L[j]-mu[i])<=tol&&Math.abs(r.H[j]-mu[i])<=tol;if(forced(i)||forced(i+1)){k[i]=0;changed=true;}}if(changed)r=bounds(mu,k,0);}
 if(!r.bad.length&&!bounds(mu,k,1e-9).bad.length)g.exactConstant++;else g.unresolved++;
 }}else{let j=weak.bad[0],gap=weak.L[j]-weak.H[j];g.firstConflict[j]=(g.firstConflict[j]||0)+1;g.minGap=Math.min(g.minGap,gap);g.maxGap=Math.max(g.maxGap,gap);
 if(counterexamples.length<12&&!counterexamples.some(r=>r.name===name&&r.v===v&&r.ver===ver&&r.ty===e.ty))counterexamples.push({name,v,ver,mode,ty:e.ty,t:e.t,j,left:mu[j-1],right:mu[j],qLeft:q[j-1],qRight:q[j],lower:weak.L[j],upper:weak.H[j],gap});}
 let d4=daily(mu,q,D,Math.round(e.t*760),4),d16=daily(mu,q,D,Math.round(e.t*760),16),ds=daily(mu,q,D,Math.round(e.t*760),16,1e-9);
 g.daily4+=+d4.ok;g.daily16+=+d16.ok;g.dailyStrict16+=+ds.ok;if(!d16.ok)g.dailyFirst[d16.firstBad]=(g.dailyFirst[d16.firstBad]||0)+1;
}
if(!Number.isFinite(g.minGap))g.minGap=null;groups.push(g);
}}}
let totals={};for(const g of groups){let key=g.name+"/"+g.v+"/"+g.ver;let r=totals[key]??={n:0,weak:0,strict:0,exactConstant:0,unresolved:0,daily4:0,daily16:0,dailyStrict16:0,firstConflict:{},dailyFirst:{}};for(const k of ["n","weak","strict","exactConstant","unresolved","daily4","daily16","dailyStrict16"])r[k]+=g[k];for(const k of ["firstConflict","dailyFirst"])for(const [j,n] of Object.entries(g[k]))r[k][j]=(r[k][j]||0)+n;}
return {all,totals,groups,counterexamples,notes:{eps:1e-9,tolerance:tol,cap:[4,16],units:"ancient degrees/day",windows:[[724,762],[820,839]]}};
}
console.log(JSON.stringify(run(),null,2));
