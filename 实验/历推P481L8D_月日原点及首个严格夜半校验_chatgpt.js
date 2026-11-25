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
const floorQ=a=>R(fl(a)),truncQ=a=>R(a[0]/a[1]),nearQ=a=>R((a[0]<0n?-1n:1n)*((2n*abs(a[0])+a[1])/(2n*a[1])));
const scale=a=>mul(a,R(760)),unscale=a=>div(a,R(760));
const kinds=["exact","lateFloor","earlySignedTrunc","earlyFloor","earlyNearest","earlySignedRecalc","wrongSolarUnits","wrongAllUnits"];
function compute(e){
 let p=scale(e.p),g=scale(e.g),s=scale(e.s),t=scale(e.t);
 if(!eq(add(add(p,g),s),t))throw Error("4");
 const a=add(floorQ(p),truncQ(g)),r=scale(sol(unscale(a)));
 return {exact:t,lateFloor:floorQ(t),earlySignedTrunc:add(a,truncQ(s)),earlyFloor:add(add(floorQ(p),floorQ(g)),floorQ(s)),earlyNearest:add(add(nearQ(p),nearQ(g)),nearQ(s)),earlySignedRecalc:add(a,truncQ(r)),wrongSolarUnits:add(add(p,g),mul(s,R(4))),wrongAllUnits:mul(t,R(4))};
}
function stat(){return {n:0,mae:0,max:0,bias:0,dayChange:0,earlier:0,later:0,firstMidnightChange:0,elapsedMonthChange:0,elapsedDayChange:0,civilMoonDayChange:0};}
function lunar(e,t,kind){
 // Mean new moon preceding winter (not true new moon). Absolute day frame, no 60-day ambiguity.
 const win=R(e.n*S,U),mean=sub(win,mod(win,moon)),W=mod(win,R(1)),M=mod(mean,R(1));
 const winDay=fl(win)-D0,meanDay=fl(mean)-D0;
 const p=scale(W),m=scale(M);
 // t measured from common absolute epoch. Literal relative-to-winter-night anchor already includes year day.
 let elapsed=sub(t,scale(sub(mean,R(D0))));
 // Add winter day phase and subtract lunar phase separately in modular date-label calculation.
 let rel=sub(t,R(winDay*760n));
 // P479B1 t is measured from winter midnight; adding winter small remainder again would double-count
 // if converting to elapsed time. For diagnostics use the text formula on its own stated convention.
 let Wq=kind==="earlyNearest"?nearQ(p):kind.startsWith("early")?floorQ(p):p,
     Mq=kind==="earlyNearest"?nearQ(m):kind.startsWith("early")?floorQ(m):m;
 let literal=add(rel,add(R((winDay-meanDay)*760n),sub(Wq,Mq)));
 let month=fl(div(literal,scale(moon))),day=fl(div(mod(literal,scale(moon)),R(760)));
 let actualMonth=fl(div(elapsed,scale(moon))),actualMoon=add(scale(sub(mean,R(D0))),mul(R(actualMonth),scale(moon)));
 let civil=fl(div(t,R(760)))-fl(div(actualMoon,R(760)));
 // Verify exact mean-new-moon reconstruction on absolute frame, with no duplicate W.
 if(kind==="exact"&&!eq(sub(literal,p),elapsed))throw Error("anchor convention");
 return {month,day,civil,literal,elapsed};
}
let by={},all={},crossExamples=[],lunarOffset={n:0,mae:0,max:0,day:0,month:0},borrow=0;
const ids=[...new Set(z.cases.map(x=>x.i))],windows={};for(let i of ids)windows[i]=z.cases.find(a=>a.i===i).lo;
for(let i=0;i<events.length;i++){
 let e=events[i],v=compute(e),base=v.exact,day=fl(div(base,R(760))),l=lunar(e,base,"exact");
 const trueMonth=fl(div(l.elapsed,scale(moon))),trueDay=fl(div(mod(l.elapsed,scale(moon)),R(760)));
 let offset=num(sub(l.literal,l.elapsed));lunarOffset.n++;lunarOffset.mae+=offset;lunarOffset.max=Math.max(lunarOffset.max,offset);lunarOffset.day+=+(trueDay!==l.day);lunarOffset.month+=+(trueMonth!==l.month);
 const gkey=windows[i];if(gkey&&!by[gkey])by[gkey]=Object.fromEntries(kinds.map(k=>[k,stat()]));
 for(let k of kinds){
  if(!all[k])all[k]=stat();
  const x=v[k],d=fl(div(x,R(760))),delta=num(sub(x,base)),m=lunar(e,x,k);
  if(k!=="wrongAllUnits"&&k!=="wrongSolarUnits"&&Math.abs(delta)>3.1)throw Error("bound");
  for(let g of [all[k],...(gkey?[by[gkey][k]]:[])]){
   g.n++;g.mae+=Math.abs(delta);g.max=Math.max(g.max,Math.abs(delta));g.bias+=delta;g.dayChange+=+(d!==day);g.earlier+=+(d<day);g.later+=+(d>day);g.firstMidnightChange+=+(fl(div(x,R(760)))+(mod(x,R(760))[0]===0n?0n:1n)!==day+(mod(base,R(760))[0]===0n?0n:1n));g.elapsedMonthChange+=+(m.month!==l.month);g.elapsedDayChange+=+(m.day!==l.day);g.civilMoonDayChange+=+(m.civil!==l.civil);
  }
  if(d!==day&&!k.startsWith("wrong")&&crossExamples.length<40)crossExamples.push({i,year:Number(e.n-N)+724,k,base:num(base),value:num(x),error:delta,window:gkey??null});
 }
 // 60-day sexagenary labels use relative cycle difference; correct borrow yields same signed difference modulo cycle.
 const W=fl(R(e.n*S,U)),M=fl(sub(R(e.n*S,U),mod(R(e.n*S,U),moon))),wm=((W%60n)+60n)%60n,mm=((M%60n)+60n)%60n;
 if(wm<mm)borrow++;
 if((wm-mm+(wm<mm?60n:0n))!==(W-M))throw Error("60 borrow");
}
for(let a of [all,...Object.values(by)])for(let g of Object.values(a)){g.mae/=g.n;g.bias/=g.n;}
lunarOffset.mae/=lunarOffset.n;
let synthetic=0;for(let p=0n;p<760n;p++)for(let q of [-1521n,-761n,-760n,-759n,-1n,0n,1n,759n,760n,761n,1521n]){let n=fl(R(p+q,760)),r=mod(R(p+q),R(760));if(!eq(add(R(n*760n),r),R(p+q))||r[0]<0n||cmp(r,R(760))>=0n)throw Error("carry");synthetic++;}

