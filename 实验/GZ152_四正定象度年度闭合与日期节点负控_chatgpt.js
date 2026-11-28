const R=[12.1,9.2,16.3,5.6,6.5,19.1,10.4,25.2,7.2,11.35,8.9575,15.4,17.1,8.6,16.6,11.8,15.6,11.3,17.4,0.05,11.1,33.3,2.2,13.3,6.3,17.25,18.75,17.3],rr=[0,1.0865,2.1728,3.2588,4.3445,5.4294,6.5137,7.597,8.6793,9.7605,10.8406,11.9192,12.9964,14.0719,15.1459,16.2179,17.2883,18.3567,19.423,20.4872,21.5494,22.6093,23.6668,24.7222,25.7752,26.8258,27.874,28.9196,29.9628,31.0036,32.0418,33.0773,34.1105,35.1411,36.1691,37.1945,38.2174,39.2377,40.2554,41.2706,42.2832,43.2934,44.3009,45.3058,46.3085,47.3085,48.3059,49.301,50.2935,51.2836,52.2712,53.2563,54.239,55.2193,56.1973,57.1728,58.1459,59.1167,60.0852,61.0513,62.0152,62.9768,63.9362,64.8934,65.8485,66.8014,67.7523,68.701,69.648,70.593,71.5357,72.4769,73.4161,74.3546,75.2899,76.2242,77.1571,78.0886,79.019,79.9476,80.8751,81.8016,82.7271,83.6515,84.5753,85.4981,86.4203,87.3418,88.263,89.184,90.1044,91.0248];
function run(R,rr){
 const C=365.2575,Q=C/4,Y=365.2425,S=29.530593,J=27.212224,T=27.5546,M=13.36875,k=360/C,mod=(x,m)=>((x%m)+m)%m;
 const sum=a=>a.reduce((s,x)=>s+x,0),rb=R.map((_,i)=>sum(R.slice(0,i))),r0=mod(rb[10]+6+315.1075,C);
 const stat=a=>({n:a.length,rmse:Math.sqrt(sum(a.map(x=>x*x))/a.length),max:Math.max(...a.map(Math.abs)),min:Math.min(...a),high:Math.max(...a)});
 const xx=rr.concat(Q),yy=rr.map((_,i)=>i).concat(Q);
 const interp=(a,x,y)=>{let i=1;while(i<x.length-1&&x[i]<a)i++;return y[i-1]+(a-x[i-1])*(y[i]-y[i-1])/(x[i]-x[i-1])};
 const four=(a,x,y)=>{let n=Math.floor(a/Q),u=a-n*Q,z=n%2===0?interp(u,x,y):Q-interp(Q-u,x,y);return n*Q+z};
 const h=x=>four(x,xx,yy),ri=x=>four(x,yy,xx);
 function winter(n){let sg=Math.sign(n),j=Math.floor(Math.abs(n)/100),y=3652425-sg*j,c=3652575+sg*j,mid=n*y/1e4,r=r0+(mod(n*y+3151075,c)-3151075)/1e4,w=-h(-r);return {n,mid,r,w,D:r-w,c:c/1e4}}
 const years=Array.from({length:1001},(_,i)=>i-500);
 let rel={none:[],source:[],reverse:[]},abs={none:[],source:[],reverse:[],redPlusSource:[],actualSpanPlusSource:[]},shift=[],dd=[],examples=[];
 for(let n of years){let a=winter(n),b=winter(n+1),dr=b.r-a.r,dw=b.w-a.w,d=a.D-b.D,targetRel=C+dw-dr,targetAbs=C+dw;shift.push(dr);dd.push(d);
  for(let [key,v] of [["none",0],["source",d],["reverse",-d]]){rel[key].push((C+v-targetRel)*k);abs[key].push((C+v-targetAbs)*k)}
  abs.redPlusSource.push((C+dr+d-targetAbs)*k);abs.actualSpanPlusSource.push((b.mid-a.mid+d-targetAbs)*k);
  if([-500,-100,-1,0,19,99,100,313,319,499,500].includes(n))examples.push({n,dr,dw,D:a.D,d,Qcorrected:Q+d/4,absSourceResidual:C+d-targetAbs,midSpan:b.mid-a.mid});
 }
 const solar=t=>{t=mod(t,Y);let h=Y/2,ps=x=>x*(5133200-(31*x+24600)*x)/1e8,ns=x=>x*(4870600-(27*x+22100)*x)/1e8;return t<=88.909225?ps(t):t<h?ns(h-t):t<=h+93.712025?-ns(t-h):-ps(Y-t)};
 const p=x=>x*(11110000-(325*x+28100)*x)/1e8,q=x=>.11081575-.0005815*x-.00000975*x*(x-1);
 const lunar=u=>{u=mod(u,T);let z=T/2;return u<6.888?-p(u/.082):u<z?-p((z-u)/.082):u<z+6.888?p((u-z)/.082):p((T-u)/.082)};
 const v=u=>{u=mod(u,T);return u<=6.642?1.0962+q(u/.082):u<=7.052?1.0962:u<=20.4193?1.0962-q(Math.abs(T/2-u)/.082):u<=20.8293?1.0962:1.0962+q((T-u)/.082)};
 const day=t=>Math.floor(t+.06)-.06;
 const Ns=[0,19,313,166,319,95,241,47,287,62,222];
 let daily={raw:[],corrected:[],correction:[],withoutAnnualDrift:[],middayDiff:[]},dailyN=0,quarterLengths=[],segments=[];
 for(let n of Ns){
  let a=winter(n),b=winter(n+1),span=b.mid-a.mid,dr=b.r-a.r,d=a.D-b.D;
  // Time proxy: apply the source's yin/suo rule to mean cardinal events, with endpoints from consecutive accumulations.
  let times=Array.from({length:5},(_,i)=>a.mid+i*span/4-(i===0||i===2||i===4?0:solar(i*span/4)));
  const shape=t=>{let u=(t-a.mid)*Y/span;return u+solar(u)};
  const rate=t=>shape(t+1)-shape(t);
  const absolute=i=>a.w+i*(C+dr+d)/4,relative=i=>a.w+i*(C+d)/4;
  let ds=times.map(day),A=times.map((t,i)=>absolute(i)-(t-ds[i])*rate(ds[i])),B=times.map((t,i)=>relative(i)-(t-ds[i])*rate(ds[i]));
  for(let i=0;i<4;i++){let len=Math.round(ds[i+1]-ds[i]);let inc=Array.from({length:len},(_,j)=>rate(ds[i]+j)),r=sum(inc),target=A[i+1]-A[i],targetB=B[i+1]-B[i],corr=(target-r)/len,corrB=(targetB-r)/len;quarterLengths.push(len);dailyN+=len;daily.raw.push((r-target)*k);daily.corrected.push((sum(inc.map(x=>x+corr))-target)*k);daily.correction.push(corr*k);daily.withoutAnnualDrift.push((sum(inc.map(x=>x+corrB))-target)*k);for(let j=0;j<len;j++)daily.middayDiff.push((j+.5)*(corr-corrB)*k);segments.push({n,i,len,rawResidual:(r-target)*k,dailyCorrection:corr*k})}
 }
 const delta=(a,K)=>{let j=Math.floor(mod(a,C)/Q),u=mod(a,Q),x=Math.min(u,Q-u);return (j%2?-1:1)*x*(K-x)/1000},F=(a,N,K)=>a+delta(a-N,K);
 let nodes=[],errs={span:[],newOnly:[],shared:[],sharedTrunc:[],sharedNearest:[],solarFrameDiff:[]},changes={trunc:0,nearest:0},invalid=0;
 for(let n of Ns)for(let [Rp,U,E] of [[20.185,13.1904,26.018786],[20.205,13.0205,26.0388]]){
  let a=winter(n),b=winter(n+1),span=b.mid-a.mid,start=a.mid-mod(a.mid+Rp,S),d=a.D-b.D,dr=b.r-a.r,events=[];
  for(let j=Math.ceil((a.mid+E)/J);j<Math.ceil((a.mid+Y+E)/J);j++){
   let t=j*J-E,kk=Math.floor((t-start)/S),s=start+kk*S,corr=.082*lunar(t+U)/v(t+U);
   let y=s-a.mid+M*(t-s),node=ri(y),node2=ri(y+(t-a.mid)/span*(d+dr));
   let K=98+24*Math.cos(mod(y,C)*2*Math.PI/C),K2=98+24*Math.cos(mod(y+(t-a.mid)/span*(d+dr),C)*2*Math.PI/C);
   events.push({j,t,corr,y,node,node2,K,K2});
  }
  nodes.push({n,Rp,count:events.length,first:events[0]?.t+events[0]?.corr,last:events.at(-1)?.t+events.at(-1)?.corr});
  for(let i=1;i<events.length;i++){
   const o=events[i-1],z=events[i];
   // Match the same nodal axis: annual winter-relative red coordinate, unwrapped around previous node.
   let N0=o.node,N1=N0+(mod(z.node-N0+C/2,C)-C/2),a0=N0-Q,goal=N1,ref=F(goal,N0,o.K)-F(a0,N0,o.K);
   const getb=d=>Math.max(...rb.map(r=>{let x=r-r0-d;return x+C*Math.floor((goal-x)/C)}));
   const drift=a.r-r0,b0=getb(drift),bt=getb(Math.trunc(drift)),bn=getb(Math.round(drift));
   if(Math.min(b0,bt,bn)<a0){invalid++;continue}
   const bridge=(b,N=N1,K=z.K)=>F(b,N0,o.K)-F(a0,N0,o.K)+F(goal,N,K)-F(b,N,K);
   errs.span.push((goal-a0-ref)*k);errs.newOnly.push((F(goal,N1,z.K)-F(a0,N1,z.K)-ref)*k);errs.shared.push((bridge(b0)-ref)*k);errs.sharedTrunc.push((bridge(bt)-ref)*k);errs.sharedNearest.push((bridge(bn)-ref)*k);
   changes.trunc+=+(Math.abs(bt-b0)>1);changes.nearest+=+(Math.abs(bn-b0)>1);
   errs.solarFrameDiff.push((bridge(b0,N1+(z.node2-z.node),z.K2)-bridge(b0))*k);
  }
 }
 return {scope:"actual V8 arithmetic, no new Swiss ephemeris; GZ140 formula-generated dated nodes, K cosine retained as geometry proxy, not historical exact white path; daily solar rate proxy from GZ144 polynomial finite differences, not source rate table",annual:{years:years.length,relative:Object.fromEntries(Object.entries(rel).map(([s,a])=>[s,stat(a)])),absolute:Object.fromEntries(Object.entries(abs).map(([s,a])=>[s,stat(a)])),redDriftOld:stat(shift),deltaDOld:stat(dd),examples},daily:{n:dailyN,segments:segments.length,quarterLengths:[Math.min(...quarterLengths),Math.max(...quarterLengths)],stats:Object.fromEntries(Object.entries(daily).map(([s,a])=>[s,stat(a)])),rows:segments},nodes:{windows:nodes,events:sum(nodes.map(a=>a.count)),invalid,changes,stats:Object.fromEntries(Object.entries(errs).map(([s,a])=>[s,stat(a)]))}};
}
console.log(JSON.stringify(run(R,rr),null,2));
