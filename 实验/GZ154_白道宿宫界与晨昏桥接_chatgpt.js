const R=[12.1,9.2,16.3,5.6,6.5,19.1,10.4,25.2,7.2,11.35,8.9575,15.4,17.1,8.6,16.6,11.8,15.6,11.3,17.4,0.05,11.1,33.3,2.2,13.3,6.3,17.25,18.75,17.3],W=[12.87,9.56,16.4,5.48,6.27,17.95,9.59,23.47,6.9,11.12,9.0075,15.95,18.32,9.34,17.87,12.36,15.81,11.08,16.5,0.05,10.28,31.03,2.11,13,6.31,17.79,20.09,18.75],rr=[0,1.0865,2.1728,3.2588,4.3445,5.4294,6.5137,7.597,8.6793,9.7605,10.8406,11.9192,12.9964,14.0719,15.1459,16.2179,17.2883,18.3567,19.423,20.4872,21.5494,22.6093,23.6668,24.7222,25.7752,26.8258,27.874,28.9196,29.9628,31.0036,32.0418,33.0773,34.1105,35.1411,36.1691,37.1945,38.2174,39.2377,40.2554,41.2706,42.2832,43.2934,44.3009,45.3058,46.3085,47.3085,48.3059,49.301,50.2935,51.2836,52.2712,53.2563,54.239,55.2193,56.1973,57.1728,58.1459,59.1167,60.0852,61.0513,62.0152,62.9768,63.9362,64.8934,65.8485,66.8014,67.7523,68.701,69.648,70.593,71.5357,72.4769,73.4161,74.3546,75.2899,76.2242,77.1571,78.0886,79.019,79.9476,80.8751,81.8016,82.7271,83.6515,84.5753,85.4981,86.4203,87.3418,88.263,89.184,90.1044,91.0248];
function run(R,W,rr,prior){
 const C=365.2575,Q=C/4,Y=365.2425,S=29.530593,J=27.212224,T=27.5546,M=13.36875,k=360/C,mod=(x,m)=>((x%m)+m)%m,wrap=x=>mod(x+C/2,C)-C/2;
 const sum=a=>a.reduce((s,x)=>s+x,0),cum=a=>a.map((_,i)=>sum(a.slice(0,i))),rb=cum(R),wb=cum(W),r0=mod(rb[10]+6+315.1075,C);
 const V=[14.6764,14.5573,14.4029,14.213,13.9877,13.7271,13.4446,13.2353,12.9475,12.6948,12.4777,12.296,12.1496,12.0462,12.0852,12.2122,12.3752,12.573,12.8063,13.0753,13.3377,13.5712,13.8511,14.0955,14.3046,14.4782,14.6163,14.7154];
 const stat=a=>({n:a.length,rmse:a.length?Math.sqrt(sum(a.map(x=>x*x))/a.length):null,max:a.length?a.reduce((s,x)=>Math.max(s,Math.abs(x)),0):null,bias:a.length?sum(a)/a.length:null});
 const xx=rr.concat(Q),yy=rr.map((_,i)=>i).concat(Q);
 function interp(a,x,y){let i=1;while(i<x.length-1&&x[i]<a)i++;return y[i-1]+(a-x[i-1])*(y[i]-y[i-1])/(x[i]-x[i-1])}
 function four(a,x,y){let n=Math.floor(a/Q),u=a-n*Q,z=mod(n,2)===0?interp(u,x,y):Q-interp(Q-u,x,y);return n*Q+z}
 const h=x=>four(x,xx,yy),ri=x=>four(x,yy,xx);
 const p=x=>x*(11110000-(325*x+28100)*x)/1e8,q=x=>.11081575-.0005815*x-.00000975*x*(x-1);
 const lunar=u=>{u=mod(u,T);let z=T/2;return u<6.888?-p(u/.082):u<z?-p((z-u)/.082):u<z+6.888?p((u-z)/.082):p((T-u)/.082)};
 const v=u=>{u=mod(u,T);return u<=6.642?1.0962+q(u/.082):u<=7.052?1.0962:u<=20.4193?1.0962-q(Math.abs(T/2-u)/.082):u<=20.8293?1.0962:1.0962+q((T-u)/.082)};
 const solar=t=>{t=mod(t,Y);let z=Y/2,ps=x=>x*(5133200-(31*x+24600)*x)/1e8,ns=x=>x*(4870600-(27*x+22100)*x)/1e8;return t<=88.909225?ps(t):t<z?ns(z-t):t<=z+93.712025?-ns(t-z):-ps(Y-t)};
 const day=t=>Math.floor(t+.06)-.06,idx=t=>Math.floor(mod(t,T));
 function frac(d,mid,dusk){let e=23.9*k*Math.PI/180,decl=Math.asin(-Math.sin(e)*Math.cos((d-mid+solar(d-mid))*k*Math.PI/180))*180/Math.PI, dawn=.225-.059204*decl/(23.9*k);return dusk?1-dawn:dawn}
 const cv=[0];for(let i=0;i<27;i++)cv.push(cv.at(-1)+V[i]);const arc=cv.at(-1)+V[27]*(T-27);
 const primitive=u=>{let j=Math.floor(u/T),a=u-j*T,i=Math.min(27,Math.floor(a));return j*arc+cv[i]+V[i]*(a-i)};
 function bisect(f,l,r){let fl=f(l),fr=f(r);if(fl*fr>0)throw Error("unbracketed "+l+" "+r);for(let i=0;i<48;i++){let m=(l+r)/2;if(m===l||m===r)return m;let fm=f(m);if(fl*fm<=0){r=m;fr=fm}else{l=m;fl=fm}}return (l+r)/2}
 function original(y){let z=mod(y,C),winter=z<C/2,u=mod(z,C/2),initial=u<=Q,x=initial?u:C/2-u,d=14.66*x/Q,L=14.66-d,K=98+(winter?-1:1)*24*x/Q,N=winter?Q+(initial?L:-L):3*Q+(initial?-L:L);return {N,K}}
 const delta=(a,K)=>{let j=Math.floor(mod(a,C)/Q),u=mod(a,Q),x=Math.min(u,Q-u);return (j%2?-1:1)*x*(K-x)/1000};
 const F=(r,e)=>r+delta(r-e.N,e.K);
 const pr=Array.from({length:12},(_,i)=>r0+ri(wb[11]+12.6491-(-four(-r0,xx,yy)))+i*C/12);
 function cls(x,b){const z=mod(x-b[0],C);let out=0;for(let j=1;j<b.length;j++)if(mod(b[j]-b[0],C)<=z)out=j;return out}
 const Ns=[0,19,313,166,319,95,241,47,287,62,222];
 const result={};
 let nodeRegen=0,nodeMax=0;
 for(const model of ["none","india"]){
  let o={fixedGrid:0,segments:0,dailyPoints:0,crossSegments:0,tableCrossDays:0,oldVsCorrectedCivilDays:0,anchorClassSwitch:0,tableSelectDifferent:0,tableSelectMonthIndexDifferent:0,periodMixed:{mansion:0,palace:0},classInvariant:{mansion:0,palace:0},wrongBounds:{mansion:0,palace:0},oldTableBounds:{mansion:0,palace:0},crossClassErrors:{mansion:0,palace:0},localMonotonicViolations:0,stitchedMonotonicViolations:0,invalidLocalDays:0,quadrantCrossCounts:[0,0,0,0],twoOrMoreQuarterSteps:0,offsets:[],jump:[],switchIndexDifference:[],activeLengths:[],dailyResidual:{raw:[],linear:[],table:[],integral:[],shape:[],rawCross:[],tableCross:[],integralCross:[],shapeCross:[],rawNonCross:[],tableNonCross:[],integralNonCross:[],shapeNonCross:[]},segmentClosure:{raw:[],table:[],integral:[],shape:[]},classMismatch:{linear:[0,0],table:[0,0],integral:[0,0],shape:[0,0]},crossSamples:0,nonCrossSamples:0,windows:[]};
  for(let N of Ns)for(let [Rp,U,E] of [[20.185,13.1904,26.018786],[20.205,13.0205,26.0388]]){
   let cent=Math.floor(N/100),mid=N*(3652425-cent)/1e4,rWinter=r0+(mod(N*(3652425-cent)+3151075,3652575+cent)-3151075)/1e4,start=mid-mod(mid+Rp,S);
   const ss=x=>x-mid+solar(x-mid), ts0=i=>start+i*S/4,d1=i=>{let t=ts0(i);return t+.082*(solar(t-mid)+lunar(t+U))/v(t+U)};
   const correction=t=>model==="none"?0:(2+29/60)*Math.sin(2*Math.PI*(t-start)/S)*Math.cos(2*Math.PI*((t-start)/S-(t+U)/T));
   const shape=x=>M*x-lunar(x+U)+correction(x)/k;
   let ia=Array.from({length:73},(_,i)=>i-8),old=ia.map(d1),at=ia.map((i,j)=>{
    if(model==="none")return old[j];let t=ts0(i),tt=old[j],F=x=>(x-t)*360/S-(solar(x-mid)+lunar(x+U))*k;return bisect(x=>F(x)-F(tt)+correction(x),t-.9,t+.9)
   }),off=ia.map((i,j)=>ss(at[j])+i*Q-shape(at[j]));
   const H=t=>{let j=1;while(j<at.length-1&&at[j]<t)j++;return shape(t)+off[j-1]+(t-at[j-1])*(off[j]-off[j-1])/(at[j]-at[j-1])};
   const red=t=>ri(H(t));
   let events=[];
   for(let j=Math.ceil((mid+E-70)/J);j<Math.ceil((mid+Y+E+70)/J);j++){
    let t=j*J-E,m=Math.floor((t-start)/S),s=start+m*S,corr=.082*lunar(t+U)/v(t+U),y=s-mid+M*(t-s),src=original(y);events.push({j,t,t1:t+corr,m,...src,offset:0});
    if(model==="none"&&t>=mid&&t<mid+Y){let a=prior.find(x=>x.n===N&&x.Rp===Rp&&x.j===j);if(!a)throw Error("missing GZ153 event");nodeRegen++;nodeMax=Math.max(nodeMax,Math.abs(t-a.t),Math.abs(corr-a.corr),Math.abs(src.N-a.src.N),Math.abs(src.K-a.src.K))}
   }
   for(let i=1;i<events.length;i++){let a=events[i-1],b=events[i],x=red(b.t1);b.offset=a.offset+F(x,a)-F(x,b);if(b.t>=mid&&b.t<mid+Y){o.jump.push((F(x,b)-F(x,a))*k);o.offsets.push(b.offset*k);}}
   const select=(t,corrected=true)=>{let i=0;while(i<events.length-1&&(corrected?events[i+1].t1:events[i+1].t)<=t)i++;return i};
   const coord=(t,stitched=true)=>{let e=events[select(t)];return F(red(t),e)+(stitched?e.offset:0)};
   const bM=rb.map(b=>b-rWinter),bP=pr.map(b=>b-rWinter);
   const bounds=(b,e,stitched=true)=>b.map(x=>F(x,e)+(stitched?e.offset:0));
   const qindex=(t,e)=>Math.floor((red(t)-e.N)/Q);
   let ws={N,Rp,n:0,crossSegments:0,crossDays:0,phaseCivilChanges:0};
   for(let j=0;j<ia.length-1;j++){
    if(!(old[j]>=mid&&old[j]<mid+Y))continue;
    const do0=day(old[j]),do1=day(old[j+1]);o.fixedGrid+=Math.round(do1-do0)-1;
    let a=at[j],b=at[j+1],d=day(a),db=day(b),n=Math.round(db-d),dusk=mod(ia[j],4)<2;
    if(d!==do0){o.oldVsCorrectedCivilDays++;ws.phaseCivilChanges++}
    if(n<2)throw Error("short segment");o.segments++;
    let ts=Array.from({length:n+1},(_,l)=>d+l+frac(d+l,mid,dusk));
    let tableIDs=ts.map(t=>select(t)),cross=tableIDs[0]!==tableIDs.at(-1);
    if(cross){o.crossSegments++;ws.crossSegments++}
    const vals=ts.map(t=>coord(t)),local=ts.map(t=>coord(t,false)),direct=vals.slice(1,-1);
    const nightV0=V[idx(d+U)],nightV1=V[idx(db+U)];
    // Source-style phase->midnight->twilight: a single midnight-indexed daily rate.
    const ya=coord(a)+(ts[0]-a)*nightV0,yb=coord(b)+(ts.at(-1)-b)*nightV1;
    let inc=Array.from({length:n},(_,l)=>V[idx(d+l+U)]);
    let iinc=ts.slice(0,-1).map((t,l)=>primitive(ts[l+1]+U)-primitive(t+U));
    let sinc=ts.slice(0,-1).map((t,l)=>shape(ts[l+1])-shape(t));
    const diff=yb-ya;
    let models={raw:inc,linear:Array(n).fill(diff/n),table:inc.map(x=>x+(diff-sum(inc))/n),integral:iinc.map(x=>x+(diff-sum(iinc))/n),shape:sinc.map(x=>x+(diff-sum(sinc))/n)};
    for(let key of ["raw","table","integral","shape"])o.segmentClosure[key].push((sum(models[key])-diff)*k);
    let pred={};for(let [key,vv] of Object.entries(models)){let z=ya;pred[key]=vv.map(x=>(z+=x))}
    for(let l=1;l<n;l++){
      let t=ts[l],e=events[tableIDs[l]],pre=events[Math.max(0,tableIDs[l]-1)],r=red(t),w=vals[l],bm=bounds(bM,e),bp=bounds(bP,e),cm=cls(r,bM),cp=cls(r,bP);o.dailyPoints++;ws.n++;
      o.crossSamples+=+cross;o.nonCrossSamples+=+!cross;
      o.classInvariant.mansion+=+(cls(w,bm)!==cm);o.classInvariant.palace+=+(cls(w,bp)!==cp);
      o.wrongBounds.mansion+=+(cls(w-e.offset,bM)!==cm);o.wrongBounds.palace+=+(cls(w-e.offset,bP)!==cp);
      o.oldTableBounds.mansion+=+(cls(w,bounds(bM,pre))!==cm);o.oldTableBounds.palace+=+(cls(w,bounds(bP,pre))!==cp);
      if(select(t,false)!==tableIDs[l])o.tableSelectDifferent++;
      // Not historical rule: use most recent mean new moon's table as a frozen monthly proxy.
      let m=Math.floor((t-start)/S),tm=start+m*S,ei=select(tm);if(ei!==tableIDs[l])o.tableSelectMonthIndexDifferent++;
      o.periodMixed.mansion+=+(cls(w,bounds(bM,events[ei]))!==cm);o.periodMixed.palace+=+(cls(w,bounds(bP,events[ei]))!==cp);
      for(let key of Object.keys(models)){let er=(pred[key][l-1]-w)*k;o.dailyResidual[key].push(er);if(key!=="linear")o.dailyResidual[key+(cross?"Cross":"NonCross")].push(er);
       if(key!=="raw"){o.classMismatch[key][0]+=+(cls(pred[key][l-1],bm)!==cm);o.classMismatch[key][1]+=+(cls(pred[key][l-1],bp)!==cp)}
      }
      if(tableIDs[l]!==tableIDs[l-1]){o.tableCrossDays++;ws.crossDays++}
      if(local[l]<=local[l-1])o.localMonotonicViolations++;if(vals[l]<=vals[l-1])o.stitchedMonotonicViolations++;
      let q0=qindex(ts[l-1],events[tableIDs[l-1]]),q1=qindex(t,e);
      if(tableIDs[l]===tableIDs[l-1]){let diffQ=q1-q0;if(diffQ>1)o.twoOrMoreQuarterSteps++;if(diffQ===1)o.quadrantCrossCounts[mod(q0,4)]++}
    }
   }o.windows.push(ws)
  }
  for(let key of ["jump","offsets"])o[key]=stat(o[key]);
  o.dailyResidual=Object.fromEntries(Object.entries(o.dailyResidual).map(([s,a])=>[s,stat(a)]));
  o.segmentClosure=Object.fromEntries(Object.entries(o.segmentClosure).map(([s,a])=>[s,stat(a)]));
  result[model]=o
 }
 return {scope:"V8 actual numerical experiment; ancient lunar/solar formulas and GZ153 dates regenerated. Ecliptic->red assumes beta=0; white map and stitched offsets are conditional proxies. Direct same-model white path is internal reference, not true Moon. Daily interpolation uses original 28-day rate array, approximate twilight fraction, no exact historical active-quadrant index table. Corrected India shape is modern historical proxy, not original Shoushi.",nodeRegen,nodeMax,models:result}
}
const fs=require('fs'),path=require('path');const prior=JSON.parse(fs.readFileSync(path.join(__dirname,'GZ153_原定折限296事件274跨交实跑_chatgpt.json'),'utf8')).records;
console.log(JSON.stringify(run(R,W,rr,prior),null,2));
