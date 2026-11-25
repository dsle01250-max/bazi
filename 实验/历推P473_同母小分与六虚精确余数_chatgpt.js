// Actually executed V8 core; Node CLI not independently run.
function run(){
const U=3040,S=1110343,N=96961740,Y=S/U,epoch=1985484.1973611112;
const A=[0,-2353,-4198,-5588,-6564,-7152,-7366,-7152,-6564,-5588,-4198,-2353,0,2353,4198,5588,6564,7152,7366,7152,6564,5588,4198,2353,0].map(x=>x/U);
const knots=A.map((x,i)=>i*Y/24+x),mod=(x,y)=>((x%y)+y)%y,frac=mod(N*S,U)/U;
function sol(t){let x=mod(t-frac,Y),i=0;while(i<23&&x>knots[i+1])i++;return A[i]+(A[i+1]-A[i])*(x-knots[i])/(knots[i+1]-knots[i]);}
function jd(y){return Math.floor(365.25*(y+4799))+Math.floor(30.6001*14)+1-32083-0.5-epoch;} // verify Julian Jan1 formula below
// Standard Julian calendar JDN: a=1, y'=y+4799, m'=10, day=1
function jdate(y){let yy=y+4799;return 1+Math.floor((153*10+2)/5)+365*yy+Math.floor(yy/4)-32083-0.5-epoch;}
function make(name,varnt){
 const M=name==="M",R=M?35227972:177503012,d=M?13678:3053,rs=M?[643,585,501,391,255,93]:[255,231,198,156,105,45],
 dh=M?[16+715/760,12,9,6,3,11]:[41+719/760,171,12,varnt==="43"?43:42,8,10,varnt==="7"?7:6],
 vh=M?[33+715/760,17,9,4,0,-6]:[52+719/760,206,12,31,0,-5,-5],
 K=M?[286/287,286/287,495/194,496/195,497/196,498/197,500/198,498/198,497/196,496/195,493/194,286/287,286/287]:[797/209,791/209,515/156,515/137,515/92,515/86,515/84,515/83,515/84,515/86,515/92,515/137,515/156,797/209,797/209],
 ids=M?[[1,4,3],[4,1,2]]:[[1,4,3],[5,2,3]],qh=M?[[22,1],[-50,1],[0,1],[-76,1],[0,1],[-31,1]]:[[16,3],[-9,5],[0,1],[-10,1],[0,1],[-9,1],[15,1]];
 const P=R/(100*U),T=(S+d/100)/U,Q=T/4,L=T/24,c=2*rs[1]-rs[0]-rs[2];
 const B=[0,...rs.slice(0,4).map((r,i)=>(r+rs[i+1])/2+c/4)];B[0]=2*rs[0]-B[1];B.push(2*rs[4]-B[4],0);B[6]=2*rs[5]-B[5];const cs=[0];rs.forEach(r=>cs.push(cs.at(-1)+r));
 function G(x){x=mod(x,T);let i=Math.floor(x/Q),z=x-i*Q;if(i%2)z=Q-z;let j=Math.min(5,Math.floor(z/L)),u=(z-j*L)/L;return (cs[j]+B[j]*u+(B[j+1]-B[j])*u*u/2)*(i<2?1:-1);}
 let ev=[],D0=Math.floor(N*S/U),h=dh.length;
 for(let n=N-3;n<N+123;n++){let dn=Math.floor(n*S/U),lim=Math.floor((n+1)*S/U)-dn,O=mod(n*d,111037975)/(100*U);
 // Exact integer modular product for dn*100*U (safe with BigInt).
 let first=Number((BigInt(R)-(BigInt(dn)*BigInt(100*U))%BigInt(R))%BigInt(R))/(100*U),ty=+(first>=P/2),x=first-ty*P/2;
 while(x<lim){let p=dn-D0+x,xx=x-O,cor=G(xx)*K[0]/760*(M?1:2),t=p+cor+sol(p+cor);
 let D=ty?dh.slice().reverse():dh.slice(),V=ty?vh.slice().reverse():vh.slice(),nom=D.slice(),bd=[0];D.forEach(v=>bd.push(bd.at(-1)+v));
 let bb=bd.map((v,j)=>-G(xx+t-p+v)*K[ty*h+j]/760);
 for(let j=0;j<h;j++){let delta=bb[j+1]-bb[j];D[j]+=delta;if(V[j]!==0)V[j]+=delta;}
 let [f,s,l]=ids[ty];if(M)D[f]=nom[f];V[l]+=D[s]-nom[s];
 let k=ty?qh.slice().reverse().map(([a,b])=>[-a,b]):qh;
 ev.push({t,D,V,k});x+=P/2;ty=1-ty;}
 }return ev;
}
const div=(a,b)=>a/b,fl=(a,b)=>a>=0n?a/b:-((-a+b-1n)/b),abs=a=>a<0n?-a:a;
const widths=[23.5,7.5,11.25,10,17.75,17.25,9.75,17.5,12.75,14.75,11,16.25,1,9.25,30,2.75,14.25,6.75,18.75,19.25,18.75,13,9.5,15.75,5,4.75,17,10.25];
const width=widths.reduce((a,b)=>a+b,0),C16=BigInt(Math.round(width*760*16))+79n;
function alloc(D,mode){const b=[0];D.forEach(x=>b.push(b.at(-1)+x));let total=b.at(-1),whole=Math.floor(total/760)*760,z=D.slice();if(mode==="raw")return z;
if(mode==="F")z=D.map((_,i)=>(Math.floor(b[i+1]/760)-Math.floor(b[i]/760))*760);
if(mode==="R")z=D.map((_,i)=>(Math.ceil((b[i+1]-total)/760)-Math.ceil((b[i]-total)/760))*760);
if(mode==="P"){z=D.map(x=>Math.floor(x/760)*760);for(let i=0;i<D.length;i+=2){let j=Math.min(i+2,D.length),target=(Math.floor(b[j]/760)-Math.floor(b[i]/760))*760,cur=z.slice(i,j).reduce((a,b)=>a+b,0),ix=Array.from({length:j-i},(_,h)=>i+h).sort((a,b)=>(D[b]%760)-(D[a]%760)||a-b);for(let h=0;h<(target-cur)/760;h++)z[ix[h]]+=760;}}
z[z.length-1]+=total-whole;if(z.reduce((a,b)=>a+b,0)!==total||z.some(x=>x<=0))throw Error("alloc");return z;
}
let groups=[],all={halves:0,stages:0,cases:0,pieces:0,negativePieces:0,identity:0,carryIdentity:0,carryRepresentationDiff:0,maxFloorCarryTick:0,maxTruncCarryTick:0,maxDropTick:0,maxDropTurnTick:0,maxDropDegreeTick:0,quantD:0,quantV:0};
for(const [name,v] of [["M","raw"],["V","raw"],["V","7"],["V","43"]]){
 let ev=make(name,v);
 for(const [lo,hi] of [[724,762],[820,839]]){
 const es=ev.slice(0,-1).filter((e,i)=>e.t<jdate(hi+1)&&ev[i+1].t>jdate(lo));
 let g={name,v,lo,halves:es.length,stages:0,cases:0,pieces:0,negativePieces:0,identity:0,carryIdentity:0,carryRepresentationDiff:0,maxFloorCarryTick:0,maxTruncCarryTick:0,maxDropTick:0,maxDropTurnTick:0,maxDropDegreeTick:0,quantD:0,quantV:0,dropSum:0,dropTurnSum:0,dropDegSum:0};
 for(const e of es){let D=e.D.map(x=>Math.round(x*760)),V=e.V.map(x=>Math.round(x*760));g.stages+=D.length;
 g.quantD=Math.max(g.quantD,...D.map((x,i)=>Math.abs(x-e.D[i]*760)));g.quantV=Math.max(g.quantV,...V.map((x,i)=>Math.abs(x-e.V[i]*760)));
 for(const mode of ["raw","F","R","P"]){let ds=alloc(D,mode),start=Math.round(e.t*760);
 for(let j=0;j<ds.length;j++){let d=ds[j],v=V[j],w=[],remaining=d,phase=mod(start,760);
 while(remaining){let n=Math.min(remaining,760-phase);w.push(n);remaining-=n;phase=0;}
 let W=BigInt(w.reduce((s,x,i)=>s+x*i,0)),dd=BigInt(d),vv=BigInt(v);
 for(const version of ["old","new"]){let [n,k]=e.k[j].map(BigInt);if(version==="new"){n*=dd-760n;k*=dd;}
 let an=vv*760n*k-n*W,den=760n*dd*k,exact=0n,rf=0n,rt=0n,pf=0n,pt=0n,drop=0n,dropTurn=0n,dropDeg=0n;
 for(let i=0;i<w.length;i++){
 let inc=BigInt(w[i])*(an+n*BigInt(i)*dd);exact+=inc;g.pieces++;if(inc<0n)g.negativePieces++;
 let z=rf+inc,q=fl(z,den);rf=z-q*den;pf+=q;
 z=rt+inc;q=div(z,den);rt=z-q*den;pt+=q;
 if(pf*den+rf!==exact||pt*den+rt!==exact)throw Error("carry");g.carryIdentity++;
 if(pf!==pt)g.carryRepresentationDiff++;
 g.maxFloorCarryTick=Math.max(g.maxFloorCarryTick,Number(abs(pf*den-exact))/Number(den));g.maxTruncCarryTick=Math.max(g.maxTruncCarryTick,Number(abs(pt*den-exact))/Number(den));
 drop+=div(inc,den);dropTurn+=10n*div(inc,10n*den);dropDeg+=760n*div(inc,760n*den);
 }
 if(exact!==vv*den||pf!==vv||pt!==vv||rf!==0n||rt!==0n)throw Error("end");
 g.identity++;g.cases++;
 let er=Number(drop-vv),et=Number(dropTurn-vv),ed=Number(dropDeg-vv);g.dropSum+=Math.abs(er);g.dropTurnSum+=Math.abs(et);g.dropDegSum+=Math.abs(ed);g.maxDropTick=Math.max(g.maxDropTick,Math.abs(er));g.maxDropTurnTick=Math.max(g.maxDropTurnTick,Math.abs(et));g.maxDropDegreeTick=Math.max(g.maxDropDegreeTick,Math.abs(ed));
 }start+=d;
 }}
 }
 for(const key of Object.keys(all)){if(key.startsWith("max")||key.startsWith("quant"))all[key]=Math.max(all[key],g[key]);else all[key]+=g[key];}
 groups.push({...g,dropMAE:g.dropSum/g.cases,dropTurnMAE:g.dropTurnSum/g.cases,dropDegMAE:g.dropDegSum/g.cases});
 }}
 // Circle in 1/16 line-fen, exactly representing the 79/16 correction.
 let reversals=0,forwardCross=0,backCross=0,wrongRoundTrip=0;
 const wrap=x=>x-fl(x,C16)*C16,base=C16-79n;
 for(let i=-32;i<=32;i++)for(let j=-32;j<=32;j++){
 let x=wrap(C16+BigInt(i)*16n),step=BigInt(j)*16n,raw=x+step,c=fl(raw,C16);if(c>0n)forwardCross++;if(c<0n)backCross++;
 let next=wrap(raw);if(wrap(next-step)!==x)throw Error("circle");reversals++;
 // dropping residual six-xu, use wrong circumference but compare in true coordinates
 if(raw>=C16||raw<0n){let bad=raw-fl(raw,base)*base;if(wrap(bad)!==next)wrongRoundTrip++;}
 }
 return {all,groups,coordinate:{width,C16:String(C16),sixXuTicks:"79/16",C:Number(C16)/12160,turnUnits:76,reversals,forwardCross,backCross,wrongWrap:wrongRoundTrip},windowOffsets:[jdate(724),jdate(763),jdate(820),jdate(840)]};
}
console.log(JSON.stringify(run(),null,2));
