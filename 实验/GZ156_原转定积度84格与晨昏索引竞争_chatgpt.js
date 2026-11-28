const V=[146764,145573,144029,142130,139877,137271,134446,132353,129475,126948,124777,122960,121496,120462,120852,122122,123752,125730,128063,130753,133377,135712,138511,140955,143046,144782,146163,147154],A=[[855644,990090,1122443],[843326,975679,1105154],[830106,959581,1086529],[815552,942500,1067277],[800370,925147,1048107],[785270,908230,1029726],[770959,892455,1012917],[758009,878471,999323],[746118,866970,989092],[737495,859617,983369],[732669,856421,982151],[731644,857374,985437],[734414,862477,993230],[740981,871734,1005111],[751272,884649,1020361],[763997,899509,1038020],[777387,915898,1056853],[792146,933101,1076107],[807371,950417,1095199],[822354,967136,1113299],[836383,982546,1129700],[849168,996323,1143078],[860611,1007375,1152948],[868864,1014437,1158466],[873482,1017511,1159641],[874465,1016595,1156472],[871813,1011690,1148961],[865527,1002798,1137244]];
function run(V,A){
 const C=365.2575,T=27.5546,Y=365.2425,S=29.530593,M=13.36875,k=360/C,mod=(x,m)=>((x%m)+m)%m,sum=a=>a.reduce((a,b)=>a+b,0);
 const stat=a=>({n:a.length,rmse:a.length?Math.sqrt(sum(a.map(x=>x*x))/a.length):null,max:a.length?Math.max(...a.map(Math.abs)):null,bias:a.length?sum(a)/a.length:null});
 const total=(i,m)=>sum(Array.from({length:m},(_,j)=>V[mod(i+j,28)]));
 let cells=[],shiftTests={};
 for(let sh=-2;sh<=2;sh++){let e=[];for(let i=0;i<28;i++)for(let j=0;j<3;j++)e.push((A[i][j]-total(i+sh,j+6))/1e4);shiftTests[sh]={exact:e.filter(x=>x===0).length,...stat(e)}}
 for(let i=0;i<28;i++)for(let j=0;j<3;j++){const v=total(i,j+6);cells.push({i,m:j+6,printed:A[i][j],sum:v,diff:A[i][j]-v})}
 const cv=[0];for(let i=0;i<27;i++)cv.push(cv.at(-1)+V[i]/1e4);const arc=cv.at(-1)+V[27]/1e4*(T-27);
 const primitive=u=>{let j=Math.floor(u/T),a=u-j*T,i=Math.min(27,Math.floor(a));return j*arc+cv[i]+V[i]/1e4*(a-i)};
 const p=x=>x*(11110000-(325*x+28100)*x)/1e8,q=x=>.11081575-.0005815*x-.00000975*x*(x-1);
 const lunar=u=>{u=mod(u,T);let z=T/2;return u<6.888?-p(u/.082):u<z?-p((z-u)/.082):u<z+6.888?p((u-z)/.082):p((T-u)/.082)};
 const v=u=>{u=mod(u,T);return u<=6.642?1.0962+q(u/.082):u<=7.052?1.0962:u<=20.4193?1.0962-q(Math.abs(T/2-u)/.082):u<=20.8293?1.0962:1.0962+q((T-u)/.082)};
 const solar=t=>{t=mod(t,Y);let z=Y/2,ps=x=>x*(5133200-(31*x+24600)*x)/1e8,ns=x=>x*(4870600-(27*x+22100)*x)/1e8;return t<=88.909225?ps(t):t<z?ns(z-t):t<=z+93.712025?-ns(t-z):-ps(Y-t)};
 const day=t=>Math.floor(t+.06)-.06;
 function frac(d,mid,dusk){let e=23.9*k*Math.PI/180,decl=Math.asin(-Math.sin(e)*Math.cos((d-mid+solar(d-mid))*k*Math.PI/180))*180/Math.PI,dawn=.225-.059204*decl/(23.9*k);return dusk?1-dawn:dawn}
 function bisect(f,l,r){let fl=f(l),fr=f(r);if(fl*fr>0)throw Error("unbracketed");for(let j=0;j<48;j++){let m=(l+r)/2;if(m===l||m===r)return m;let fm=f(m);if(fl*fm<=0){r=m;fr=fm}else{l=m;fl=fm}}return (l+r)/2}
 const policies={floor:t=>Math.floor(mod(t,T)),nearest:t=>mod(Math.round(mod(t,T)),28),ceil:t=>mod(Math.ceil(mod(t,T)),28),floor28:t=>Math.floor(mod(t,28)),scaled28:t=>Math.floor(mod(t,T)*28/T)};
 const results={};
 for(let mode of ["none","india"]){
 let rows=[];
 for(let N of [0,19,313,166,319,95,241,47,287,62,222])for(let [Rp,U] of [[20.185,13.1904],[20.205,13.0205]]){
 let mid=N*(3652425-Math.floor(N/100))/1e4,start=mid-mod(mid+Rp,S),ts0=i=>start+i*S/4,d1=i=>{let t=ts0(i);return t+.082*(solar(t-mid)+lunar(t+U))/v(t+U)};
 const corr=t=>mode==="none"?0:(2+29/60)*Math.sin(2*Math.PI*(t-start)/S)*Math.cos(2*Math.PI*((t-start)/S-(t+U)/T));
 const at=i=>{let t=ts0(i),tt=d1(i);if(mode==="none")return tt;const f=x=>(x-t)*360/S-(solar(x-mid)+lunar(x+U))*k;return bisect(x=>f(x)-f(tt)+corr(x),t-.9,t+.9)};
 for(let i=-8;i<64;i++){let old=d1(i);if(!(old>=mid&&old<mid+Y))continue;
 let a=at(i),b=at(i+1),d=day(a),db=day(b),n=Math.round(db-d),dusk=mod(i,4)<2,t0=d+frac(d,mid,dusk),t1=db+frac(db,mid,dusk);
 rows.push({N,Rp,i,n,t0:t0+U,t1:t1+U,ref:primitive(t1+U)-primitive(t0+U)})}
 }
 let models={};for(let [name,idx] of Object.entries(policies)){
 let hist={},coverage=0,missing=[],exceptions=[],trig=0,trigMissing=0,raw=[],printed=[],sumCover=[],hybrid=[],triggerPrinted=[],triggerSum=[],trueShift=[],nminus=[],nplus=[],closure=[],closureSum=[],branchCross=0,usedCells={};
 for(let r of rows){
 let i=idx(r.t0),j=idx(r.t1),m=mod(j-i,28),flag=m===r.n+1,calc=total(i,m),has=m>=6&&m<=8,val=has?A[i][m-6]:calc,sub=flag?V[27]:0,base=(val-sub)/1e4;
 hist[m-r.n]=(hist[m-r.n]??0)+1;trig+=+flag;trigMissing+=+(flag&&!has);
 if(has){coverage++;usedCells[i+"/"+m]=(usedCells[i+"/"+m]??0)+1;printed.push((base-r.ref)*k);sumCover.push(((calc-sub)/1e4-r.ref)*k);if(flag){triggerPrinted.push((base-r.ref)*k);triggerSum.push(((calc-sub)/1e4-r.ref)*k)}}else missing.push({...r,i,j,m,flag});
 raw.push((calc/1e4-r.ref)*k);hybrid.push((base-r.ref)*k);trueShift.push((val-calc)/1e4*k);
 const daily=total(i,r.n)/1e4;closure.push((daily-base)*k);closureSum.push((daily-(calc-sub)/1e4)*k);
 if(m<r.n)nminus.push({...r,i,j,m});
 if(flag){let seq=Array.from({length:m},(_,l)=>mod(i+l,28));if(!seq.includes(27))exceptions.push({...r,i,j,m});else branchCross++;}
 }
 models[name]={n:rows.length,hist,coverage,missing,trig,trigMissing,branchCross,exceptions,nminus,usedCells,rmse:{raw:stat(raw),sourceOnly:stat(printed),sumSameCoverage:stat(sumCover),hybrid:stat(hybrid),triggerSourceOnly:stat(triggerPrinted),triggerSumSameCoverage:stat(triggerSum),sourceMinusSum:stat(trueShift),dailyEndpointClosure:stat(closure),dailyEndpointClosureSumOnly:stat(closureSum)}};
 }
 results[mode]=models;
 }
 return {scope:"V8 exact integer 28-row rate and 84 published cells, Daizhige electronic reading; no scanned leaf. Missing m outside 6..8 not source lookup; hybrid regenerated sum explicitly separated. Fractional integral reference internal, not historical astronomical observation.",cells,mismatches:cells.filter(x=>x.diff!==0),shiftTests,cycle:{sum28:sum(V)/1e4,fractional27:arc,meanCycle:M*T,extreme:V[27]/1e4},results};
}
console.log(JSON.stringify(run(V,A),null,2));
