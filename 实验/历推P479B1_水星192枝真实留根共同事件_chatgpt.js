// P479A: actual V8 derived P478 core; Node CLI not independently run.
// P478 actual V8 core, P477 functions reused; Node CLI not independently run.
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

const seq=make(-1,true,false),nomD=[16+715/760,12,9,6,3,11],nomV=[33+715/760,17,9,4,0,-6],C=4441519/12160;
const sum=a=>a.reduce((s,x)=>s+x,0),wrap=x=>mod(x+180,360)-180,sun=t=>mod(270+360*(mod(t-frac,Y)-sol(t))/Y,360);
const ns=seq.map(e=>({D:e.ty?nomD.slice().reverse():nomD.slice(),V:e.ty?nomV.slice().reverse():nomV.slice(),sd:Array(6).fill(0),sv:Array(6).fill(0),od:Array(6).fill(0),ov:Array(6).fill(0)}));
for(let i=1;i<seq.length;i++){
let j=i-1,e=seq[i],prev=seq[j],sg=e.ty===1?-1:1;
let f=sg*(sol(e.t)-sol(e.t+sum(e.D.slice(0,e.f)))),g=sg*(sol(prev.t+sum(prev.D.slice(0,prev.f)))-sol(prev.t+sum(prev.D.slice(0,5))));
ns[i].sv[0]+=f;ns[j].sd[5]+=f;ns[i].sd[e.f]+=f;ns[j].sd[prev.f]-=g;ns[j].sv[5]-=g;ns[i].sv[e.f]-=g;
ns[i].ov[0]+=f;ns[j].od[5]+=f;
}
const cases=[];
for(const [lo,hi] of [[724,762],[820,839]])for(const mode of ["raw","F","R","P"])for(let i=0;i<seq.length-1;i++)if(seq[i].t<jdate(hi+1)&&seq[i+1].t>jdate(lo))cases.push({lo,mode,i});
const modes=["raw","F","R","P"];
function perm(s){return s.length===0?[""]:[...s].flatMap((x,i)=>perm(s.slice(0,i)+s.slice(i+1)).map(y=>x+y));}
function stage(i,order,solar,rsgn,hard){
const e=seq[i],n=ns[i],D=e.D.slice(),V=e.V.slice(),{f,s,l,ty}=e,r=ty?0:5;
let spill=0,maxTRes=0;
for(const op of order){
 if(op==="S"){const sd=solar==="oldSparse"?n.od:n.sd,sv=solar==="oldSparse"?n.ov:n.sv;for(let j=0;j<6;j++){D[j]+=sd[j];V[j]+=sv[j];}}
 if(op==="R")V[f]+=rsgn*2*(V[r]-n.V[r]);
 if(op==="T"){let before=D[s]+D[l],delta=V[f]-n.V[f];D[s]+=delta;if(D[s]<0){spill=-D[s];D[s]=0;D[l]-=spill;}maxTRes=Math.max(maxTRes,Math.abs(D[s]+D[l]-before-delta));}
 if(op==="L")V[l]+=D[s]-n.D[s];
}
let fastBefore=D[f];if(hard)D[f]=n.D[f];
return {D,V,spill,maxTRes,fastBefore};
}
function evaluate(c,b){
let e=seq[c.i],D=b.D.map(x=>Math.round(x*760)),V=b.V.map(x=>Math.round(x*760));
let zeroStay=D[e.s]===0&&V[e.s]===0,wrongArc=V.some((x,j)=>j===e.s?x!==0:j===(e.ty?0:5)?x>=0:x<=0);
if(D.some(x=>x<=0)||wrongArc)return {valid:false,zeroStay,wrongArc,negativeDuration:D.some(x=>x<0),spill:b.spill>0,fastBefore:b.fastBefore};
try{D=alloc(D,c.mode);}catch{return {valid:false,zeroStay,wrongArc,negativeDuration:D.some(x=>x<0),spill:b.spill>0,allocationFailure:true,fastBefore:b.fastBefore};}
const mu=V.map((x,j)=>x/D[j]),cont=ok(mu,e.k),day=daily(mu,e.k,D,Math.round(e.t*760)),gap=seq[c.i+1].t-e.t-sum(D)/760,end=wrap(sun(e.t)+sum(V)/760*360/C-sun(seq[c.i+1].t));
return {valid:true,cont,day,gap,end,fastFixed:D[e.f]===12*760,spill:b.spill>0,fastBefore:b.fastBefore,stayD:D[e.s]/760,fastV:V[e.f]/760,D,V};
}
function allocZero(D,mode){const b=[0];D.forEach(x=>b.push(b.at(-1)+x));let total=b.at(-1),whole=Math.floor(total/760)*760,z=D.slice();if(mode==="raw")return z;
if(mode==="F")z=D.map((_,i)=>(Math.floor(b[i+1]/760)-Math.floor(b[i]/760))*760);
if(mode==="R")z=D.map((_,i)=>(Math.ceil((b[i+1]-total)/760)-Math.ceil((b[i]-total)/760))*760);
if(mode==="P"){z=D.map(x=>Math.floor(x/760)*760);for(let i=0;i<D.length;i+=2){let j=Math.min(i+2,D.length),target=(Math.floor(b[j]/760)-Math.floor(b[i]/760))*760,cur=z.slice(i,j).reduce((a,b)=>a+b,0),ix=Array.from({length:j-i},(_,h)=>i+h).sort((a,b)=>(D[b]%760)-(D[a]%760)||a-b);for(let h=0;h<(target-cur)/760;h++)z[ix[h]]+=760;}}
z[z.length-1]+=total-whole;if(z.reduce((a,b)=>a+b,0)!==total||z.some(x=>x<0))throw Error("alloc");return z;}
function dailyRelax(mu,q,D,start,cap=16){
let [lo,hi]=[-cap,cap];
for(let j=0;j<mu.length;j++){if(D[j]===0){lo=-cap;hi=cap;continue;}let m=mu[j],k=q[j],d=D[j],w=[],rem=d,phase=mod(start,760);while(rem){let n=Math.min(rem,760-phase);w.push(n);rem-=n;phase=0;}start+=d;
let poly=[[lo,-cap],[hi,-cap],[hi,cap],[lo,cap]],cons=[];
if(m===0||k===0)cons=[[1,0,m],[-1,0,-m],[0,1,m],[0,-1,-m]];
else {if(m>0)cons.push([-1,0,0],[0,-1,0]);else cons.push([1,0,0],[0,1,0]);let a=w[0]/d,b=w.at(-1)/d;
if(w.length===1)cons.push([1,0,m],[-1,0,-m],[0,1,m],[0,-1,-m]);
else if(k>0)cons.push([1,-1,0],[1-b,b,m],[-a,-(1-a),-m]);else cons.push([-1,1,0],[a,1-a,m],[-(1-b),-b,-m]);}
for(const [a,b,c] of cons){poly=clip(poly,a,b,c);if(!poly.length)break;}if(!poly.length)return false;lo=Math.min(...poly.map(p=>p[1]));hi=Math.max(...poly.map(p=>p[1]));}return true;}

