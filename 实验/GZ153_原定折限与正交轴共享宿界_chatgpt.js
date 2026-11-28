const R=[12.1,9.2,16.3,5.6,6.5,19.1,10.4,25.2,7.2,11.35,8.9575,15.4,17.1,8.6,16.6,11.8,15.6,11.3,17.4,0.05,11.1,33.3,2.2,13.3,6.3,17.25,18.75,17.3],rr=[0,1.0865,2.1728,3.2588,4.3445,5.4294,6.5137,7.597,8.6793,9.7605,10.8406,11.9192,12.9964,14.0719,15.1459,16.2179,17.2883,18.3567,19.423,20.4872,21.5494,22.6093,23.6668,24.7222,25.7752,26.8258,27.874,28.9196,29.9628,31.0036,32.0418,33.0773,34.1105,35.1411,36.1691,37.1945,38.2174,39.2377,40.2554,41.2706,42.2832,43.2934,44.3009,45.3058,46.3085,47.3085,48.3059,49.301,50.2935,51.2836,52.2712,53.2563,54.239,55.2193,56.1973,57.1728,58.1459,59.1167,60.0852,61.0513,62.0152,62.9768,63.9362,64.8934,65.8485,66.8014,67.7523,68.701,69.648,70.593,71.5357,72.4769,73.4161,74.3546,75.2899,76.2242,77.1571,78.0886,79.019,79.9476,80.8751,81.8016,82.7271,83.6515,84.5753,85.4981,86.4203,87.3418,88.263,89.184,90.1044,91.0248];
function run(R,rr){
 const C=365.2575,Q=C/4,Y=365.2425,S=29.530593,J=27.212224,T=27.5546,M=13.36875,k=360/C,mod=(x,m)=>((x%m)+m)%m,wrap=(x,m)=>mod(x+m/2,m)-m/2,rad=x=>x*Math.PI/180,deg=x=>x*180/Math.PI;
 const sum=a=>a.reduce((s,x)=>s+x,0),rb=R.map((_,i)=>sum(R.slice(0,i))),r0=mod(rb[10]+6+315.1075,C);
 const stat=a=>({n:a.length,rmse:Math.sqrt(sum(a.map(x=>x*x))/a.length),max:a.reduce((s,x)=>Math.max(s,Math.abs(x)),0),min:a.reduce((s,x)=>Math.min(s,x),Infinity),high:a.reduce((s,x)=>Math.max(s,x),-Infinity)});
 const xx=rr.concat(Q),yy=rr.map((_,i)=>i).concat(Q);
 const interp=(a,x,y)=>{let i=1;while(i<x.length-1&&x[i]<a)i++;return y[i-1]+(a-x[i-1])*(y[i]-y[i-1])/(x[i]-x[i-1])};
 const four=(a,x,y)=>{let n=Math.floor(a/Q),u=a-n*Q,z=mod(n,2)===0?interp(u,x,y):Q-interp(Q-u,x,y);return n*Q+z};
 const ri=x=>four(x,yy,xx);
 function winter(n){let j=Math.floor(n/100),y=3652425-j,c=3652575+j,mid=n*y/1e4,r=r0+(mod(n*y+3151075,c)-3151075)/1e4;return {n,mid,r}}
 const p=x=>x*(11110000-(325*x+28100)*x)/1e8,q=x=>.11081575-.0005815*x-.00000975*x*(x-1);
 const lunar=u=>{u=mod(u,T);let z=T/2;return u<6.888?-p(u/.082):u<z?-p((z-u)/.082):u<z+6.888?p((u-z)/.082):p((T-u)/.082)};
 const v=u=>{u=mod(u,T);return u<=6.642?1.0962+q(u/.082):u<=7.052?1.0962:u<=20.4193?1.0962-q(Math.abs(T/2-u)/.082):u<=20.8293?1.0962:1.0962+q((T-u)/.082)};
 function original(y,period=C,bad=false){
  let H=period/2,z=mod(y,period),winter=z<H,u=z%H,initial=u<=Q,x=initial?u:bad?u-H:H-u;
  let d=14.66*x/Q,L=14.66-d,K=98+(winter?-1:1)*24*x/Q,I=23.9+(winter?-1:1)*d*25/61;
  let N=winter?Q+(initial?L:-L):3*Q+(initial?-L:L);
  return {N,K,I,x,d,L,winter,initial};
 }
 const delta=(a,K)=>{let j=Math.floor(mod(a,C)/Q),u=mod(a,Q),x=Math.min(u,Q-u);return (j%2?-1:1)*x*(K-x)/1000};
 const F=(a,N,K)=>a+delta(a-N,K);
 function geometry(y){
  let O=rad(270+y*k-180),i=rad(5.145),e=rad(23.9*k),x=Math.sin(i)*Math.sin(O),y0=-Math.sin(i)*Math.cos(O),z0=Math.cos(i),yn=y0*Math.cos(e)-z0*Math.sin(e),zn=y0*Math.sin(e)+z0*Math.cos(e);
  return {N:mod((deg(Math.atan2(x,-yn))-270)/k,C),I:deg(Math.acos(Math.max(-1,Math.min(1,zn))))/k};
 }
 function exactDelta(a,I){let t=rad(mod(a,C)*k);return wrap(deg(Math.atan2(Math.sin(t)/Math.cos(rad(I*k)),Math.cos(t)))-mod(a,C)*k,360)/k}
 const Ns=[0,19,313,166,319,95,241,47,287,62,222],eventsOut=[],allPairs=[],proxyPairs=[],geomErr={node:[],incl:[],delta:[],proxyAxis:[],periodAxis:[],periodK:[]},badK=[],badAxis=[];
 let slopeMin=Infinity,maxFoldClosure=0,axisSteps=[],proxySteps=[],halfTurnCount=0,signPairs=0;
 for(let n of Ns)for(let [Rp,U,E] of [[20.185,13.1904,26.018786],[20.205,13.0205,26.0388]]){
  let a=winter(n),start=a.mid-mod(a.mid+Rp,S),events=[];
  for(let j=Math.ceil((a.mid+E)/J);j<Math.ceil((a.mid+Y+E)/J);j++){
   let t=j*J-E,m=Math.floor((t-start)/S),s=start+m*S,corr=.082*lunar(t+U)/v(t+U),y=s-a.mid+M*(t-s);
   let src=original(y),time=original(y,Y),wrong=original(y,C,true),geo=geometry(y),proxy={N:ri(y),K:98+24*Math.cos(mod(y,C)*2*Math.PI/C)};
   geomErr.node.push(wrap(src.N-geo.N,C/2)*k);geomErr.incl.push((src.I-geo.I)*k);
   geomErr.proxyAxis.push(wrap(proxy.N-geo.N,C/2)*k);geomErr.periodAxis.push(wrap(time.N-src.N,C/2)*k);geomErr.periodK.push(time.K-src.K);badK.push(wrong.K-src.K);badAxis.push(wrap(wrong.N-src.N,C/2)*k);
   for(let i=0;i<360;i++){let z=i*C/360;geomErr.delta.push((delta(z,src.K)-exactDelta(z,src.I))*k);maxFoldClosure=Math.max(maxFoldClosure,Math.abs(delta(z+C/2,src.K)-delta(z,src.K)));slopeMin=Math.min(slopeMin,1+(delta(z+.01,src.K)-delta(z,src.K))/.01)}
   let ev={n,Rp,U,E,j,t,corr,y,src,time,geo,proxy};events.push(ev);eventsOut.push(ev);
  }
  function bridgePair(o,z,mode){
   let old=o[mode],next=z[mode],N0=old.N,N1=N0+wrap(next.N-N0,C/2),goal=N1,a0=N0-Q,ref=F(goal,N0,old.K)-F(a0,N0,old.K),dr=a.r-r0;
   const getb=d=>Math.max(...rb.map(r=>{let x=r-r0-d;return x+C*Math.floor((goal-x)/C)}));
   let b0=getb(dr),bt=getb(Math.trunc(dr)),bn=getb(Math.round(dr));
   let bShared=(b)=>F(b,old.N,old.K)-F(a0,old.N,old.K)+F(goal,N1,next.K)-F(b,N1,next.K);
   return {n,Rp,j0:o.j,j1:z.j,step:N1-N0,rawStep:wrap(next.N-N0,C),b0,bt,bn,valid:Math.min(b0,bt,bn)>=a0,span:(goal-a0-ref)*k,newOnly:(F(goal,N1,next.K)-F(a0,N1,next.K)-ref)*k,shared:(bShared(b0)-ref)*k,sharedTrunc:(bShared(bt)-ref)*k,sharedNearest:(bShared(bn)-ref)*k,stepEffectTrunc:(bShared(bt)-bShared(b0))*k,stepEffectNearest:(bShared(bn)-bShared(b0))*k};
  }
  for(let i=1;i<events.length;i++){
   let o=events[i-1],z=events[i],a1=bridgePair(o,z,"src"),a2=bridgePair(o,z,"proxy");allPairs.push(a1);proxyPairs.push(a2);
   axisSteps.push(a1.step*k);proxySteps.push(a2.step*k);
   halfTurnCount+=+(Math.abs(a1.rawStep-a1.step)>C/4);signPairs+=+(o.src.winter!==z.src.winter);
  }
 }
 const metrics=ps=>({n:ps.length,valid:ps.filter(x=>x.valid).length,sharedChangedTrunc:ps.filter(x=>Math.abs(x.bt-x.b0)>1).length,sharedChangedNearest:ps.filter(x=>Math.abs(x.bn-x.b0)>1).length,stats:Object.fromEntries(["span","newOnly","shared","sharedTrunc","sharedNearest","stepEffectTrunc","stepEffectNearest"].map(s=>[s,stat(ps.filter(x=>x.valid).map(p=>p[s]))]))});
 let eps=.000001,critical=[0,Q,2*Q,3*Q,C].map(y=>{let a=original(y-eps),b=original(y+eps),c=original(y-eps,C,true),d=original(y+eps,C,true);return {y,Kjump:b.K-a.K,axisJump:wrap(b.N-a.N,C/2)*k,badKjump:d.K-c.K,badAxisJump:wrap(d.N-c.N,C/2)*k}});
 return {scope:"actual V8 source-conditioned calculations; no Swiss rerun, GZ140 dates regenerated; geometry uses fixed inclination and proxy ecliptic nodes, not observed positions; shared old chart extension is conditional reference",events:eventsOut.length,pairs:allPairs.length,priorEventCount:eventsOut.filter(e=>[0,19,313].includes(e.n)).length,ranges:{K:[Math.min(...eventsOut.map(x=>x.src.K)),Math.max(...eventsOut.map(x=>x.src.K))],I:[Math.min(...eventsOut.map(x=>x.src.I)),Math.max(...eventsOut.map(x=>x.src.I))],distance:[Math.min(...eventsOut.map(x=>x.src.L)),Math.max(...eventsOut.map(x=>x.src.L))]},halfTurnCount,signPairs,axisStep:stat(axisSteps),proxyStep:stat(proxySteps),geom:Object.fromEntries(Object.entries(geomErr).map(([s,a])=>[s,stat(a)])),bad:{K:stat(badK),axis:stat(badAxis),critical},monotone:{slopeMin,halfCircleClosure:maxFoldClosure},source:metrics(allPairs),proxy:metrics(proxyPairs),records:eventsOut,pairRecords:allPairs};
}
console.log(JSON.stringify(run(R,rr),null,2));
