// P481L4. Exact arithmetic on stage-origin linear integrated candidates. Not historical rate selection.
function audit(source,nominalSource){
const c=source.replace(/console\.log\(JSON\.stringify\(run\(\),null,2\)\);\s*$/,"return run();").replace("return {fields,keys,counts:","return {seq,cases,baseRows:base,allRows,branches,newCommon,pairs,counts:").replace("day=daily(mu,e.k,D,Math.round(e.t*760))","day=false").replace("relaxed=dailyRelax(mu,e.k,D,Math.round(e.t*760))","relaxed=false").replace("||baseStat.day!==1228||baseStat.relaxed!==1228","");
const z=new Function(c)(),{seq,cases,baseRows,allRows,branches}=z;
if(z.counts.truth!==186||z.counts.newPairs!==744||z.newCommon.filter(Boolean).length!==1492||branches.length!==192)throw Error("freeze");
const nominal=new Function(nominalSource.replace(/console\.log\(JSON\.stringify\(report,null,2\)\);\s*$/,"")+"return rows;")();
const U=760n,abs=x=>x<0n?-x:x;
function floor(a,b){let q=a/b;return a%b<0n?q-1n:q;}
function gcd(a,b){a=abs(a);b=abs(b);while(b){let t=a%b;a=b;b=t;}return a;}
function near(a,b){return a<0n?-floor(-2n*a+b,2n*b):floor(2n*a+b,2n*b);}
const cache=new Map();
function stage(d,v,q,h,kind){
 const key=[d,v,q,h,kind].join("/");if(cache.has(key))return cache.get(key);
 const T=BigInt(d),V=BigInt(v),Q=BigInt(q),H=BigInt(h),K=Q*(kind==="new"?T-U:T);
 const den=2n*T*H*U*U,sg=V<0n?-1n:1n;
 let exact=0n,carry=0n,emitted=0n,dayTrunc=0n,dayNear=0n,outFeedback=0n,maxCarry=0n,maxOut=0n,maxTrunc=0n,rev=0,cells=0,rateDen=1n;
 for(let p=0n;p<T;){
  const end=p+U>T?T:p+U,w=end-p;
  const N=(2n*V*H*U*U+K*(p+end-T))*w;
  exact+=N;
  // Signed position carry uses Euclidean remainder, reversible across negative arcs.
  const sum=carry+N,emit=floor(sum,den);
  carry=sum-emit*den;emitted+=emit;
  if(emitted!==floor(exact,den)||carry<0n||carry>=den)throw Error("carry");
  maxCarry=maxCarry>carry?maxCarry:carry;
  dayTrunc+=N/den;dayNear+=near(N,den);
  const err=abs(dayTrunc*den-exact);if(err>maxTrunc)maxTrunc=err;
  // final display: one unit = 10 chen divisions (760/76). no feedback.
  const out=near(exact,den*10n)*10n;
  const oe=abs(out*den-exact);if(oe>maxOut)maxOut=oe;
  // negative control: round state to output quantum after each cell.
  outFeedback=near(outFeedback*den+N,den*10n)*10n;
  if(N*sg<0n)rev++;
  const dd=den/gcd(N,den);rateDen=rateDen/gcd(rateDen,dd)*dd;
  cells++;p=end;
 }
 if(exact!==V*den||emitted!==V||carry!==0n)throw Error("closure");
 const result={cells,rev,truncate:Number(dayTrunc-V),nearest:Number(dayNear-V),feedback:Number(outFeedback-V),output:Number(near(V,10n)*10n-V),maxCarry:Number(maxCarry)/Number(den),maxOutput:Number(maxOut)/Number(den),maxTrunc:Number(maxTrunc)/Number(den),den:Number(rateDen)};
 cache.set(key,result);return result;
}
const keys=["truncate","nearest","feedback","output","maxCarry","maxOutput","maxTrunc","den"];
function acc(){return {n:0,cells:0,reverse:0,fields:Object.fromEntries(keys.map(k=>[k,{sum:0,bias:0,max:0,zero:0}]))};}
function add(a,x){a.n++;a.cells+=x.cells;a.reverse+=x.rev;for(let k of keys){let t=a.fields[k],v=x[k];t.sum+=Math.abs(v);t.bias+=v;t.max=Math.max(t.max,Math.abs(v));t.zero+=+(v===0);}}
function finish(a){for(let k of keys){let t=a.fields[k];t.mae=t.sum/a.n;t.bias/=a.n;delete t.sum;}return a;}
const nominalStats=Object.fromEntries(["old","new"].map(kind=>[kind,acc()]));
const nomRows=nominal.map(([p,j,d,v,q,h])=>{let o={p,j,d,v,q,h};for(let kind of ["old","new"]){let t=stage(d,v,q,h,kind);add(nominalStats[kind],t);o[kind]=t;}return o;});
for(let kind of ["old","new"])finish(nominalStats[kind]);
const stats=[];
for(const rows of [baseRows,...allRows]){
 const g=Object.fromEntries(["old","new"].map(k=>[k,acc()]));
 const halves=Object.fromEntries(["old","new"].map(k=>[k,acc()]));
 for(let i=0;i<cases.length;i++){
  const r=rows[i],e=seq[cases[i].i],h=Object.fromEntries(["old","new"].map(k=>[k,{cells:0,rev:0,...Object.fromEntries(keys.map(x=>[x,0]))}]));
  for(let j=0;j<6;j++){
   const d=r.D[j],v=r.V[j],q=e.k[j];if(d<=0||v===0||q===0)continue;
   for(let kind of ["old","new"]){let t=stage(d,v,q,1,kind);add(g[kind],t);
    for(let k of ["truncate","nearest","feedback","output"])h[kind][k]+=t[k];
    for(let k of ["maxCarry","maxOutput","maxTrunc","den"])h[kind][k]=Math.max(h[kind][k],t[k]);
    h[kind].cells+=t.cells;h[kind].rev+=t.rev;
   }
  }
  for(let kind of ["old","new"])add(halves[kind],h[kind]);
 }
 stats.push({stage:Object.fromEntries(Object.entries(g).map(([k,a])=>[k,finish(a)])),half:Object.fromEntries(Object.entries(halves).map(([k,a])=>[k,finish(a)]))});
}
const range={};for(let group of ["stage","half"]){range[group]={};for(let kind of ["old","new"]){range[group][kind]={};for(let k of keys){range[group][kind][k]={};for(let f of ["mae","bias","max","zero"]){let a=stats.slice(1).map(x=>x[group][kind].fields[k][f]);range[group][kind][k][f]=[Math.min(...a),Math.max(...a)];}}}}
return {counts:z.counts,cache:cache.size,nominalStats,nomRows,base:stats[0],range,stats,labels:branches.map(b=>b.label)};
}

const fs=require('fs'); console.log(JSON.stringify(audit(fs.readFileSync(process.argv[2],'utf8'),fs.readFileSync(process.argv[3],'utf8')),null,2));
