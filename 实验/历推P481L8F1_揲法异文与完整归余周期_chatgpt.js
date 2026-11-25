// P481L8D exact rational reconstruction of P479B1 time anchors, not independent historical G interpretation.
function audit(source){
const c=source.replace(/console\.log\(JSON\.stringify\(run\(\),null,2\)\);\s*$/,"return run();").replace("return {fields,keys,counts:","return {seq,cases,counts:").replace("day=daily(mu,e.k,D,Math.round(e.t*760))","day=false").replace("relaxed=dailyRelax(mu,e.k,D,Math.round(e.t*760))","relaxed=false").replace("||baseStat.day!==1228||baseStat.relaxed!==1228","");
const z=new Function(c)();if(z.counts.truth!==186||z.cases.length!==1492)throw Error("freeze");
const abs=a=>a<0n?-a:a;
function gcd(a,b){a=abs(a);b=abs(b);while(b){let t=a%b;a=b;b=t;}return a;}
function R(a,b=1n){a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b;}if(!b)throw Error("den");let g=gcd(a,b);return [a/g,b/g];}
const add=(a,b)=>R(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>[-a[0],a[1]],sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>R(a[0]*b[0],a[1]*b[1]),div=(a,b)=>R(a[0]*b[1],a[1]*b[0]),fl=a=>a[0]/a[1]-(a[0]%a[1]<0n?1n:0n),mod=(a,b)=>sub(a,mul(R(fl(div(a,b))),b)),num=a=>Number(a[0])/Number(a[1]),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],cmp=(a,b)=>a[0]*b[1]-b[0]*a[1];
const U=3040n,S=1110343n,N=96961740n,T=R(S*100n+13678n,100n*U),Y=R(S,U),P=R(35227972n,100n*U),Q=div(T,R(4)),L=div(T,R(24)),D0=N*S/U,frac=R(N*S%U,U),moon=R(89973n,U),zero=R(0);
const A=[0,-2353,-4198,-5588,-6564,-7152,-7366,-7152,-6564,-5588,-4198,-2353,0,2353,4198,5588,6564,7152,7366,7152,6564,5588,4198,2353,0].map(x=>R(x,U));
const knots=A.map((x,i)=>add(mul(R(i,24),Y),x));
function sol(t){let x=mod(sub(t,frac),Y),i=0;while(i<23&&cmp(x,knots[i+1])>0n)i++;return add(A[i],mul(sub(A[i+1],A[i]),div(sub(x,knots[i]),sub(knots[i+1],knots[i]))));}
const rs=[643,585,501,391,255,93].map(x=>R(x)),B=[zero];for(let i=0;i<4;i++)B.push(add(div(add(rs[i],rs[i+1]),R(2)),R(13,2)));B[0]=sub(mul(R(2),rs[0]),B[1]);B.push(sub(mul(R(2),rs[4]),B[4]),zero);B[6]=sub(mul(R(2),rs[5]),B[5]);const cs=[zero];for(let x of rs)cs.push(add(cs.at(-1),x));
function G(t){let x=mod(t,T),i=Number(fl(div(x,Q))),w=sub(x,mul(R(i),Q));if(i%2)w=sub(Q,w);let j=Math.min(5,Number(fl(div(w,L)))),u=div(sub(w,mul(R(j),L)),L);return mul(R(i<2?1:-1),add(cs[j],add(mul(B[j],u),mul(sub(B[j+1],B[j]),div(mul(u,u),R(2))))));}
const events=[];let maxFreeze=0;
for(let n=N-3n;n<N+123n;n++){
 let dn=n*S/U,lim=(n+1n)*S/U-dn,O=R(n*13678n%111037975n,100n*U),first=mod(R(35227972n-dn*100n*U%35227972n,100n*U),P),ty=cmp(first,div(P,R(2)))>=0n?1:0,x=sub(first,mul(R(ty,2),P));
 while(cmp(x,R(lim))<0n){
  const p=add(R(dn-D0),x),g=mul(G(sub(x,O)),R(286,287*760)),a=add(p,g),s=sol(a),t=add(a,s);
  let i=events.length,err=Math.abs(num(t)-z.seq[i].t);maxFreeze=Math.max(maxFreeze,err);if(err>1e-7||ty!==z.seq[i].ty)throw Error("frozen event "+i);
  events.push({n,p,g,s,a,t,ty});x=add(x,div(P,R(2)));ty=1-ty;
 }
}
if(events.length!==z.seq.length)throw Error("count");

