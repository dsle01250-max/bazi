// GZ151 executed V8 core; GZ150 arrays reused verbatim.
const R=[12.1,9.2,16.3,5.6,6.5,19.1,10.4,25.2,7.2,11.35,8.9575,15.4,17.1,8.6,16.6,11.8,15.6,11.3,17.4,0.05,11.1,33.3,2.2,13.3,6.3,17.25,18.75,17.3],W=[12.87,9.56,16.4,5.48,6.27,17.95,9.59,23.47,6.9,11.12,9.0075,15.95,18.32,9.34,17.87,12.36,15.81,11.08,16.5,0.05,10.28,31.03,2.11,13,6.31,17.79,20.09,18.75],rr=[0,1.0865,2.1728,3.2588,4.3445,5.4294,6.5137,7.597,8.6793,9.7605,10.8406,11.9192,12.9964,14.0719,15.1459,16.2179,17.2883,18.3567,19.423,20.4872,21.5494,22.6093,23.6668,24.7222,25.7752,26.8258,27.874,28.9196,29.9628,31.0036,32.0418,33.0773,34.1105,35.1411,36.1691,37.1945,38.2174,39.2377,40.2554,41.2706,42.2832,43.2934,44.3009,45.3058,46.3085,47.3085,48.3059,49.301,50.2935,51.2836,52.2712,53.2563,54.239,55.2193,56.1973,57.1728,58.1459,59.1167,60.0852,61.0513,62.0152,62.9768,63.9362,64.8934,65.8485,66.8014,67.7523,68.701,69.648,70.593,71.5357,72.4769,73.4161,74.3546,75.2899,76.2242,77.1571,78.0886,79.019,79.9476,80.8751,81.8016,82.7271,83.6515,84.5753,85.4981,86.4203,87.3418,88.263,89.184,90.1044,91.0248];
function run(R,W,rr){
 const C=365.2575,Q=C/4,T=91.3125,k=360/C, mod=(x,m)=>((x%m)+m)%m, wrap=x=>mod(x+180,360)-180, sum=a=>a.reduce((s,x)=>s+x,0), cum=a=>a.map((_,i)=>sum(a.slice(0,i))),rb=cum(R),wb=cum(W),r0=mod(rb[10]+6+315.1075,C);
 const interp=(a,x,y)=>{let i=1;while(i<x.length-1&&x[i]<a)i++;return y[i-1]+(a-x[i-1])*(y[i]-y[i-1])/(x[i]-x[i-1])};
 const xx=rr.concat(T),yy=rr.map((_,i)=>i).concat(T);
 function f(a,mode,q=Q,inverse=false){let n=Math.floor(a/q),u=a-n*q,v=n%2===0?u:q-u;let x=xx,y=yy;if(mode==="canonical"){x=rr.concat(q);y=rr.map((_,i)=>i).concat(q)}if(inverse)[x,y]=[y,x];
 let z=mode==="normalized"?interp(v*T/q,x,y)*q/T:interp(v,x,y);return n*q+(n%2===0?z:q-z)}
 function stat(a){return {n:a.length,rmse:Math.sqrt(sum(a.map(x=>x*x))/a.length),max:Math.max(...a.map(Math.abs))}}
 let grid=Array.from({length:36000},(_,i)=>i*C/36000);
 let endpoint={q:Q,t:T,gap:Q-T,fourTail:4*T,closureGap:C-4*T,canonicalVsExtrapolate:stat(grid.map(a=>(f(a,"canonical")-f(a,"extrapolate"))*k)),canonicalVsNormalized:stat(grid.map(a=>(f(a,"canonical")-f(a,"normalized"))*k)),roundtrip:Object.fromEntries(["canonical","extrapolate","normalized"].map(m=>[m,stat(grid.map(a=>(f(f(a,m),m,Q,true)-a)*k))])),seamGapClamped:0};
 // Both end values are identical in raw table, so extending the last line leaves a small seam.
 endpoint.seamGapClamped=(Q-T)*k;
 endpoint.seamGapExtrapolated=(f(Q-1e-10,"extrapolate")-Q)*k;
 let base={};
 for(let m of ["canonical","extrapolate","normalized"]){let b=rb.map(r=>f(r-r0,m));let wid=b.map((r,i)=>mod(b[(i+1)%28]-r,C));base[m]={width:stat(wid.map((r,i)=>r-W[i])),winterY:mod(-b[0],C)}}
 function winter(n){let sg=Math.sign(n),cent=Math.floor(Math.abs(n)/100),y=3652425-sg*cent,c=3652575+sg*cent;return {c:c/10000,dr:(mod(n*y+3151075,c)-3151075)/10000}}
 let years=Array.from({length:1001},(_,i)=>i-500), main=years.filter(n=>[0,19,313,166,319,95,241,47,287,62,222].includes(n));
 const poff=[12.6491,1.7363,3.7456,6.8805,8.3494,3.8680,15.2606,10.0797,1.1452,3.0115,3.7685,2.0638],pidx=[11,14,16,18,21,23,25,27,2,5,7,9],P=wb[pidx[0]]+poff[0],yw=base.canonical.winterY,pr=Array.from({length:12},(_,i)=>r0+f(P-yw,"canonical",Q,true)+i*C/12);
 const bounds=(a,dr,m="canonical",q=Q)=>a.map(r=>f(r-r0-dr,m,q)*360/(4*q));
 let rows={};
 for(let [name,a] of [["mansion",rb],["palace",pr]]){
  let res={};for(let [mode,fn] of [["truncate",x=>Math.trunc(x)],["nearest",Math.round],["floor",Math.floor]]){
   for(let [tag,ns] of [["all",years],["prior",main]]){let err=[];for(let n of ns){let dr=winter(n).dr,one=bounds(a,dr),two=bounds(a,fn(dr));err.push(...one.map((x,i)=>wrap(two[i]-x)))}res[mode+"_"+tag]=stat(err)}}
  for(let [mode,fn] of [["tail_normalized", (r,dr,c)=>bounds(r,dr,"normalized")],["variable_full_scale", (r,dr,c)=>bounds(r.map(x=>r0+(x-r0)*c/C),dr,"normalized",c/4)]]){let err=[];for(let n of years){let {dr,c}=winter(n),one=bounds(a,dr),two=fn(a,dr,c);err.push(...one.map((x,i)=>wrap(two[i]-x)))}res[mode]=stat(err)}
  rows[name]=res;
 }
 let triggers={};for(let n of years){let d=winter(n).dr,prev=winter(n-1).dr;for(let [mode,fn] of [["truncate",Math.trunc],["nearest",Math.round],["floor",Math.floor]])if(fn(d)!==fn(prev))(triggers[mode]??=[]).push(n)}
 // White-circle synthetic control: same ancient-style monotone delta operator, a known node retreat of 1.46408 old degrees;
 // K and node positions synthetic, NOT historic dated node table.
 const delta=(a,K)=>{let j=Math.floor(mod(a,C)/Q),u=mod(a,Q),x=Math.min(u,Q-u);return (j%2?-1:1)*x*(K-x)/1000};
 const F=(a,N,K)=>a+delta(a-N,K);
 let cross={fixed:[],sharedContinuous:[],sharedTruncate:[],sharedNearest:[]},changed={truncate:0,nearest:0}, total=0;
 for(let n of main){let dr=winter(n).dr;for(let j=0;j<360;j++){
  let old=j*C/360,newN=old-1.46408,a=old-Q,K=98+24*Math.cos(j*Math.PI/180),K2=98+24*Math.cos((j-1.46408*k)*Math.PI/180);
  // active length candidate evaluated from a to newN along positive direction; choose newN+Q instead to ensure interval around one quadrant
  let goal=newN,ref=F(goal,old,K)-F(a,old,K);
  const getb=d=>{let bs=rb.map(b=>mod(b-r0-d,C));return Math.max(...bs.map(b=>b+C*Math.floor((goal-b)/C)))};
  let b=getb(dr),bt=getb(Math.trunc(dr)),bn=getb(Math.round(dr));
  const bridge=b=>F(b,old,K)-F(a,old,K)+F(goal,newN,K2)-F(b,newN,K2);
  cross.fixed.push((Q-ref)*k);cross.sharedContinuous.push((bridge(b)-ref)*k);cross.sharedTruncate.push((bridge(bt)-ref)*k);cross.sharedNearest.push((bridge(bn)-ref)*k);
  changed.truncate+=Math.abs(b-bt)>.999999?1:0;changed.nearest+=Math.abs(b-bn)>.999999?1:0;total++;
 }}
 return {endpoint,base,rows,triggers,white:{n:total,stats:Object.fromEntries(Object.entries(cross).map(([m,a])=>[m,stat(a)])),boundaryPositionShiftOver1OldDegree:changed,scope:"synthetic nodes and K cosine; reference old chart extended, not observed historical active quadrant"}};
}
console.log(JSON.stringify(run(R,W,rr),null,2));
