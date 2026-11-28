const V=[146764,145573,144029,142130,139877,137271,134446,132353,129475,126948,124777,122960,121496,120462,120852,122122,123752,125730,128063,130753,133377,135712,138511,140955,143046,144782,146163,147154],A=[[855644,990090,1122443],[843326,975679,1105154],[830106,959581,1086529],[815552,942500,1067277],[800370,925147,1048107],[785270,908230,1029726],[770959,892455,1012917],[758009,878471,999323],[746118,866970,989092],[737495,859617,983369],[732669,856421,982151],[731644,857374,985437],[734414,862477,993230],[740981,871734,1005111],[751272,884649,1020361],[763997,899509,1038020],[777387,915898,1056853],[792146,933101,1076107],[807371,950417,1095199],[822354,967136,1113299],[836383,982546,1129700],[849168,996323,1143078],[860611,1007375,1152948],[868864,1014437,1158466],[873482,1017511,1159641],[874465,1016595,1156472],[871813,1011690,1148961],[865527,1002798,1137244]];
function run(V,A){
 const C=365.2575,T=27.5546,Y=365.2425,S=29.530593,M=13.36875,k=360/C,mod=(x,m)=>((x%m)+m)%m,sum=a=>a.reduce((a,b)=>a+b,0),idx=t=>Math.floor(mod(t,T));
 const rates=V.map(x=>x/1e4),cv=[0];for(let i=0;i<27;i++)cv.push(cv.at(-1)+rates[i]);const arc=cv.at(-1)+rates[27]*(T-27);
 const primitive=u=>{let j=Math.floor(u/T),a=u-j*T,i=Math.min(27,Math.floor(a));return j*arc+cv[i]+rates[i]*(a-i)};
 const p=x=>x*(11110000-(325*x+28100)*x)/1e8,q=x=>.11081575-.0005815*x-.00000975*x*(x-1);
 const lunar=u=>{u=mod(u,T);let z=T/2;return u<6.888?-p(u/.082):u<z?-p((z-u)/.082):u<z+6.888?p((u-z)/.082):p((T-u)/.082)};
 const v=u=>{u=mod(u,T);return u<=6.642?1.0962+q(u/.082):u<=7.052?1.0962:u<=20.4193?1.0962-q(Math.abs(T/2-u)/.082):u<=20.8293?1.0962:1.0962+q((T-u)/.082)};
 const solar=t=>{t=mod(t,Y);let z=Y/2,ps=x=>x*(5133200-(31*x+24600)*x)/1e8,ns=x=>x*(4870600-(27*x+22100)*x)/1e8;return t<=88.909225?ps(t):t<z?ns(z-t):t<=z+93.712025?-ns(t-z):-ps(Y-t)};
 const day=t=>Math.floor(t+.06)-.06;
 function frac(d,mid,dusk){let e=23.9*k*Math.PI/180,decl=Math.asin(-Math.sin(e)*Math.cos((d-mid+solar(d-mid))*k*Math.PI/180))*180/Math.PI,dawn=.225-.059204*decl/(23.9*k);return dusk?1-dawn:dawn}
 function bisect(f,l,r){let fl=f(l);if(fl*f(r)>0)throw Error("unbracketed");for(let j=0;j<48;j++){let m=(l+r)/2;if(m===l||m===r)return m;let fm=f(m);if(fl*fm<=0)r=m;else{l=m;fl=fm}}return(l+r)/2}
 const stat=a=>({n:a.length,rmse:a.length?Math.sqrt(sum(a.map(x=>x*x))/a.length):null,max:a.length?Math.max(...a.map(Math.abs)):null,bias:a.length?sum(a)/a.length:null});
 const make=(i,n)=>Array.from({length:n},(_,j)=>rates[mod(i+j,28)]);
 let result={};
 for(let mode of ["none","india"]){
 let rows=[],branch={},special=[],maxExample={},modes=["sequential","civilReindex","fixedTwilightReindex","skip27IfPresent","fractional","physical28terminal","sourceCivil","sourceSequential","koreanCivil","koreanFractional"],end=Object.fromEntries(modes.map(m=>[m,[]])),inside=Object.fromEntries(modes.map(m=>[m,[]])),covered=Object.fromEntries(modes.map(m=>[m,[]]));
 for(let N of [0,19,313,166,319,95,241,47,287,62,222])for(let [Rp,U] of [[20.185,13.1904],[20.205,13.0205]]){
 let mid=N*(3652425-Math.floor(N/100))/1e4,start=mid-mod(mid+Rp,S),ts0=i=>start+i*S/4,d1=i=>{let t=ts0(i);return t+.082*(solar(t-mid)+lunar(t+U))/v(t+U)};
 const corr=t=>mode==="none"?0:(2+29/60)*Math.sin(2*Math.PI*(t-start)/S)*Math.cos(2*Math.PI*((t-start)/S-(t+U)/T));
 const at=i=>{let t=ts0(i),tt=d1(i);if(mode==="none")return tt;let f=x=>(x-t)*360/S-(solar(x-mid)+lunar(x+U))*k;return bisect(x=>f(x)-f(tt)+corr(x),t-.9,t+.9)};
 const shape=t=>M*t-lunar(t+U)+corr(t)/k;
 for(let phase=-8;phase<64;phase++){let old=d1(phase);if(!(old>=mid&&old<mid+Y))continue;let d=day(at(phase)),db=day(at(phase+1)),n=Math.round(db-d),dusk=mod(phase,4)<2;
 let ts=Array.from({length:n+1},(_,j)=>d+j+frac(d+j,mid,dusk)),us=ts.map(t=>t+U),i=idx(us[0]),j=idx(us[n]),m=mod(j-i,28),flags=m-n,cycles=Math.floor(us[n]/T)-Math.floor(us[0]/T),dt=ts[n]-ts[0],extra=dt-n;
 let ii=us.map(idx),seq=make(i,n),rawSeq=make(i,m),source= m>=6&&m<=8?A[i][m-6]/1e4:null,calc=sum(rawSeq),B=(source??calc)-(flags===1?rates[27]:0),has=source!==null;
 const tgt=shape(ts[n])-shape(ts[0]),reference=primitive(us[n])-primitive(us[0]),diff=(tgt-B)/n;
 let civil=ii.slice(0,n).map(x=>rates[x]),fix=Array.from({length:n},(_,j)=>rates[idx(us[0]+j)]),skip=rawSeq.slice();
 if(flags===1){let a=Array.from({length:m},(_,l)=>mod(i+l,28)).indexOf(27);skip.splice(a<0?m-1:a,1)}
 // if shorter, append next sequence rate to maintain n steps; this is explicit negative-control candidate.
 while(skip.length<n)skip.push(rates[mod(i+skip.length,28)]);
 let fractional=us.slice(0,n).map((u,l)=>primitive(us[l+1])-primitive(u));
 let terminal=civil.map((r,l)=>{let u=mod(us[l],T);return u>=27?rates[27]*(T-u)+rates[0]*(1-(T-u)):r});
 let span=ts.slice(0,n).map((t,l)=>ts[l+1]-t),Dk=(tgt-reference)/dt;
 let arrays={sequential:seq,civilReindex:civil,fixedTwilightReindex:fix,skip27IfPresent:skip,fractional,physical28terminal:terminal,sourceCivil:civil.map(x=>x+diff),sourceSequential:seq.map(x=>x+diff),koreanCivil:civil.map((x,l)=>(x+Dk)*span[l]),koreanFractional:fractional.map((x,l)=>x+Dk*span[l])};
 let rec={N,Rp,phase,n,i,j,m,cycles,extra,u0:mod(us[0],T),u1:mod(us[n],T),indices:ii,source,calc,B,tgt,reference,errors:{}};
 // For raw rate families compare to adjusted table B, NOT target; for compensated families compare to independent shape target.
 for(let [key,arr] of Object.entries(arrays)){let compensated=key.startsWith("source")||key.startsWith("korean"),target=compensated?tgt:B,err=(sum(arr)-target)*k;end[key].push(err);if(has)covered[key].push(err);rec.errors[key]=err;
 if(!maxExample[key]||Math.abs(err)>Math.abs(maxExample[key].error))maxExample[key]={N,Rp,phase,n,m,cycles,error:err};
 if(compensated){let z=0;for(let l=0;l<n-1;l++){z+=arr[l];inside[key].push((z-(shape(ts[l+1])-shape(ts[0])))*k)}}
 }
 const cat=`${flags}/${cycles}`;(branch[cat]??=[]).push(rec);if(flags!==0&&cycles===0)special.push(rec);rows.push(rec);
 }}
 result[mode]={n:rows.length,branch:Object.fromEntries(Object.entries(branch).map(([c,a])=>[c,{n:a.length,extra:stat(a.map(x=>x.extra)),end:Object.fromEntries(modes.map(m=>[m,stat(a.map(x=>x.errors[m]))]))}])),end:Object.fromEntries(modes.map(m=>[m,stat(end[m])])),covered:Object.fromEntries(modes.map(m=>[m,stat(covered[m])])),interior:Object.fromEntries(modes.filter(m=>inside[m].length).map(m=>[m,stat(inside[m])])),maxExample,special,rows};
 }
 return {scope:"V8 source table vs regenerated missing columns, historical-formula dates; independent shape is prior analytic lunar model, not actual sky. Korean fractional matched closure is definitional; no recovered Korean cumulative table. No white-path active-quadrant integration this round.",result};
}
console.log(JSON.stringify(run(V,A),null,2));