const ceil=(a,b)=>(a+b-1n)/b, gcd2=(a,b)=>b?gcd2(b,a%b):a;
const configs=[
 ["printed",89973n,1427n,56760n,87018n],
 ["printed_note",89973n,1427n,56706n,87018n],
 ["printed_self",89973n,1227n,59306n,87418n],
 ["coherent",89773n,1427n,56706n,87018n],
 ["coherent_printed_gate",89773n,1427n,56760n,87018n],
 ["coherent_hang_floor",89773n,1427n,56706n,87017n]
];
const results={};
for(let [name,M,V,GATE,HANG] of configs){
 const d=S-12n*M,dText=(S-360n*U)+12n*V,cycle=M/gcd2(S,M);
 const g={M:Number(M),phaseCycle:Number(cycle),annual:Number(d),annualText:Number(dText),threshold:Number(M-d),hangExactNumerator:String(12n*M-d),hangExactDenominator:12,hangCeil:Number(ceil(12n*M-d,12n)),all:{n:0,leap:0,pred:0,fp:0,fn:0,hangMismatch:0,wrongPosition:0,missing:0,spurious:0,cycleReturn:false},windows:{},years:[]};
 function test(r,stat){
  // r is an integer tongfa phase; q_j = r+j*(S/12-M). Scaled by 12.
  const truth=r+d>=M,pred=r>=GATE;
  let exact=-1,chosen=-1;
  // j=0..11 is the last central term before a skipped month; skipped index j+1.
  for(let j=0n;j<12n;j++){
   let x=12n*r+j*d;
   if(x<12n*M&&x+d>=12n*M&&exact<0)exact=Number(j+1n);
   let tx=12n*r+j*dText;
   if(tx>=12n*HANG&&chosen<0)chosen=Number(j+1n);
  }
  if((exact!==-1)!==truth)throw Error("exact missing");
  stat.n++;stat.leap+=+truth;stat.pred+=+pred;stat.fp+=+(pred&&!truth);stat.fn+=+(!pred&&truth);
  stat.hangMismatch+=+(chosen!==exact);let applied=pred?chosen:-1;
  stat.wrongPosition+=+(applied!==exact);stat.missing+=+(applied===-1&&truth);stat.spurious+=+(applied!==-1&&!truth);
  return {truth,pred,exact,chosen,applied};
 }
 let r=0n;for(let i=0n;i<cycle;i++){test(r,g.all);r=(r+S)%M;}g.all.cycleReturn=r===0n;if(!g.all.cycleReturn)throw Error("cycle");
 for(let [label,n0] of [["new",N],["old",96661740n]]){
  let t={n:0,leap:0,pred:0,fp:0,fn:0,hangMismatch:0,wrongPosition:0,missing:0,spurious:0};g.windows[label]=t;
  for(let y=-3;y<=123;y++){let r=(n0+BigInt(y))*S%M,v=test(r,t);if(label==="new")g.years.push({year:y+724,r:Number(r),...v});}
 }
 results[name]=g;
}
// 12-fold exact recurrence: test every integer phase, not only phases attained in the printed model.
const civil={};for(let M of [89973n,89773n]){
 let g={n:0,instLeap:0,civilLeap:0,yearCountDiff:0,leapMonthDiff:0,empty12:0,multi13:0,days29:0,days30:0,other:0};
 let years=[];function idx(t,civ){if(!civ)return fl(div(t,R(M,U)));let day=fl(t);return fl(div(sub(R(day+1n),R(1n,U*12n)),R(M,U)));}
 for(let y=-3;y<=123;y++){
  let w=R((N+BigInt(y))*S,U),w2=add(w,Y);let modes=[];
  for(let civ of [false,true]){
   let a=idx(w,civ),b=idx(w2,civ),n=Number(b-a),count=Array(n).fill(0);
   for(let j=0;j<12;j++){let t=add(w,mul(R(j,12),Y)),i=Number(idx(t,civ)-a);if(i>=0&&i<n)count[i]++;}
   let empt=count.map((v,j)=>v===0?j:-1).filter(j=>j>=0);modes.push({n,empty:empt,a:String(a)});
  }
  let [i,c]=modes;g.n++;g.instLeap+=+(i.n===13);g.civilLeap+=+(c.n===13);g.yearCountDiff+=+(i.n!==c.n);g.leapMonthDiff+=+(i.n===13&&c.n===13&&i.empty[0]!==c.empty[0]);g.empty12+=+(c.n===12&&c.empty.length>0);g.multi13+=+(c.n===13&&c.empty.length!==1);
  years.push({year:y+724,instant:i,civil:c});
 }
 civil[String(M)]={...g,years};
}
// Keep frozen planetary event times. Compare absolute mean new moon identities (not relative epoch counts).
const eventCompare={};const ids=new Set(z.cases.map(x=>x.i)),windows={};for(let i of ids)windows[i]=z.cases.find(x=>x.i===i).lo;
function lunarLabel(t,M){const m=R(M,U),day=fl(t),k=fl(div(sub(R(day+1n),R(1n,U*12n)),m));const d=fl(mul(R(k),m));let widx=fl(div(t,Y));while(fl(R(widx*S,U))>day)widx--;while(fl(R((widx+1n)*S,U))<=day)widx++;
 // Winter month can begin before the winter event; determine year by month index, not instant.
 const winterK=n=>fl(div(sub(R(fl(R(n*S,U))+1n),R(1n,U*12n)),m));
 while(k<winterK(widx))widx--;while(k>=winterK(widx+1n))widx++;
 const a=winterK(widx),b=winterK(widx+1n),n=Number(b-a),counts=Array(n).fill(0);
 for(let j=0;j<12;j++){const x=add(R(widx*S,U),mul(R(j,12),Y));const i=Number(fl(div(sub(R(fl(x)+1n),R(1n,U*12n)),m))-a);if(i>=0&&i<n)counts[i]++;}
 const leap=n===13?counts.indexOf(0):-1,ix=Number(k-a);let month=11;for(let j=1;j<=ix;j++)if(j!==leap)month=month%12+1;
 return {day:Number(day-d+1n),month,leap:ix===leap,start:d,year:widx,ix};
}
for(let i=0;i<events.length;i++){let t=add(events[i].t,R(D0)),x=lunarLabel(t,89973n),y=lunarLabel(t,89773n);
 for(let key of ["all",...(windows[i]?[String(windows[i])]:[])]){let g=eventCompare[key]??={n:0,day:0,month:0,leap:0,monthOrLeap:0,year:0,sameStart:0};g.n++;g.day+=+(x.day!==y.day);g.month+=+(x.month!==y.month);g.leap+=+(x.leap!==y.leap);g.monthOrLeap+=+(x.month!==y.month||x.leap!==y.leap);g.year+=+(x.year!==y.year);g.sameStart+=+(x.start===y.start);}
}
return {events:events.length,unique:ids.size,maxFreeze,results,civil,eventCompare};
}

console.log(JSON.stringify(audit(require('fs').readFileSync(process.argv[2],'utf8')),null,2));
