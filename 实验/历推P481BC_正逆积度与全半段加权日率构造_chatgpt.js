// P481B/C exact inverse + full weighted day-rate witness; frozen source d4ae605b4f345152b7f598c1698abed303e5b8db; V8 executed, standalone Node CLI NOT_RUN. Original daily flags bypassed, independent solver.
function audit(source){
const c=source.replace(/console\.log\(JSON\.stringify\(run\(\),null,2\)\);\s*$/,"return run();").replace("return {fields,keys,counts:","return {seq,cases,baseRows:base,allRows,branches,newCommon,pairs,counts:").replace("day=daily(mu,e.k,D,Math.round(e.t*760))","day=false").replace("relaxed=dailyRelax(mu,e.k,D,Math.round(e.t*760))","relaxed=false").replace("||baseStat.day!==1228||baseStat.relaxed!==1228","");
const z=new Function(c)(),{seq,cases,baseRows,allRows,branches}=z;
if(z.counts.truth!==186||z.counts.newPairs!==744||z.newCommon.filter(Boolean).length!==1492)throw Error("frozen");
const sum=a=>a.reduce((p,q)=>p+q,0),mod=(x,y)=>((x%y)+y)%y,range=a=>[Math.min(...a),Math.max(...a)],tol=1e-10,cap=16;
function weights(d,start){let a=[],p=mod(start,760);while(d>0){let v=Math.min(d,760-p);a.push(v);d-=v;p=0;}return a;}
function clip(poly,a,b,c){let o=[];for(let i=0;i<poly.length;i++){let p=poly[i],r=poly[(i+1)%poly.length],f=a*p[0]+b*p[1]-c,g=a*r[0]+b*r[1]-c;if(f<=tol)o.push(p);if((f<=tol)!==(g<=tol)){let t=f/(f-g);o.push([p[0]+t*(r[0]-p[0]),p[1]+t*(r[1]-p[1])]);}}return o;}
function solve(row,c,kind,construct=true){
let e=seq[c.i],start=Math.round(e.t*760),lo=-cap,hi=cap,stages=[];
for(let j=0;j<6;j++){let d=row.D[j],v=row.V[j],m=d?v/d:0,k=e.k[j],w=weights(d,kind==="civil"?start:0);start+=d;
let cons=[[1,0,hi],[-1,0,-lo],[0,1,cap],[0,-1,cap]];
if(!d||m===0||k===0||w.length===1)cons.push([1,0,m],[-1,0,-m],[0,1,m],[0,-1,-m]);
else {if(m>0)cons.push([-1,0,0],[0,-1,0]);else cons.push([1,0,0],[0,1,0]);let a=w[0]/d,b=w.at(-1)/d;
if(k>0)cons.push([1,-1,0],[1-b,b,m],[-a,-(1-a),-m]);else cons.push([-1,1,0],[a,1-a,m],[-(1-b),-b,-m]);}
let poly=[[lo,-cap],[hi,-cap],[hi,cap],[lo,cap]];
for(let [a,b,c] of cons){poly=clip(poly,a,b,c);if(!poly.length)return {ok:false,fail:j};}
lo=Math.min(...poly.map(p=>p[1]));hi=Math.max(...poly.map(p=>p[1]));stages.push({cons,w,d,v,m,k});
}
if(!construct)return {ok:true};
let y=(lo+hi)/2,curves=[],maxArc=0,maxMono=0,maxSign=0,maxJoin=0;
for(let j=5;j>=0;j--){let {cons,w,d,v,m,k}=stages[j],l=-cap,h=cap;
for(let [a,b,c] of cons){if(a>0)h=Math.min(h,(c-b*y)/a);else if(a<0)l=Math.max(l,(c-b*y)/a);else if(b*y>c+1e-7)throw Error("backward bound");}
if(l>h+1e-7)throw Error("backward empty "+[l,h,j]);let x=(l+h)/2,rr=[];
if(w.length===1)rr=[m];else if(w.length>1){let inner=d-w[0]-w.at(-1);let mid=inner?(v-w[0]*x-w.at(-1)*y)/inner:0;rr=[x,...Array(Math.max(0,w.length-2)).fill(mid),y];}
maxArc=Math.max(maxArc,Math.abs(sum(rr.map((v,i)=>v*w[i]))-v)/760);
if(rr.length){maxJoin=Math.max(maxJoin,Math.abs(rr[0]-x),Math.abs(rr.at(-1)-y));for(let a of rr)maxSign=Math.max(maxSign,m>0?-a:m<0?a:Math.abs(a));for(let i=1;i<rr.length;i++)maxMono=Math.max(maxMono,k>0?rr[i-1]-rr[i]:k<0?rr[i]-rr[i-1]:Math.abs(rr[i]-rr[i-1]));}
else maxJoin=Math.max(maxJoin,Math.abs(x),Math.abs(y));
curves.unshift({x,y,w,rr});y=x;
}
if(Math.max(maxArc,maxMono,maxSign,maxJoin)>1e-7)throw Error("witness "+[maxArc,maxMono,maxSign,maxJoin]);
return {ok:true,maxArc,maxMono,maxSign,maxJoin,curves};
}
function local(row,c,kind){let e=seq[c.i],p=e.p,l=e.l,D=row.D[l],V=row.V[l],Dp=row.D[p],Vp=row.V[p],w=weights(D,kind==="civil"?Math.round(e.t*760)+sum(row.D.slice(0,l)):0),n=w.length;if(n<2)return {mono:false,exact:false};let s=sum(w.map((v,j)=>v*(e.ty?j:n-1-j)));let val=BigInt(V)*BigInt(Dp),lo=BigInt(Vp)*BigInt(e.ty?w[n-1]:w[0]),hi=BigInt(Vp)*BigInt(D-(e.ty?w[0]:w[n-1]));return {mono:val>=lo&&val<=hi,exact:val*BigInt(n-1)===BigInt(Vp)*BigInt(s)};}
function isqrt(n){if(n<2n)return n;let x=n,y=(x+1n)/2n;while(y<x){x=y;y=(x+n/x)/2n;}return x;}
let inv={eligible:0,prefix:0,exact:0,otherInside:0,zero:0,excluded:0};
function inverse(N,V,q){let n=BigInt(N),u=2n*BigInt(V)-n*(n-1n)*BigInt(q),a=2n*n*BigInt(q),b=2n*u-a;let out={prefix:N,exact:0,otherInside:0};for(let i=1n;i<=n;i++){let Q=i*u+i*(i-1n)*a/2n;if(!a){out.exact+=+(Q===i*u);continue;}let disc=b*b+8n*a*Q,r=isqrt(disc),den=2n*a;if(r*r===disc&&-b+r===i*den)out.exact++;let alt=Number(-b-r)/Number(den);if(alt>0&&alt<=N)out.otherInside++;}return out;}
let nominal=[[12,17,-50],[6,4,-76],[11,6,31],[11,6,-31],[6,4,76],[12,17,50]].map(([n,v,q])=>inverse(n,v*760,q));
for(let i=0;i<cases.length;i++){let e=seq[cases[i].i],r=baseRows[i];for(let j=0;j<6;j++){let d=r.D[j],v=r.V[j];if(!d||!v){inv.zero++;continue;}if(d%760)continue;let n=d/760,q=e.k[j]*Math.sign(v),mag=Math.abs(v),u=2*mag-n*(n-1)*q;if(Math.min(u,u+2*n*(n-1)*q)<=0){inv.excluded++;continue;}let a=inverse(n,mag,q);inv.eligible++;for(let k of ["prefix","exact","otherInside"])inv[k]+=a[k];}}
if(inv.prefix!==50083||inv.exact!==50083||inv.eligible!==4857)throw Error("P481B regression");
let results=[],global={};
for(let kind of ["phase","civil"]){
let groupKeys=[];for(let lo of [724,820])for(let mode of ["raw","F","R","P"])groupKeys.push({lo,mode});
const index=groupKeys.map(({lo,mode})=>cases.map((c,i)=>c.lo===lo&&c.mode===mode&&z.newCommon[i]?i:-1).filter(i=>i>=0));
let common=z.newCommon.slice(),full=[],maxWitness=[0,0,0,0],sample=null;
for(let [mi,rows] of [baseRows,...allRows].entries()){
 let ok=[],stats=groupKeys.map(()=>({local:0,exact:0,full:0,firstFail:Array(6).fill(0)}));
 for(let [g,ix] of index.entries())for(let i of ix){let loc=local(rows[i],cases[i],kind),a=solve(rows[i],cases[i],kind);stats[g].local+=+loc.mono;stats[g].exact+=+loc.exact;ok[i]=a.ok;if(!a.ok){stats[g].firstFail[a.fail]++;common[i]=false;continue;}if(!loc.mono)throw Error("global implies local");stats[g].full++;for(let [j,k] of ["maxArc","maxMono","maxSign","maxJoin"].entries())maxWitness[j]=Math.max(maxWitness[j],a[k]);if(mi===0&&!sample&&cases[i].mode==="raw")sample={case:cases[i],D:rows[i].D,V:rows[i].V,curves:a.curves};}
 full.push(stats);
}
let pairs=z.pairs.filter(p=>common[p.j]&&common[p.k]);global[kind]={half:common.filter(Boolean).length,pairs:pairs.length,unique:new Set(pairs.map(p=>p.lo+"/"+p.i)).size,maxWitness,sample};
for(let [g,k] of groupKeys.entries()){let b=full[0][g],br=full.slice(1).map(x=>x[g]);results.push({kind,...k,n:index[g].length,base:b,range:Object.fromEntries(["local","exact","full"].map(k=>[k,range(br.map(x=>x[k]))])),branches:br});}
}
return {sourceCounts:z.counts,nominal,inv,results,global,labels:branches.map(b=>b.label)};
}
console.log(JSON.stringify(audit(require('fs').readFileSync(process.argv[2],'utf8')),null,2));
