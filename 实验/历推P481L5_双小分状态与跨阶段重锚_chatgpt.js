// P481L5: two rational states, boundary day aggregation, absolute output and anchor reset.
// Frozen P479B1 solar proxy; not a historically calibrated midnight or mansion coordinate.
function audit(source,nominalSource){
const c=source.replace(/console\.log\(JSON\.stringify\(run\(\),null,2\)\);\s*$/,"return run();").replace("return {fields,keys,counts:","return {seq,cases,baseRows:base,allRows,branches,newCommon,pairs,sun,C,counts:").replace("day=daily(mu,e.k,D,Math.round(e.t*760))","day=false").replace("relaxed=dailyRelax(mu,e.k,D,Math.round(e.t*760))","relaxed=false").replace("||baseStat.day!==1228||baseStat.relaxed!==1228","");
const z=new Function(c)(),{seq,cases,baseRows,allRows,branches,sun,C}=z;
if(z.counts.truth!==186||z.counts.newPairs!==744||z.newCommon.filter(Boolean).length!==1492||branches.length!==192)throw Error("freeze");
const nominal=new Function(nominalSource.replace(/console\.log\(JSON\.stringify\(report,null,2\)\);\s*$/,"")+"return rows;")();
const U=760n,abs=x=>x<0n?-x:x,mod=(x,y)=>((x%y)+y)%y;
function floor(a,b){let q=a/b;return a%b<0n?q-1n:q;}
function gcd(a,b){a=abs(a);while(b){let t=a%b;a=b;b=t;}return a;}
function rat(a,b=1n){if(b<=0n)throw Error("den");let g=gcd(a,b);return [a/g,b/g];}
function add(x,y){let g=gcd(x[1],y[1]);return rat(x[0]*(y[1]/g)+y[0]*(x[1]/g),x[1]/g*y[1]);}
const fl=x=>floor(x[0],x[1]),num=x=>Number(x[0])/Number(x[1]),frac=x=>rat(x[0]-fl(x)*x[1],x[1]),eq=(x,y)=>x[0]*y[1]===y[0]*x[1];
function near(x,k=1n){let n=x[0],d=x[1]*k;return (n<0n?-floor(-2n*n+d,2n*d):floor(2n*n+d,2n*d))*k;}
function quant(x,k=1n){return floor(x[0],x[1]*k)*k;}
function part(d,v,q,h,kind,a,b){
 const T=BigInt(d),V=BigInt(v),Q=BigInt(q),H=BigInt(h),A=BigInt(a),B=BigInt(b),K=Q*(kind==="new"?T-U:T);
 return rat((2n*V*H*U*U+K*(A+B-T))*(B-A),2n*T*H*U*U);
}
// For rate recurrence, first full stage-origin daily mean and daily increment.
// Independent rate and position remainder: arithmetic progression exact; dropping rate remainder
// and each increment remainder is a deliberately biased negative control.
const rateCache=new Map();
function rate(d,v,q,h,kind){
 const key=[d,v,q,h,kind].join("/");if(rateCache.has(key))return rateCache.get(key);
 const T=BigInt(d),V=BigInt(v),Q=BigInt(q),H=BigInt(h),n=T/U,K=Q*(kind==="new"?T-U:T);
 if(n===0n)return null;
 const r0=part(d,v,q,h,kind,0,760),s=rat(K,H*T);
 const B=r0[1]/gcd(r0[1],s[1])*s[1],a=r0[0]*(B/r0[1]),b=s[0]*(B/s[1]);
 let vr=floor(a,B),rem=a-vr*B,pr=0n,pi=0n,drop=0n;
 for(let i=0n;i<n;i++){
  if(vr*B+rem!==a+i*b)throw Error("rate state");
  const x=pr+vr*B+rem,emit=floor(x,B);pr=x-emit*B;pi+=emit;
  const direct=(i+1n)*a+b*i*(i+1n)/2n;
  if(pi*B+pr!==direct)throw Error("position state");
  drop+=floor(a,B)+i*floor(b,B);
  const y=rem+b,inc=floor(y,B);rem=y-inc*B;vr+=inc;
 }
 const exact=rat(n*a+b*n*(n-1n)/2n,B);
 if(!eq(exact,part(d,v,q,h,kind,0,Number(n*U))))throw Error("rate integral");
 const res={n:Number(n),dropError:Number(drop)-num(exact),rateFrac:num(frac(r0)),posFrac:num(frac(exact)),independent:!eq(frac(r0),frac(exact))};
 rateCache.set(key,res);return res;
}
const stats=[];const init=()=>({n:0,mae:0,max:0,zero:0,bias:0});
function rec(a,x){a.n++;a.mae+=Math.abs(x);a.max=Math.max(a.max,Math.abs(x));a.zero+=+(Math.abs(x)<1e-10);a.bias+=x;}
function done(a){a.mae=a.n?a.mae/a.n:null;a.bias=a.n?a.bias/a.n:null;return a;}
const names=["sharedDaySplitFloor","sharedDaySplitNearest","sharedDayResetPosition","stageClearAbsolute","stageClearIncrement","anchorInherit","anchorZero","absoluteFloor10","absoluteNear10","absoluteDiscard760","stageOutputSum10","rateDrop"];
function block(){return {fields:Object.fromEntries(names.map(x=>[x,init()])),crossDays:0,rateCells:0,rateStages:0,rateDifferent:0,stageChecks:0,anchorOutput10Changed:0,anchorOutput760Changed:0};}
function runHalf(g,D,V,K,H,start,anchor,next,kind){
 let p=start,prefix=0n;
 const days=new Map();
 for(let j=0;j<D.length;j++){
  const d=D[j],v=V[j],q=K[j],h=H[j];if(d===0){if(v!==0)throw Error("zero");continue;}
  if(!eq(part(d,v,q,h,kind,0,d),rat(BigInt(v))))throw Error("stage closure");
  g.stageChecks++;
  const rateRes=rate(d,v,q,h,kind);if(rateRes){g.rateCells+=rateRes.n;g.rateStages++;g.rateDifferent+=+rateRes.independent;rec(g.fields.rateDrop,rateRes.dropError);}
  // Only fragments of civil days touching an actual interior stage boundary are needed.
  const end=p+d;let list=[];
  if(j>0&&mod(p,760)!==0)list.push(Math.floor(p/760));
  if(j<D.length-1&&mod(end,760)!==0)list.push(Math.floor(end/760));
  for(let day of new Set(list)){
   const l=Math.max(p,day*760)-p,r=Math.min(end,(day+1)*760)-p;
   if(r<=l)continue;
   const piece=part(d,v,q,h,kind,l,r);
   if(!days.has(day))days.set(day,[]);
   days.get(day).push(piece);
  }
  prefix+=BigInt(v);p=end;
 }
 for(let fragments of days.values()){
  if(fragments.length<2)continue;
  const total=fragments.reduce(add,rat(0n)),a=fragments.reduce((x,y)=>x+fl(y),0n),b=fragments.reduce((x,y)=>x+near(y),0n);
  // Split rounding destroys remainder; exact aggregation is associative.
  if(!eq(fragments.slice().reverse().reduce(add,rat(0n)),total))throw Error("associativity");
  rec(g.fields.sharedDaySplitFloor,Number(a-fl(total)));
  rec(g.fields.sharedDaySplitNearest,Number(b-near(total)));
  rec(g.fields.sharedDayResetPosition,Number(a)-num(total));
  g.crossDays++;
 }
 const exactEnd=add(anchor,rat(prefix)),resetAbs=rat(fl(anchor)+prefix);
 // V integer in each frozen stage: resetting increment-only remainder is invisible.
 rec(g.fields.stageClearIncrement,0);rec(g.fields.stageClearAbsolute,num(resetAbs)-num(exactEnd));
 if(next){
  const inherit=add(rat(fl(next)),frac(exactEnd)),zero=rat(fl(next));
  rec(g.fields.anchorInherit,num(add(inherit,rat(-next[0],next[1]))));
  rec(g.fields.anchorZero,num(add(zero,rat(-next[0],next[1]))));
  g.anchorOutput10Changed+=+(near(inherit,10n)!==near(next,10n));
  g.anchorOutput760Changed+=+(quant(inherit,U)!==quant(next,U));
 }
 rec(g.fields.absoluteFloor10,Number(quant(exactEnd,10n))-num(exactEnd));
 rec(g.fields.absoluteNear10,Number(near(exactEnd,10n))-num(exactEnd));
 rec(g.fields.absoluteDiscard760,Number(quant(exactEnd,U))-num(exactEnd));
 const sumOutput=V.reduce((s,v)=>s+near(rat(BigInt(v)),10n),near(anchor,10n));
 rec(g.fields.stageOutputSum10,Number(sumOutput)-num(exactEnd));
}
const finish=g=>({...g,fields:Object.fromEntries(Object.entries(g.fields).map(([k,v])=>[k,done(v)]))});
const anchors=seq.map(e=>rat(BigInt(Math.round(sun(e.t)*C/360*760*1000)),1000n));
for(let rows of [baseRows,...allRows]){
 let g={old:block(),new:block()};
 for(let i=0;i<cases.length;i++){
  let e=seq[cases[i].i],r=rows[i],j=cases[i].i;
  for(let kind of ["old","new"])runHalf(g[kind],r.D,r.V,e.k,Array(6).fill(1),Math.round(e.t*760),anchors[j],anchors[j+1],kind);
 }
 stats.push({old:finish(g.old),new:finish(g.new)});
}
// Nominal rows as separate stages with a common synthetic fractional anchor; not a full planetary order.
const nom={old:block(),new:block()};
for(let [p,j,d,v,q,h] of nominal)for(let kind of ["old","new"])runHalf(nom[kind],[d],[v],[q],[h],253,rat(1n,3n),null,kind);
const range={};
for(let kind of ["old","new"]){range[kind]={};for(let key of names){range[kind][key]={};for(let f of ["n","mae","max","zero","bias"]){let ar=stats.slice(1).map(x=>x[kind].fields[key][f]).filter(Number.isFinite);range[kind][key][f]=ar.length?[Math.min(...ar),Math.max(...ar)]:null;}}}
return {counts:z.counts,cache:rateCache.size,nominal:{old:finish(nom.old),new:finish(nom.new)},base:stats[0],range,stats,labels:branches.map(b=>b.label)};
}

const fs=require('fs'); console.log(JSON.stringify(audit(fs.readFileSync(process.argv[2],'utf8'),fs.readFileSync(process.argv[3],'utf8')),null,2));