function evaluateZero(c,b){
 const e=seq[c.i],D0=b.D.map(x=>Math.round(x*760)),V=b.V.map(x=>Math.round(x*760)),s=e.s;
 let D=D0.slice(),zeroBefore=D[s]===0,invalidPre=D.some((x,j)=>x<0||(j!==s&&x===0)),wrongArc=V.some((x,j)=>j===s?x!==0:j===(e.ty?0:5)?x>=0:x<=0);
 if(invalidPre||wrongArc)return {valid:false,zeroBefore,invalidPre,wrongArc};
 try{D=allocZero(D,c.mode);}catch{return {valid:false,zeroBefore,allocationFailure:true};}
 if(D.some((x,j)=>x<0||(j!==s&&x===0))||D0[s]===0&&D[s]!==0)return {valid:false,zeroBefore,allocationFailure:true};
 const mu=V.map((x,j)=>D[j]===0?0:x/D[j]),cont=ok(mu,e.k),day=daily(mu,e.k,D,Math.round(e.t*760)),relaxed=dailyRelax(mu,e.k,D,Math.round(e.t*760)),gap=seq[c.i+1].t-e.t-sum(D)/760,end=wrap(sun(e.t)+sum(V)/760*360/C-sun(seq[c.i+1].t));
 let stayStart=e.t+sum(D.slice(0,s))/760,stayEnd=stayStart+D[s]/760;
 return {valid:true,cont,day,relaxed,zeroBefore,zero:D[s]===0,gap,end,stayStart,stayEnd,stayMid:(stayStart+stayEnd)/2,D,V};
}
const base=cases.map(c=>evaluateZero(c,stage(c.i,"L","oldSparse",-1,false))),oldBase=cases.map(c=>evaluate(c,stage(c.i,"L","oldSparse",-1,false)));
const fail=base.map((x,i)=>!x.cont?i:-1).filter(i=>i>=0),dayfail=base.map((x,i)=>!x.day?i:-1).filter(i=>i>=0),ix=cases.map((_,i)=>i);
const oldCommon=ix.map(()=>true),newCommon=ix.map(()=>true),branches=[],allRows=[];
const baseStat={n:ix.length,valid:base.filter(x=>x.valid).length,cont:base.filter(x=>x.cont).length,day:base.filter(x=>x.day).length,relaxed:base.filter(x=>x.relaxed).length};
if(baseStat.n!==1492||baseStat.valid!==1492||baseStat.cont!==1346||baseStat.day!==1228||baseStat.relaxed!==1228)throw Error("baseline");
function agg(xs,idx){
 const r={n:idx.length,valid:0,cont:0,day:0,relaxed:0,zero:0,zeroCont:0,zeroDay:0,zeroRelaxed:0,allocationFailure:0,invalidPre:0,wrongArc:0,gap:0,end:0,stayShift:0};
 for(const i of idx){let x=xs[i];r.allocationFailure+=+!!x.allocationFailure;r.invalidPre+=+!!x.invalidPre;r.wrongArc+=+!!x.wrongArc;if(!x.valid)continue;
 r.valid++;r.cont+=+x.cont;r.day+=+x.day;r.relaxed+=+x.relaxed;r.zero+=+x.zero;r.zeroCont+=+(x.zero&&x.cont);r.zeroDay+=+(x.zero&&x.day);r.zeroRelaxed+=+(x.zero&&x.relaxed);r.gap+=Math.abs(x.gap);r.end+=Math.abs(x.end);r.stayShift+=Math.abs(x.stayMid-base[i].stayMid);}
 for(let k of ["gap","end","stayShift"])r[k]=r.valid?r[k]/r.valid:null;
 return r;
}
for(const solar of ["oldSparse","newDual"])for(const rsgn of [-1,1])for(const hard of [false,true])for(const order of perm("SLRT")){
 const label=[solar,rsgn,hard?"finalFixed":"stageOnly",order].join("/"),stages=seq.map((_,i)=>stage(i,order,solar,rsgn,hard));
 const old=cases.map(c=>evaluate(c,stages[c.i])),next=cases.map(c=>evaluateZero(c,stages[c.i]));
 let oldValid=0,oldCont=0,oldDay=0,regressed=0,changedExisting=0,recovered=[];
 for(let i of ix){oldCommon[i]&&=old[i].valid;newCommon[i]&&=next[i].valid;oldValid+=+old[i].valid;oldCont+=+!!old[i].cont;oldDay+=+!!old[i].day;
 if(old[i].valid){if(!next[i].valid)regressed++;else if(old[i].cont!==next[i].cont||old[i].day!==next[i].day||old[i].D.some((d,j)=>d!==next[i].D[j]))changedExisting++;}
 if(!old[i].valid&&next[i].valid)recovered.push(i);}
 const result={label,oldValid,oldCont,oldDay,regressed,changedExisting,recovered:agg(next,recovered),all:agg(next,ix),failed146:agg(next,fail),failed264:agg(next,dayfail),raw:agg(next,ix.filter(i=>cases[i].mode==="raw"))};
 branches.push(result);allRows.push(next);
}
const oi=ix.filter(i=>oldCommon[i]),ni=ix.filter(i=>newCommon[i]);
for(let j=0;j<branches.length;j++){branches[j].oldCommon=agg(allRows[j],oi);branches[j].newCommon=agg(allRows[j],ni);}


