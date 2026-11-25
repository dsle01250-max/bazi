// Actual executed V8 function; Node CLI NOT_RUN.
function run(){
const U=3040,S=1110343,N=96961740,Y=S/U,epoch=1985484.1973611112,mod=(x,y)=>((x%y)+y)%y,frac=mod(N*S,U)/U;
const A=[0,-2353,-4198,-5588,-6564,-7152,-7366,-7152,-6564,-5588,-4198,-2353,0,2353,4198,5588,6564,7152,7366,7152,6564,5588,4198,2353,0].map(x=>x/U),knots=A.map((x,i)=>i*Y/24+x);
function sol(t){let x=mod(t-frac,Y),i=0;while(i<23&&x>knots[i+1])i++;return A[i]+(A[i+1]-A[i])*(x-knots[i])/(knots[i+1]-knots[i]);}
function jdate(y){let yy=y+4799;return 1+Math.floor((153*10+2)/5)+365*yy+Math.floor(yy/4)-32083-.5-epoch;}
function make(sg= -1,fix=true,transfer=true){
const R=35227972,d=13678,rs=[643,585,501,391,255,93],dh=[16+715/760,12,9,6,3,11],vh=[33+715/760,17,9,4,0,-6],K=[286/287,286/287,495/194,496/195,497/196,498/197,500/198,498/198,497/196,496/195,493/194,286/287,286/287],ids=[[1,4,3],[4,1,2]],qh=[22,-50,0,-76,0,-31];
const P=R/(100*U),T=(S+d/100)/U,Q=T/4,L=T/24,c=2*rs[1]-rs[0]-rs[2],B=[0,...rs.slice(0,4).map((r,i)=>(r+rs[i+1])/2+c/4)];B[0]=2*rs[0]-B[1];B.push(2*rs[4]-B[4],0);B[6]=2*rs[5]-B[5];const cs=[0];rs.forEach(r=>cs.push(cs.at(-1)+r));
function G(x){x=mod(x,T);let i=Math.floor(x/Q),z=x-i*Q;if(i%2)z=Q-z;let j=Math.min(5,Math.floor(z/L)),u=(z-j*L)/L;return(cs[j]+B[j]*u+(B[j+1]-B[j])*u*u/2)*(i<2?1:-1);}
let ev=[],D0=Math.floor(N*S/U),h=dh.length;
for(let n=N-3;n<N+123;n++){let dn=Math.floor(n*S/U),lim=Math.floor((n+1)*S/U)-dn,O=mod(n*d,111037975)/(100*U),first=Number((BigInt(R)-(BigInt(dn)*BigInt(100*U))%BigInt(R))%BigInt(R))/(100*U),ty=+(first>=P/2),x=first-ty*P/2;
while(x<lim){let p=dn-D0+x,xx=x-O,cor=G(xx)*K[0]/760,t=p+cor+sol(p+cor),D=ty?dh.slice().reverse():dh.slice(),V=ty?vh.slice().reverse():vh.slice(),nom=D.slice(),bd=[0];D.forEach(v=>bd.push(bd.at(-1)+v));let bb=bd.map((v,j)=>sg*G(xx+t-p+v)*K[ty*h+j]/760);
for(let j=0;j<h;j++){let delta=bb[j+1]-bb[j];D[j]+=delta;if(V[j]!==0)V[j]+=delta;}
let [f,s,l]=ids[ty];if(fix)D[f]=nom[f];if(transfer)V[l]+=D[s]-nom[s];let k=ty?qh.slice().reverse().map(x=>-x):qh.slice();ev.push({t,D,V,k,ty,f,s,l,p:ty?3:2});x+=P/2;ty=1-ty;}}
return ev;}
function alloc(D,mode){const b=[0];D.forEach(x=>b.push(b.at(-1)+x));let total=b.at(-1),whole=Math.floor(total/760)*760,z=D.slice();if(mode==="raw")return z;
if(mode==="F")z=D.map((_,i)=>(Math.floor(b[i+1]/760)-Math.floor(b[i]/760))*760);
if(mode==="R")z=D.map((_,i)=>(Math.ceil((b[i+1]-total)/760)-Math.ceil((b[i]-total)/760))*760);
if(mode==="P"){z=D.map(x=>Math.floor(x/760)*760);for(let i=0;i<D.length;i+=2){let j=Math.min(i+2,D.length),target=(Math.floor(b[j]/760)-Math.floor(b[i]/760))*760,cur=z.slice(i,j).reduce((a,b)=>a+b,0),ix=Array.from({length:j-i},(_,h)=>i+h).sort((a,b)=>(D[b]%760)-(D[a]%760)||a-b);for(let h=0;h<(target-cur)/760;h++)z[ix[h]]+=760;}}
z[z.length-1]+=total-whole;if(z.reduce((a,b)=>a+b,0)!==total||z.some(x=>x<=0))throw Error("alloc");return z;}
const eps=1e-9,tol=1e-10;
function bounds(mu,q,skip=-1,freeP=-1,freeStay=-1,flip=-1,margin=eps){
let L=Array(mu.length+1).fill(-Infinity),H=Array(mu.length+1).fill(Infinity);
const low=(j,x)=>L[j]=Math.max(L[j],x),high=(j,x)=>H[j]=Math.min(H[j],x),fix=(j,x)=>{low(j,x);high(j,x);};
for(let j=0;j<mu.length;j++){let m=mu[j],k=q[j]*(j===flip?-1:1);if(j===freeP||j===freeStay){ // relax constant direction and allow either monotone direction, handled outside by trying both
 k=j===freeP?1:1;
 }
 if(j===skip){if(m>0){low(j,0);low(j+1,0);}else if(m<0){high(j,0);high(j+1,0);}else{fix(j,0);fix(j+1,0);}continue;}
 if(m===0||k===0){fix(j,m);fix(j+1,m);continue;}for(let e of [j,j+1]){if(m>0)low(e,0);else high(e,0);}
if(k>0){high(j,m-margin);low(j+1,m+margin);}else{low(j,m+margin);high(j+1,m-margin);}}
return {L,H,bad:L.map((x,j)=>x>H[j]+tol?j:-1).filter(j=>j>=0)};}
const ok=(mu,q)=>!bounds(mu,q).bad.length;
function clip(poly,a,b,c){let o=[];for(let i=0;i<poly.length;i++){let p=poly[i],r=poly[(i+1)%poly.length],f=a*p[0]+b*p[1]-c,g=a*r[0]+b*r[1]-c;if(f<=tol)o.push(p);if((f<=tol)!==(g<=tol)){let t=f/(f-g);o.push([p[0]+t*(r[0]-p[0]),p[1]+t*(r[1]-p[1])]);}}return o;}
function daily(mu,q,D,start,cap=16){
let [lo,hi]=[-cap,cap];
for(let j=0;j<mu.length;j++){let m=mu[j],k=q[j],d=D[j],w=[],rem=d,phase=mod(start,760);while(rem){let n=Math.min(rem,760-phase);w.push(n);rem-=n;phase=0;}start+=d;
let poly=[[lo,-cap],[hi,-cap],[hi,cap],[lo,cap]],cons=[];
if(m===0||k===0)cons=[[1,0,m],[-1,0,-m],[0,1,m],[0,-1,-m]];
else {if(m>0)cons.push([-1,0,0],[0,-1,0]);else cons.push([1,0,0],[0,1,0]);let a=w[0]/d,b=w.at(-1)/d;
if(w.length===1)cons.push([1,0,m],[-1,0,-m],[0,1,m],[0,-1,-m]);
else if(k>0)cons.push([1,-1,0],[1-b,b,m],[-a,-(1-a),-m]);else cons.push([-1,1,0],[a,1-a,m],[-(1-b),-b,-m]);}
for(const [a,b,c] of cons){poly=clip(poly,a,b,c);if(!poly.length)break;}if(!poly.length)return false;lo=Math.min(...poly.map(p=>p[1]));hi=Math.max(...poly.map(p=>p[1]));}return true;}
function summary(xs){let y=xs.slice().sort((a,b)=>a-b);return {n:y.length,min:y[0]??null,mean:y.length?y.reduce((a,b)=>a+b,0)/y.length:null,median:y.length?y[Math.floor((y.length-1)/2)]:null,max:y.at(-1)??null};}
let groups=[],rows=[],variants={};
let ev=make();
for(const [lo,hi] of [[724,762],[820,839]])for(const mode of ["raw","F","R","P"]){
let es=ev.slice(0,-1).filter((e,i)=>e.t<jdate(hi+1)&&ev[i+1].t>jdate(lo)),g={lo,mode,n:es.length,baseline:0,dailyBaseline:0,failed:0,arcRepair:0,timeRepair:0,parallelArcRepair:0,conserveArc:0,conserveTime:0,flipFast:0,parallelNonconstant:0,leaveStayAlone:0,dailyArcRepair:0,dailyTimeRepair:0,dailyConserveArc:0,dailyConserveTime:0,releaseInterface:0},cost={arc:[],time:[],speed:[],parallelArc:[]};
for(const e of es){let D=alloc(e.D.map(x=>Math.round(x*760)),mode),V=e.V.map(x=>Math.round(x*760)),mu=V.map((x,i)=>x/D[i]),q=e.k,f=e.f,p=e.p,s=e.s,l=e.l,st=Math.round(e.t*760);let base=ok(mu,q);g.baseline+=+base;g.dailyBaseline+=+daily(mu,q,D,st);if(base)continue;
g.failed++;let gap=mu[p]-mu[f];if(gap<=0)throw Error("unexpected conflict");let da=Math.floor(D[f]*mu[p]-V[f]+1e-10)+1,dt=Math.floor(D[f]-V[f]/mu[p]+1e-10)+1,dp=Math.floor(V[p]-D[p]*mu[f]+1e-10)+1;
cost.arc.push(da);cost.time.push(dt);cost.speed.push(gap);cost.parallelArc.push(dp);
function check(d,v){let m=v.map((x,i)=>x/d[i]);return [ok(m,q),daily(m,q,d,st)];}
let va=V.slice();va[f]+=da;let r=check(D,va);g.arcRepair+=+r[0];g.dailyArcRepair+=+r[1];
let dd=D.slice();dd[f]-=dt;r=check(dd,V);g.timeRepair+=+r[0];g.dailyTimeRepair+=+r[1];
let vp=V.slice();vp[p]-=dp;g.parallelArcRepair+=+check(D,vp)[0];
let vc=va.slice();vc[l]-=da;r=check(D,vc);g.conserveArc+=+r[0];g.dailyConserveArc+=+r[1];
let dc=dd.slice();dc[s]+=dt;r=check(dc,V);g.conserveTime+=+r[0];g.dailyConserveTime+=+r[1];
g.flipFast+=+!bounds(mu,q,-1,-1,-1,f).bad.length;
let q1=q.slice(),q2=q.slice();q1[p]=1;q2[p]=-1;g.parallelNonconstant+=+(ok(mu,q1)||ok(mu,q2));
// Stay cannot vary monotonically with zero integral and nonnegative/nonpositive speed; release of this distant anchor cannot cure empty fast/parallel interval.
g.leaveStayAlone+=0;
// Remove exactly the shared endpoint equality by testing the two contiguous subchains.
let j=Math.max(f,p);g.releaseInterface+=+(ok(mu.slice(0,j),q.slice(0,j))&&ok(mu.slice(j),q.slice(j)));
rows.push({lo,mode,ty:e.ty,t:e.t,Df:D[f],Vf:V[f],Dp:D[p],Vp:V[p],gap,arcTicks:da,timeTicks:dt,parallelArcTicks:dp,arcRepair:check(D,va)[0],timeRepair:check(dd,V)[0],conserveArc:check(D,vc)[0],conserveTime:check(dc,V)[0]});}
groups.push({...g,cost:Object.fromEntries(Object.entries(cost).map(([k,v])=>[k,summary(v)]))});}
for(const [label,sg,fix,trans] of [["base",-1,true,true],["signFlip",1,true,true],["fastDayFree",-1,false,true],["noStayArcTransfer",-1,true,false]]){
let seq=make(sg,fix,trans),r={n:0,valid:0,continuous:0,daily:0,invalid:0};
for(const [lo,hi] of [[724,762],[820,839]])for(const mode of ["raw","F","R","P"]){let es=seq.slice(0,-1).filter((e,i)=>e.t<jdate(hi+1)&&seq[i+1].t>jdate(lo));for(const e of es){r.n++;let D=e.D.map(x=>Math.round(x*760)),V=e.V.map(x=>Math.round(x*760));if(D.some(x=>x<=0)||V.some((x,i)=>i===e.s?x!==0:i=== (e.ty?0:5)?x>=0:x<=0)){r.invalid++;continue;}try{D=alloc(D,mode);}catch{r.invalid++;continue;}r.valid++;let mu=V.map((x,i)=>x/D[i]);r.continuous+=+ok(mu,e.k);r.daily+=+daily(mu,e.k,D,Math.round(e.t*760));}}
variants[label]=r;}
let total={};for(const g of groups)for(const [k,v] of Object.entries(g))if(typeof v==="number"&&!["lo"].includes(k))total[k]=(total[k]||0)+v;
return {total,groups,variants,cost:{arc:summary(rows.map(r=>r.arcTicks)),time:summary(rows.map(r=>r.timeTicks)),speed:summary(rows.map(r=>r.gap)),parallelArc:summary(rows.map(r=>r.parallelArcTicks))},rows};
}
console.log(JSON.stringify(run(),null,2));
