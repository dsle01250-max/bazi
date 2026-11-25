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

 // Exact solar and lunar correction TABLE interpolation candidates, not full L195 algorithm.
 const solarNodes=[0,176,314,418,491,535,551,535,491,418,314,176,0,-176,-314,-418,-491,-535,-551,-535,-491,-418,-314,-176,0];
 const lunarNodes=[0,297,556,776,965,1104,1192,1234,1170,1064,916,727,498,231,-66,-355,-605,-816,-987,-1117,-1204,-1222,-1149,-1033,-876,-678,-441,-165];
 const anomaly=R(6701279n,80n*U);
 const mp=lunarNodes.map((v,i)=>[R(i),R(v)]);
 for(let [i,p,v] of [[6,2701,1240],[13,2363,0],[20,2024,-1240]])mp.push([add(R(i),R(p,U)),R(v)]);
 mp.push([anomaly,R(0)]);mp.sort((a,b)=>cmp(a[0],b[0])<0n?-1:1);
 function interp(points,t){let i=0;while(i<points.length-2&&cmp(t,points[i+1][0])>=0n)i++;let [a,b]=points[i],[c,d]=points[i+1];return add(b,mul(sub(d,b),div(sub(t,a),sub(c,a))));}
 const sp=knots.map((x,i)=>[x,R(solarNodes[i])]);
 function lunarCorrection(k){const phase=mod(mul(R(k),moon),anomaly);return interp(mp,phase);}
 function solarCorrection(t){return interp(sp,mod(sub(t,frac),Y));}
 const k0=N*S/89973n,lo=(N-5n)*S/89973n-2n,hi=(N+125n)*S/89973n+3n;
 const months=[];let maxCorr=0,phaseChecks=0;const shift={solar:{early:0,late:0,same:0},lunar:{early:0,late:0,same:0},both:{early:0,late:0,same:0}};
 for(let k=lo;k<=hi;k++){
  const mt=sub(mul(R(k),moon),R(D0)),ls=lunarCorrection(k),ss=solarCorrection(mt);
  const ph=mod(R(k*89973n*80n),R(6701279n));if(!eq(div(ph,R(80n*U)),mod(mul(R(k),moon),anomaly)))throw Error("phase");phaseChecks++;
  const d={mean:mt,solar:add(mt,div(ss,R(U))),lunar:add(mt,div(ls,R(U))),both:add(mt,div(add(ss,ls),R(U)))};
  for(let kind of ["solar","lunar","both"]){let v=fl(d[kind])-fl(mt);if(abs(v)>1n)throw Error("shift");shift[kind][v<0n?"early":v>0n?"late":"same"]++;}
  maxCorr=Math.max(maxCorr,Math.abs(num(sub(d.both,mt))));
  months.push({k,d});
 }
 const kinds=["mean","solar","lunar","both"];
 function index(t,kind,civil){let l=0,r=months.length-1;while(l<r){let m=Math.ceil((l+r)/2),x=months[m].d[kind],ok=civil?fl(x)<=fl(t):cmp(x,t)<=0n;if(ok)l=m;else r=m-1;}return l;}
 const terms=[];for(let y=-5;y<=125;y++){let w=sub(R((N+BigInt(y))*S,U),R(D0));for(let j=0;j<12;j++){let m=add(w,mul(R(j,12),Y));terms.push({y,j,mean:m,def:add(m,A[2*j])});}}
 const calendars={};
 for(let kind of kinds)for(let q of ["mean","def"])for(let civil of [true,false]){
  const key=kind+"/"+q+"/"+(civil?"civil":"instant");
  const counts=new Array(months.length).fill(0);for(let term of terms)counts[index(term[q],kind,civil)]++;
  let years=[],label=new Map(),bad=0,leaps=0,multi=0,nonLeapEmpty=0;
  for(let y=-3;y<=123;y++){
   let w=sub(R((N+BigInt(y))*S,U),R(D0)),w2=add(w,Y);
   let a=index(w,kind,civil),b=index(w2,kind,civil),n=b-a,empty=[];
   for(let j=a;j<b;j++)if(counts[j]===0)empty.push(j-a);
   if(n!==12&&n!==13)bad++;if(n===13&&empty.length!==1)bad++;if(empty.length>1)multi++;
   if(n===12&&empty.length)nonLeapEmpty++;
   let leap=n===13&&empty.length?empty[0]:null;if(leap!==null)leaps++;
   let m=11;for(let j=a;j<b;j++){let isLeap=j-a===leap;if(j>a&&!isLeap)m=m%12+1;label.set(j,{m,leap:isLeap,y});}
   years.push({year:724+y,n,empty,leap,first:String(months[a].k)});
  }
  calendars[key]={years,label,bad,leaps,multi,nonLeapEmpty};
 }
 let monthLengths={};for(let kind of kinds){let g={29:0,30:0,other:0};for(let j=1;j<months.length;j++){let n=Number(fl(months[j].d[kind])-fl(months[j-1].d[kind]));g[n===29?29:n===30?30:"other"]++;}monthLengths[kind]=g;}
 const ids=new Set(z.cases.map(x=>x.i)),windows={};for(let i of ids)windows[i]=z.cases.find(x=>x.i===i).lo;
 const by={};let identity=0;
 for(let i=0;i<events.length;i++){
  const e=events[i],w=sub(R(e.n*S,U),R(D0)),night=R(fl(w)),W=sub(w,night),m=months[index(w,"mean",false)].d.mean,D=R(fl(w)-fl(m)),M=sub(m,R(fl(m))),t=sub(e.t,night),tprime=sub(t,W),direct=sub(e.t,m),via=add(tprime,add(D,sub(W,M)));
  if(!eq(direct,via)||!eq(direct,add(t,sub(D,M))))throw Error("origin");identity++;
  let v={};for(let [key,c] of Object.entries(calendars)){let [kind,q,which]=key.split("/"),j=index(e.t,kind,which==="civil"),l=c.label.get(j),day=which==="civil"?fl(e.t)-fl(months[j].d[kind])+1n:fl(sub(e.t,months[j].d[kind]))+1n;v[key]={j,label:l?l.m+":"+l.leap:null,day:Number(day)};}
  let ref=v["mean/mean/civil"];
  for(let w of ["all",...(windows[i]?[String(windows[i])]:[])]){if(!by[w])by[w]={n:0,compare:{}};let g=by[w];g.n++;for(let [key,a] of Object.entries(v)){let s=g.compare[key]??={monthIndex:0,monthLabel:0,day:0,unlabelled:0};s.monthIndex+=+(a.j!==ref.j);s.monthLabel+=+(a.label!==ref.label);s.day+=+(a.day!==ref.day);s.unlabelled+=+(a.label===null);}}
 }
 const summary=Object.fromEntries(Object.entries(calendars).map(([k,g])=>[k,{bad:g.bad,leaps:g.leaps,multi:g.multi,nonLeapEmpty:g.nonLeapEmpty,years:g.years}]));
 const base=summary["mean/mean/civil"].years;for(let g of Object.values(summary))g.differentLeapYears=g.years.filter((x,i)=>x.n!==base[i].n||x.leap!==base[i].leap||x.first!==base[i].first).map(x=>x.year);
 return {events:events.length,unique:ids.size,maxFreeze,identity,moonCount:months.length,phaseChecks,shift,maxCorr,monthLengths,by,summary};
 }

console.log(JSON.stringify(audit(require('fs').readFileSync(process.argv[2],'utf8')),null,2));
