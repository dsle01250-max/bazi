// Actual V8 function executed in this round; Node entry not independently executed.
function run(){
const U=3040,Y=1110343/U,C=4441519/12160,P=35227972/304000,T=(1110343+136.78)/U,N=96961740n,S=1110343n,mod=(a,b)=>((a%b)+b)%b, sum=a=>a.reduce((s,x)=>s+x,0),mean=a=>sum(a)/a.length,abs=Math.abs;
const frac=Number(N*S%3040n)/3040,A=[0,-2353,-4198,-5588,-6564,-7152,-7366,-7152,-6564,-5588,-4198,-2353,0,2353,4198,5588,6564,7152,7366,7152,6564,5588,4198,2353,0].map(x=>x/U),kn=A.map((a,i)=>i*Y/24+a);
const sol=t=>{const z=mod(t-frac,Y);let i=0;while(i<23&&kn[i+1]<=z)i++;return A[i]+(A[i+1]-A[i])*(z-kn[i])/(kn[i+1]-kn[i]);};
const sun=t=>mod(270+360*(mod(t-frac,Y)-sol(t))/Y,360),wrap=x=>mod(x+180,360)-180;
const rs=[643,585,501,391,255,93],c=2*rs[1]-rs[0]-rs[2],B=[0,...Array.from({length:4},(_,i)=>(rs[i]+rs[i+1])/2+c/4)];B[0]=2*rs[0]-B[1];B.push(2*rs[4]-B[4]);B.push(2*rs[5]-B[5]);
function G(x){x=mod(x,T);let i=Math.floor(x/(T/4)),z=x-i*T/4;if(i%2)z=T/4-z;const j=Math.min(5,Math.floor(z/(T/24))),u=(z-j*T/24)/(T/24);return (sum(rs.slice(0,j))+B[j]*u+(B[j+1]-B[j])*u*u/2)*(i<2?1:-1);}
function jd(y,m,d){if(m<=2){y--;m+=12;}return Math.floor(365.25*(y+4716))+Math.floor(30.6001*(m+1))+d-1524.5;}
const epoch=jd(723,12,18)-108.95/360;
const DD=[[16+715/760,12,9,6,3,11],[11,3,6,9,12,16+715/760]],VV=[[33+715/760,17,9,4,0,-6],[-6,0,4,9,17,33+715/760]],K=[286/287,286/287,495/194,496/195,497/196,498/197,500/198,498/198,497/196,496/195,493/194,286/287,286/287],id=[{f:1,s:4,l:3,r:5},{f:4,s:1,l:2,r:0}];
const ev=[],D0=N*S/3040n;
for(let n=N-3n;n<N+123n;n++){const dn=n*S/3040n,lim=Number((n+1n)*S/3040n-dn),O=Number(n*13678n%111037975n)/304000;let first=Number((35227972n-dn*304000n%35227972n)%35227972n)/304000;let ty=Number(first>=P/2),x=first-ty*P/2;while(x<lim){ev.push({p:Number(dn-D0)+x,x:x-O,ty});x+=P/2;ty=1-ty;}}
function prefix(a){let b=[0];for(const v of a)b.push(b.at(-1)+v);return b;}
function perms(a){return a.length===0?[""]:a.flatMap((v,i)=>perms(a.filter((_,j)=>j!==i)).map(s=>v+s));}
const orders=perms(["S","L","R","T"]);
function make(mode,sg,extra,pol){
 const e=ev.map(z=>{const k=mode==="split"?K[6*z.ty]:K[0],c=G(z.x)*k/760,t=z.p+c+sol(z.p+c),ph=z.x+t-z.p,nom=DD[z.ty],bb=prefix(nom).map((v,i)=>sg*G(ph+v)*K[z.ty*6+i]/760),d=bb.slice(1).map((v,i)=>v-bb[i]),q=id[z.ty],D=nom.map((v,i)=>v+(i===q.f?0:d[i])),V=VV[z.ty].map((v,i)=>v+(v===0?0:d[i]));return {...z,t,D,V,d,bd:prefix(D),sd:Array(6).fill(0),sv:Array(6).fill(0)};});
 // Same P466 signed solar index convention. Optional stay/retro extension is a new diagnostic, not a textual reconstruction.
 for(let i=1;i<e.length;i++){let a=e[i],b=e[i-1],fo=id[a.ty].f,fi=id[b.ty].f,s=pol*(a.ty===1?-1:1),f=s*(sol(a.t)-sol(a.t+a.bd[fo])),g=s*(sol(b.t+b.bd[fi])-sol(b.t+b.bd[5]));a.sv[0]+=f;b.sd[5]+=f;a.sd[fo]+=f;b.sd[fi]-=g;b.sv[5]-=g;a.sv[fo]-=g;}
 if(extra)for(const a of e){const q=id[a.ty],s=pol*(a.ty===1?-1:1);a.sd[q.s]+=s*(sol(a.t+a.bd[q.s+1])-sol(a.t+a.bd[q.s]));a.sv[q.r]+=s*(sol(a.t+a.bd[q.r+1])-sol(a.t+a.bd[q.r]));}
 return e;
}
function apply(a,order,fix){
 const q=id[a.ty],D=a.D.slice(),V=a.V.slice(),nom=DD[a.ty],arc=VV[a.ty],init=sum(D)-sum(V);let ledger=init,L=0,R=0,J=0,clip=0,fixDelta=0;
 for(const op of order){
  if(op==="S"){for(let i=0;i<6;i++){D[i]+=a.sd[i];V[i]+=a.sv[i];}ledger+=sum(a.sd)-sum(a.sv);}
  if(op==="L"){L=D[q.s]-nom[q.s];V[q.l]+=L;ledger-=L;}
  if(op==="R"){R=-2*(V[q.r]-arc[q.r]);V[q.f]+=R;ledger-=R;}
  if(op==="T"){J=V[q.f]-arc[q.f];D[q.s]+=J;ledger+=J;if(D[q.s]<0){clip=-D[q.s];D[q.s]=0;D[q.l]-=clip;}}
 }
 if(fix){fixDelta=nom[q.f]-D[q.f];D[q.f]+=fixDelta;ledger+=fixDelta;}
 const valid=D.every((v,i)=>v>=-1e-9&&(v>1e-9||abs(V[i])<1e-9)&&Math.sign(V[i])===Math.sign(arc[i]));
 return {D,V,valid,L,R,J,clip,fixDelta,ledger,res:abs(sum(D)-sum(V)-ledger)};
}
const windows=[[724,762],[820,839]],out=[],detail=[],maxima={ledger:0},comm={tests:0,RT:0,TL:0};
 // Integer-tick exact local commutator tests, away from clipping: 5^3 cases.
 for(const a of [-2,-1,0,1,2])for(const r of [-2,-1,0,1,2])for(const l of [-2,-1,0,1,2]){const RT=(l+a-2*r)-(l+a),TL=(l+a)-l;comm.RT=Math.max(comm.RT,abs(RT+2*r));comm.TL=Math.max(comm.TL,abs(TL-a));comm.tests++;}
 for(const [mode,sg] of [["split",1],["same",-1]])for(const extra of [false,true])for(const pol of [1,-1]){
 const e=make(mode,sg,extra,pol);
 for(const order of orders)for(const fix of [false,true]){
 const a=e.map(z=>apply(z,order,fix));const key=[mode,sg,extra?1:0,pol,order,fix?1:0].join("/");
 for(const [lo,hi] of windows){
 const start=jd(lo,1,1)-epoch,end=jd(hi+1,1,1)-epoch,ii=e.map((z,i)=>i).filter(i=>i>0&&i<e.length-1&&e[i].t<end&&e[i+1].t>start);
 const ok=ii.filter(i=>a[i].valid),gaps=ok.map(i=>e[i+1].t-e[i].t-sum(a[i].D)),ends=ok.map(i=>wrap(sun(e[i].t)+sum(a[i].V)*360/C-sun(e[i+1].t)));
 const res=Math.max(...ii.map(i=>a[i].res));maxima.ledger=Math.max(maxima.ledger,res);
 const row={key,lo,hi,n:ii.length,bad:ii.length-ok.length,gap:mean(gaps.map(abs)),end:mean(ends.map(abs)),dv:mean(ok.map(i=>abs(sum(a[i].D)-sum(a[i].V)))),fast:Math.max(...ok.map(i=>abs(a[i].D[id[e[i].ty].f]-12))),clip:ii.filter(i=>a[i].clip>1e-9).length,zero:ok.filter(i=>a[i].D[id[e[i].ty].s]<1e-9).length,ledger:res};out.push(row);
 if((order==="SLRT"||order==="SLTR"||order==="SRTL"||order==="LRTS")&&!extra&&pol===1){detail.push({key,lo,rows:ii.map(i=>({i,t:e[i].t,ty:e[i].ty,delta:e[i].d,solarD:e[i].sd,solarV:e[i].sv,D:a[i].D,V:a[i].V,valid:a[i].valid,L:a[i].L,R:a[i].R,J:a[i].J,clip:a[i].clip}))});}
 }
 }
 }
 return {anchors:ev.length,intervalError:Math.max(...ev.slice(1).map((z,i)=>abs(z.p-ev[i].p-P/2))),orders,comm,maxima,out,detail};
}
console.log(JSON.stringify(run()));