// Supplemental lunar date candidate: use explicit time origins; no true new-moon computation.
const groups={all:[],724:[],820:[]};for(let i=0;i<events.length;i++){groups.all.push(i);if(windows[i])groups[windows[i]].push(i);}
function direct(e,t,kind){
 const win=R(e.n*S,U),mean=sub(win,mod(win,moon)),m=scale(sub(mean,R(D0)));
 const q=kind==="earlyNearest"?nearQ(m):kind.startsWith("early")||kind==="lateFloor"?floorQ(m):m;
 const elapsed=sub(t,q),month=fl(div(elapsed,scale(moon))),day=fl(div(mod(elapsed,scale(moon)),R(760)));
 const civil=fl(div(t,R(760)))-fl(div(add(q,mul(R(month),scale(moon))),R(760)));
 return {month,day,civil,elapsed};
}
const supplement={};
for(let [group,ids] of Object.entries(groups)){
 let g={n:ids.length,originMonth:0,originDay:0,elapsedCivilDisagree:0,borrowYears:0,strictNext: {},rounding:{}},ys=new Set();
 for(let i of ids){
  const e=events[i],v=compute(e),l=lunar(e,v.exact,"exact"),d=direct(e,v.exact,"exact");
  if(!eq(l.elapsed,d.elapsed))throw Error("elapsed");
  g.originMonth+=+(l.month!==d.month);g.originDay+=+(l.day!==d.day);
  g.elapsedCivilDisagree+=+(d.day!==d.civil);
  const W=fl(R(e.n*S,U)),M=fl(sub(R(e.n*S,U),mod(R(e.n*S,U),moon)));if(W%60n<M%60n)ys.add(String(e.n));
  for(let k of kinds.filter(k=>!k.startsWith("wrong"))){
   let x=v[k],m=direct(e,x,k);
   if(!g.rounding[k])g.rounding[k]={month:0,elapsedDay:0,civilDay:0,exactMidnight:0};
   let r=g.rounding[k];r.month+=+(m.month!==d.month);r.elapsedDay+=+(m.day!==d.day);r.civilDay+=+(m.civil!==d.civil);r.exactMidnight+=+(mod(x,R(760))[0]===0n);
   g.strictNext[k]=(g.strictNext[k]||0)+ +(fl(div(x,R(760)))!==fl(div(v.exact,R(760))));
  }
 }
 g.borrowYears=ys.size;supplement[group]=g;
}
return supplement;

}

console.log(JSON.stringify(audit(require('fs').readFileSync(process.argv[2],'utf8')),null,2));
