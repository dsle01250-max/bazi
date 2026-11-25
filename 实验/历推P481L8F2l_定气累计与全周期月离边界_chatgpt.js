// Exact rational node-constrained proxies. Not authenticated historical algorithms.
const run = ()=>{
 const A=1242n,B=2263n,G=46644n,M=36677n,T=62356n,N=1008840n;
 const abs=x=>x<0n?-x:x,gcd=(a,b)=>b?gcd(b,a%b):abs(a),mod=(a,b)=>(a%b+b)%b;
 const q=(n,d=1n)=>{if(d<0n){n=-n;d=-d}let g=gcd(n,d);return[n/g,d/g]},add=(a,b)=>q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>[-a[0],a[1]],sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>q(a[0]*b[0],a[1]*b[1]),div=(a,b)=>q(a[0]*b[1],a[1]*b[0]),floor=a=>(a[0]-mod(a[0],a[1]))/a[1],rem=(a,b)=>sub(a,mul(q(floor(div(a,b))),b)),val=a=>Number(a[0])/Number(a[1]),cmp=(a,b)=>a[0]*b[1]-b[0]*a[1],eq=(a,b)=>cmp(a,b)===0n,check=(x,m)=>{if(!x)throw Error(m)};
 const Y=q(34072933n,2n*G),step=div(Y,q(24n)),period=q(T,B),winter=mul(q(N),Y),one=q(1n);
 const D=[50,43,36,36,43,50,-50,-43,-36,-36,-43,-50,-50,-43,-36,-36,-43,-50,50,43,36,36,43,50];
 const C=[0,28,52,72,92,116,144,116,92,72,52,28,0,-28,-52,-72,-92,-116,-144,-116,-92,-72,-52,-28,0];
 const S=[0,50,93,129,165,208,258,208,165,129,93,50,0,-50,-93,-129,-165,-208,-258,-208,-165,-129,-93,-50];
 const V=[68,61,53,42,31,18,null,-7,-21,-34,-46,-55,-62,null,-66,-59,-50,-39,-29,-16,null,10,23,36,48,58,65,null];
 const Z=[0,123,234,331,408,464,496,505,492,454,391,307,207,94,-28,-148,-256,-347,-419,-471,-500,-505,-487,-446,-381,-293,-188,-70];
 const pairs=new Set(V.flatMap((a,i)=>a!==null&&V[i+1]!=null&&a*V[i+1]>0?[i]:[]));
 const F=(a,b,x)=>add(mul(q(a),x),mul(q(a-b,2n),mul(x,sub(one,x))));
 function solarC(u,linear=false){if(eq(u,Y))return q(0n);let i=Number(floor(div(u,step))),x=div(sub(u,mul(step,q(BigInt(i)))),step),a=BigInt(C[i+1]-C[i]),b=BigInt(C[(i+2)%24]-C[(i+1)%24]);if(linear||a*b<=0n)b=a;return add(q(BigInt(C[i])),F(a,b,x));}
 function map(u,linear=false){return sub(u,div(solarC(u,linear),q(52n)));}
 let nodes=[],hours=[],daily={pieces:0,exact:0,naiveMeanError:0,naiveMaxError:0,minRate:Infinity,maxRate:-Infinity},candidates={n:72,meanVsTrueMax:0,quadVsLinMaxMinutes:0,quadVsLinMAEMinutes:0,minSpan:Infinity,maxSpan:-Infinity};
 let prev=map(q(0n));
 for(let i=0;i<=72;i++){let u=mul(Y,q(BigInt(i),72n)),t=map(u),l=map(u,true);if(i){let h=val(sub(t,prev));candidates.minSpan=Math.min(candidates.minSpan,h);candidates.maxSpan=Math.max(candidates.maxSpan,h);const e=Math.abs(val(sub(t,l)))*1440;candidates.quadVsLinMAEMinutes+=e;candidates.quadVsLinMaxMinutes=Math.max(candidates.quadVsLinMaxMinutes,e);}candidates.meanVsTrueMax=Math.max(candidates.meanVsTrueMax,Math.abs(val(sub(t,u))));prev=t;hours.push({i,meanDay:val(u),mappedDay:val(t),linearDay:val(l)});if(i%3===0){check(eq(t,sub(u,q(BigInt(C[i/3]),52n))),"node");nodes.push({i:i/3,day:val(t)});}}
 candidates.quadVsLinMAEMinutes/=72;
 for(let i=0;i<24;i++){let start=mul(step,q(BigInt(i))),end=add(start,step),a=BigInt(C[i+1]-C[i]),b=BigInt(C[(i+2)%24]-C[(i+1)%24]);if(a*b<=0n)b=a;let prev=start,sum=q(0n),bad=q(0n);let cuts=[];for(let k=floor(start)+1n;cmp(q(k),end)<0n;k++)cuts.push(q(k));cuts.push(end);
 for(const u of cuts){let dx=sub(u,prev),x=div(sub(prev,start),step),y=div(sub(u,start),step),rate=div(add(q(a),mul(q(a-b,2n),sub(one,add(x,y)))),step),advance=mul(dx,sub(one,div(rate,q(52n))));check(eq(advance,sub(map(u),map(prev))),"daily secant");sum=add(sum,advance);let pointRate=div(add(q(a),mul(q(a-b,2n),sub(one,mul(q(2n),y)))),step);bad=add(bad,mul(dx,sub(one,div(pointRate,q(52n)))));daily.pieces++;prev=u;daily.minRate=Math.min(daily.minRate,val(sub(one,div(rate,q(52n)))));daily.maxRate=Math.max(daily.maxRate,val(sub(one,div(rate,q(52n)))));}
 check(eq(sum,sub(map(end),map(start))),"segment closure");daily.exact++;let err=Math.abs(val(sub(bad,sum)))*1440;daily.naiveMeanError+=err;daily.naiveMaxError=Math.max(daily.naiveMaxError,err);}
 daily.naiveMeanError/=24;
 function make(alt,quad){
   let z=Z.slice();if(alt)z[21]=-504;
   let points=z.map((v,i)=>({x:q(BigInt(i)),y:q(BigInt(v)),day:i}));
   points.push({x:q(6n*B+2011n,B),y:add(q(496n),q(5n*B,A)),day:6},{x:q(13n*B+1759n,B),y:q(0n),day:13},{x:q(20n*B+1507n,B),y:sub(q(-500n),q(3n*B,A)),day:20},{x:period,y:q(0n),day:27});
   points.sort((a,b)=>Number(cmp(a.x,b.x)));let seg=[];
   for(let i=0;i<points.length-1;i++){let p=points[i],r=points[i+1],len=sub(r.x,p.x),d=sub(r.y,p.y),a=p.day,curv=quad&&pairs.has(a)&&eq(len,one)?q(B*BigInt(V[a]-V[a+1]),2n*A):q(0n);seg.push({p,r,len,d,curv});}
   function idx(t){for(let i=0;i<seg.length;i++)if(cmp(t,seg[i].r.x)<0n)return i;throw Error("idx");}
   function at(i,t){let s=seg[i],x=div(sub(t,s.p.x),s.len);return add(s.p.y,add(mul(s.d,x),mul(s.curv,mul(x,sub(one,x)))));}
   function get(t){let ph=rem(t,period),i=idx(ph);return {i,ph,v:at(i,ph)};}
   function split(x,y){if(cmp(x,y)>0n){let r=split(y,x);return{d:neg(r.d),pieces:r.pieces};}let sum=q(0n),pieces=0;while(cmp(x,y)<0n){let {i,ph}=get(x),s=seg[i],end=add(x,sub(s.r.x,ph)),to=cmp(end,y)<0n?end:y;sum=add(sum,sub(at(i,add(ph,sub(to,x))),at(i,ph)));x=to;pieces++;if(pieces>100)throw Error("loop");}return {d:sum,pieces};}
   for(let i=0;i<seg.length;i++){check(eq(at(i,seg[i].p.x),seg[i].p.y)&&eq(at(i,seg[i].r.x),seg[i].r.y),"node close");}
   let stress=0;for(const p of points.slice(0,-1))for(const sign of [-1n,1n])for(const k of [1n,30n,120n]){let x=add(p.x,q(sign*k,B)),y=sub(p.x,q(sign*k,B)),r=split(x,y);check(eq(r.d,sub(get(y).v,get(x).v)),"cross");stress++;}
   return {get,split,seg,z,stress};
 }
 const models={linear505:make(false,false),quadratic505:make(false,true),quadratic504:make(true,true)};
 const mk=()=>({n:0,firstChanged:0,secondChanged:0,cross:0,periodCross:0,secondMAE:0,secondMax:0,vsLinearMAE:0,vsLinearDate:0});
 const shifts=["segmentLocal","dayLocal","total"],stats=Object.fromEntries(Object.keys(models).map(k=>[k,Object.fromEntries(shifts.map(s=>[s,mk()]))]));
 const am=N*8361n/676n,base=am*M;let mask=0,rawCompare={n:0,mae:0,max:0,date:0};let maxEndpoint=0;
 for(const i of pairs)maxEndpoint=Math.max(maxEndpoint,Math.abs(Z[i+1]-Z[i]-V[i]*Number(B)/Number(A)));
 function sol(t){let ph=rem(sub(t,winter),Y),i=Number(floor(div(ph,step))),x=div(sub(ph,mul(step,q(BigInt(i)))),step),a=BigInt(D[i]),b=BigInt(D[(i+1)%24]);if(a*b<=0n)b=a;return add(q(BigInt(S[i])),F(a,b,x));}
 for(let j=0;j<6440;j++){let t=q(4n*base+BigInt(j)*M,4n*A),p=add(t,div(sol(t),q(A))),ph=rem(p,period),i=Number(floor(ph));let firsts={},seconds={};
 for(const [name,m] of Object.entries(models)){let g=m.get(ph),f=g.v,first=sub(p,div(f,q(B)));firsts[name]=first;seconds[name]={};
 for(const sh of shifts){let st=stats[name][sh],delta=sh==="total"?f:sh==="dayLocal"?sub(f,q(BigInt(m.z[i]))):sub(f,m.seg[g.i].p.y),y=sub(ph,div(delta,q(B))),rr=m.split(ph,y),f2=m.get(y).v;check(eq(rr.d,sub(f2,f)),"event");let second=sub(p,div(f2,q(B)));seconds[name][sh]=second;st.n++;if(floor(first)!==floor(p))st.firstChanged++;if(floor(second)!==floor(first))st.secondChanged++;if(rr.pieces>1)st.cross++;if(cmp(y,q(0n))<0n||cmp(y,period)>=0n)st.periodCross++;let e=Math.abs(val(rr.d));st.secondMAE+=e;st.secondMax=Math.max(st.secondMax,e);if(name!=="linear505"){st.vsLinearMAE+=Math.abs(val(sub(second,seconds.linear505[sh])))*1440;if(floor(second)!==floor(seconds.linear505[sh]))st.vsLinearDate++;}}
 }
 if(pairs.has(i)){mask++;let x=sub(ph,q(BigInt(i))),raw=add(q(BigInt(Z[i])),mul(q(B,A),F(BigInt(V[i]),BigInt(V[i+1]),x))),rawt=sub(p,div(raw,q(B))),e=Math.abs(val(sub(rawt,firsts.quadratic505)))*1440;rawCompare.n++;rawCompare.mae+=e;rawCompare.max=Math.max(rawCompare.max,e);if(floor(rawt)!==floor(firsts.quadratic505))rawCompare.date++;}
 }
 for(const st of Object.values(stats).flatMap(Object.values)){st.secondMAE/=st.n;st.vsLinearMAE/=st.n;}rawCompare.mae/=rawCompare.n;
 return {solar:{nodes,hours,daily,candidates},lunar:{mask,maxEndpoint,rawCompare,stress:Object.values(models).map(m=>m.stress),stats}};
};
console.log(JSON.stringify(run(),null,2));