const packs=[[724,20,264,877980.2355657466,160610791.30382645,"bmq4h6m0rsd9khva3gssbpomk6dbm0r7pu3ncad5c2mbbt6qirn8wlriaoryl7uc32s4stvrdbg6fzmultqwgju7bepsaocvlyzc9tsw4tjeeh57k0ng5u31eca5oto42om7mevc7gtgpt0zflt8ino0lu99clf4gnmtwph4mh5bwktrqsb7gss9feop6ub9bm33xhm48qmsm39bdftpurdvi3vaccpl1uaabew43clxbrs9l59ak2t6eqb3jf3b61ql1u6sbt74r4m2qsqwjqd9jes7np97kl3bs3rk4u0ncna5qmmh5tgchs3868qqdoiolikc4qsf4tr1dq16ugn0itx0fik6jjoyvodtm5mc88t47tceewx7xvnn2u6gdfn50nneyoxdmewc1ftjusr1g1v8uxo8muajc0842gmebpy7mafbmotpprxwhai9rhp05ub0bdo3uxlx9r4xlopazathgqxoimbankpy8u8zbge49glvqs84kkda3wsscpubjvpbedqy0u4lc2y53um6bt2xivi8xdrjmovxkycbworvntx7d1c65omnftoegqt7ewpwnodklr4c4tso0tlje6e79sn8fu1oeig5s0o7boj9m8nc3mt9kt44fbc89dnsyu8pcom4hbmurpbkmctbtttlssfkghr967ogpub8bl93udm2nqgdlzoba7tk9rjahtka4dpctuakba03wnlt5rmel61ajgt4xqh0j49axxqbou7eblf4i7lwqsmaju79kds94pedkatbksraku1qcdk5ggm9xtd6hyr89mqucolil9dbyos5ytssdhf6lzmuwtv2fox6mrp2eoczlxbc2tsv9tf0emz7opng9u5edkr52unhiot1m9fby0td6suofrs8m7o1cua5c1f416mdrps0m77bkctkts2pgzr9iqoroub5ban3pxltwqynlo5ayateqr3fiapaejpobu9ibas42dlrcs2skkta2jsqcq04jl4b6sqolu5gbum4ujm0asywj0g8z7rm4p0bkoobq2rmhtyicrg5vimgdtlpgxw7ieq14oevlivbzhsfltnjdvu6znn0tu06eou5veoaqogvm27bzqt28t74f2o81unn7u81crj4homvbp6am79bq2teqsjrg7z8y5o9kub3bki3ram0yq9ylxyb8ztgkrojhi89vap3ouarb5s3qklpdrgcl6raiyt3hqmvit6apiq23u7zbe549qlr0shijxg9l0sa0pjsk0lbdlr15u2sc5f57qm49t9ui3s8bgqwoooskzzbshrwotufd6t6bemnctsxfwk6r3p78ocolpibxvsmzthfed67fjn9ju47dqj55nnknop4m3jbu9t68sy5fhp8dgnu2u9oc3b40nmdppm2m3jbhrtfhs7cgov99uoj5ub8b8m3lvlrcqsblliavkt9yr92i0ga6tpfxu9y"],[820,626,750,2442743.3178013833,1685435347.7290492,"bq33knlxwpfglglawesqoscfg068ncnxaubbara323l98qkyl25acfso6rfeh9y9j3orpuadajv37ul2jrqmk5n9k2s65qcrijcab1ppou6yayc3vyl8dsplirw8k1r8jpaojo4avxqncu0ybtz4x8loitfigu577cproojgkjzb71rgjtricy462lm9gtwjem25m7o1jodil63b9hs4gtd4e4h75nmviu67ckb44jmivow0lfxb30skiss2f9982ongsuahb4u36fligpwelb8anpsq1rz8ggp8y8o6zub3aiu2zkl2br34knt9y8sfzqzahrd9tbp3ru96aly3eol1ms6mjjl92nrqvpvyiziaj1q25u4ub8i495lcjt1uhxb7yaqkqox5k0zb06qyetxjc7d5bmlu8tnofua6hbozdodvkt0b7jrputm2dem6i3mhgu1bdlx4uon9yoihl93b4rs9qt4yek97imn2ou8lbsq3ksly7pa1lcoau5sl7sgqfp98e7nowub9apy2ygl73qejl0sabgskrrkrgyr9a7oinuanaf4319kyerknk6v9jws56qini8ha2vpgbu7karn3o4l3dskxitz8jdr8bpfyjeaap4qe9u21bk94n0lhatcah0e7adpv7omekbcb1kr7xtt8cnc5rxm1ptujetb5q9o5yocskymb4xrwftfodum6wjmoru54cpm46vmlmortladazjsdtsvnez77tzn9jua2"]];
const truth=[];
for(const [lo,first,last,s1,s2,pack] of packs){
 let z=0,c1=0,c2=0;
 for(let i=first;i<=last;i+=2){
 if(seq[i].ty!==1||seq[i-1].ty!==0)throw Error("type");
 const t=seq[i].t,v=Array.from({length:4},(_,j)=>(parseInt(pack.slice(z+3*j,z+3*j+3),36)-23000)/1000);z+=12;
 if(!(v[1]<v[0]&&v[0]<v[2]&&v[3]>0))throw Error("truth");
 truth.push({lo,i,t,ct:t+v[0],l:t+v[1],r:t+v[2],arc:v[3]});c1+=t;c2+=t*i;
 }
 if(z!==pack.length||Math.abs(c1-s1)>1e-6||Math.abs(c2-s2)>1e-3)throw Error("anchor");
}
const lookup=new Map(cases.map((x,i)=>[x.lo+"/"+x.mode+"/"+x.i,i]));
const pairs=[];
for(const t of truth)for(const mode of modes){
 const j=lookup.get(t.lo+"/"+mode+"/"+(t.i-1)),k=lookup.get(t.lo+"/"+mode+"/"+t.i);
 if(j!==undefined&&k!==undefined)pairs.push({...t,mode,j,k,old:oldCommon[j]&&oldCommon[k],new:newCommon[j]&&newCommon[k]});
}
const groups={};
for(const lo of [724,820])for(const mode of modes)for(const mask of ["old","new"])groups[lo+"/"+mode+"/"+mask]=pairs.filter(t=>t.lo===lo&&t.mode===mode&&t[mask]);
const mean=a=>a.length?sum(a)/a.length:null;
const corr=(a,b)=>{if(a.length<2)return null;let x=mean(a),y=mean(b),u=a.map(v=>v-x),v=b.map(v=>v-y),q=Math.sqrt(sum(u.map(z=>z*z))*sum(v.map(z=>z*z)));return q>1e-12?sum(u.map((z,i)=>z*v[i]))/q:null;};
const fields=["n","left","right","midSpan","strict","arc","leftInterval","rightInterval","biasL","biasR","gap","rSpan","rStrict","rArc","rInternal","zeroPairs","bothCont","bothDay","bothRelax"];
function metrics(xs,ps){
 const arr=ps.map(t=>{
 const l=xs[t.j],r=xs[t.k];if(!l.valid||!r.valid)throw Error("common invalid");
 const span=r.stayMid-l.stayMid,rd=t.r-t.l,strict=(l.D[5]+r.D[0])/760,arc=-(l.V[5]+r.V[0])/760*360/C,dist=(v,a,b)=>Math.max(a-v,0,v-b);
 return [l.stayMid-t.l,r.stayMid-t.r,span-rd,strict-rd,arc-t.arc,dist(t.l,l.stayStart,l.stayEnd),dist(t.r,r.stayStart,r.stayEnd),seq[t.i].t-seq[t.i-1].t-sum(l.D)/760,span,strict,arc,rd,t.arc,+!!(l.zero||r.zero),+(l.cont&&r.cont),+(l.day&&r.day),+(l.relaxed&&r.relaxed)];
 });
 const col=i=>arr.map(x=>x[i]),mae=i=>mean(col(i).map(Math.abs));
 return [arr.length,mae(0),mae(1),mae(2),mae(3),mae(4),mean(col(5)),mean(col(6)),mean(col(0)),mean(col(1)),mae(7),corr(col(8),col(11)),corr(col(9),col(11)),corr(col(10),col(12)),corr(col(8),col(10)),sum(col(13)),sum(col(14)),sum(col(15)),sum(col(16))];
}
const keys=Object.keys(groups),score=xs=>keys.map(k=>metrics(xs,groups[k]));
const rows=branches.map((b,j)=>[b.label,score(allRows[j])]),baseScores=score(base);
const stats=keys.map((_,i)=>fields.map((_,j)=>{const z=rows.map(r=>r[1][i][j]).filter(Number.isFinite);return z.length?[Math.min(...z),Math.max(...z)]:null;}));
return {fields,keys,counts:{truth:truth.length,pairs:pairs.length,oldPairs:pairs.filter(x=>x.old).length,newPairs:pairs.filter(x=>x.new).length},truth,base:baseScores,stats,rows};

}
console.log(JSON.stringify(run(),null,2));
