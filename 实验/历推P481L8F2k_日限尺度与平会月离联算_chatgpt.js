// Exact rational arithmetic, four solar proxies and ordinary-only lunar candidates; no historical-date authentication.
const run = ()=>{
 const A=1242n,B=2263n,G=46644n,M=36677n,T=62356n,N=1008840n;
 const abs=x=>x<0n?-x:x,gcd=(a,b)=>b?gcd(b,a%b):abs(a),mod=(a,b)=>(a%b+b)%b;
 const q=(n,d=1n)=>{if(d<0n){n=-n;d=-d}let g=gcd(n,d);return[n/g,d/g]},add=(a,b)=>q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>add(a,[-b[0],b[1]]),mul=(a,b)=>q(a[0]*b[0],a[1]*b[1]),div=(a,b)=>q(a[0]*b[1],a[1]*b[0]),floor=a=>(a[0]-mod(a[0],a[1]))/a[1],rem=(a,b)=>sub(a,mul(q(floor(div(a,b))),b)),val=a=>Number(a[0])/Number(a[1]),cmp=(a,b)=>a[0]*b[1]-b[0]*a[1],eq=(a,b)=>cmp(a,b)===0n,near=a=>floor(add(a,q(1n,2n))),check=(x,m)=>{if(!x)throw Error(m)};
 const Y=q(34072933n,2n*G),step=div(Y,q(24n)),period=q(T,B),winter=mul(q(N),Y);
 const D=[50,43,36,36,43,50,-50,-43,-36,-36,-43,-50,-50,-43,-36,-36,-43,-50,50,43,36,36,43,50];
 const C=[0,28,52,72,92,116,144,116,92,72,52,28,0,-28,-52,-72,-92,-116,-144,-116,-92,-72,-52,-28,0];
 const S=[0,50,93,129,165,208,258,208,165,129,93,50,0,-50,-93,-129,-165,-208,-258,-208,-165,-129,-93,-50];
 const V=[68,61,53,42,31,18,null,-7,-21,-34,-46,-55,-62,null,-66,-59,-50,-39,-29,-16,null,10,23,36,48,58,65,null];
 const Z=[0,123,234,331,408,464,496,505,492,454,391,307,207,94,-28,-148,-256,-347,-419,-471,-500,-505,-487,-446,-381,-293,-188,-70];
 const pairs=new Set(V.flatMap((a,i)=>a!==null&&V[i+1]!=null&&a*V[i+1]>0?[i]:[]));
 const F=(a,b,x)=>add(mul(q(a),x),mul(q(a-b,2n),mul(x,sub(q(1n),x))));
 const trueNodes=C.map((c,i)=>sub(mul(step,q(BigInt(i))),q(BigInt(c),52n)));
 const scale=[];let ssum=q(0n),ksum=0n;
 for(let i=0;i<24;i++){
   const K=(i>=6&&i<18)?17n:16n,R=BigInt(C[i+1]-C[i]),len=sub(trueNodes[i+1],trueNodes[i]),alt=add(step,q(R,52n)),raw=mul(len,q(11n,10n)),wrong=mul(alt,q(11n,10n));ssum=add(ssum,len);ksum+=K;
   scale.push({i,K:Number(K),R:Number(R),length:val(len),scaled:val(raw),round:Number(near(raw)),reverseRound:Number(near(wrong)),meanOnlyRound:Number(near(mul(step,q(11n,10n)))),impliedLength:Number(10n*K)/11,endpointX:val(mul(len,q(11n,10n*K))),meanEndpointX:val(mul(step,q(11n,10n*K)))});
 }
 check(eq(ssum,Y),"year closure");
 const school=F(43n,36n,q(11n,160n));
 const mkS=()=>({n:0,mask:[0,0,0,0],outside:0,maskChange:0,solarDayChange:0,diffVsBaseN:0,diffVsBaseSum:0,diffVsBaseMax:0,diffVsBaseDay:0});
 const mkL=()=>({ordinary:0,firstDateChange:0,localValid:0,localCross:0,localDateChange:0,totalValid:0,totalCross:0,totalDateChange:0,wrongMotherDate:0});
 const names=["meanNormalized","meanTen","angleNormalized","angleTen"],solarStats=Object.fromEntries(names.map(k=>[k,mkS()])),lunarStats=Object.fromEntries(["noSun",...names].map(k=>[k,mkL()]));
 const common={ordinary:0,localBoth:0,totalBoth:0,firstOrderDate:0,localOrderDate:0,totalOrderDate:0,firstOrderSum:0,firstOrderMax:0,localOrderSum:0,localOrderMax:0};
 const am=N*8361n/676n,base=am*M;
 function solar(t,name){
   const ph=rem(sub(t,winter),Y);let i=Number(floor(div(ph,step))),start=mul(step,q(BigInt(i))),len=step;
   if(name.startsWith("angle")){i=0;while(i<23&&cmp(ph,trueNodes[i+1])>=0n)i++;start=trueNodes[i];len=sub(trueNodes[i+1],start);}
   const elapsed=sub(ph,start),K=(i>=6&&i<18)?17n:16n,x=name.endsWith("Ten")?mul(elapsed,q(11n,10n*K)):div(elapsed,len);
   if(cmp(x,q(0n))<0n||cmp(x,q(1n))>=0n)return null;
   let a=BigInt(D[i]),b=BigInt(D[(i+1)%24]);if(a*b<=0n)b=a;
   return add(q(BigInt(S[i])),F(a,b,x));
 }
 function lunar(t,st){
   const phase=rem(t,period),i=Number(floor(phase));if(!pairs.has(i))return null;
   const x=sub(phase,q(BigInt(i))),a=BigInt(V[i]),b=BigInt(V[i+1]),local=x=>mul(q(B,A),F(a,b,x)),f=local(x),c=add(q(BigInt(Z[i])),f),first=sub(t,div(c,q(B)));
   st.ordinary++;if(floor(first)!==floor(t))st.firstDateChange++;
   const r={first,local:null,total:null};
   for(const [k,shift] of [["local",f],["total",c]]){
     const y=sub(x,div(shift,q(B)));if(cmp(y,q(0n))<0n||cmp(y,q(1n))>=0n){st[k+"Cross"]++;continue;}
     const fy=local(y),rate=mul(q(B,A),add(q(a),mul(q(a-b,2n),sub(q(1n),add(x,y)))));
     check(eq(sub(fy,f),mul(sub(y,x),rate)),"secant");
     const c1=add(q(BigInt(Z[i])),fy),t1=sub(t,div(c1,q(B)));r[k]=t1;st[k+"Valid"]++;if(floor(t1)!==floor(first))st[k+"DateChange"]++;
     if(k==="local"&&floor(t1)!==floor(sub(t,div(c1,q(A)))))st.wrongMotherDate++;
   }return r;
 }
 for(let j=0;j<6440;j++){
   let t=q(4n*base+BigInt(j)*M,4n*A),raw=lunar(t,lunarStats.noSun),baseS=solar(t,"meanNormalized");check(baseS!==null,"baseline");
   for(const name of names){
     const st=solarStats[name],ss=solar(t,name);if(ss===null){st.outside++;continue;}
     const dt=div(ss,q(A)),t1=add(t,dt),phase0=rem(t,period),phase1=rem(t1,period);check(eq(phase1,rem(add(phase0,dt),period)),"bridge");
     st.n++;if(floor(t1)!==floor(t))st.solarDayChange++;
     const d= Math.abs(val(sub(ss,baseS)));st.diffVsBaseN++;st.diffVsBaseSum+=d;st.diffVsBaseMax=Math.max(st.diffVsBaseMax,d);if(floor(t1)!==floor(add(t,div(baseS,q(A)))))st.diffVsBaseDay++;
     const l=lunar(t1,lunarStats[name]);if(l)st.mask[j%4]++;if(!!raw!==!!l)st.maskChange++;
     if(name==="meanNormalized"&&raw&&l){common.ordinary++;for(const k of ["first","local","total"]){if(raw[k]===null||l[k]===null)continue;if(k!=="first")common[k+"Both"]++;const wrong=add(raw[k],dt),d=Math.abs(val(sub(l[k],wrong)))*1440;if(floor(l[k])!==floor(wrong))common[k+"OrderDate"]++;if(k!=="total"){common[k+"OrderSum"]+=d;common[k+"OrderMax"]=Math.max(common[k+"OrderMax"],d);}}}
   }
 }
 for(const st of Object.values(solarStats))st.diffVsBaseMAE=st.diffVsBaseSum/st.diffVsBaseN;
 common.firstOrderMAEMinutes=common.firstOrderSum/common.ordinary;common.localOrderMAEMinutes=common.localOrderSum/common.localBoth;
 return {scale,scaleChecks:{roundingMatches:scale.filter(x=>x.round===x.K).length,reverseMatches:scale.filter(x=>x.reverseRound===x.K).length,meanOnlyMatches:scale.filter(x=>x.meanOnlyRound===x.K).length,annualNominalDays:Number(ksum)*10/11,annualActualDays:val(Y),schoolFirstDay:val(school),schoolRational:school.map(String)},solarStats,lunarStats,common};
};
console.log(JSON.stringify(run(),null,2));
