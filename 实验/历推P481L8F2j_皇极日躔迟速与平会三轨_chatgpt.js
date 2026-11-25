// Exact rational diagnostics; normalized solar quadratic is a candidate, not a recovered full historical calendar.
const run = ()=>{
const A=1242n,B=2263n,G=46644n,M=36677n,T=62356n,N=1008840n,dayLimit=11n;
const abs=x=>x<0n?-x:x,gcd=(a,b)=>b?gcd(b,a%b):abs(a),mod=(a,b)=>(a%b+b)%b,fl=(a,b)=>(a-mod(a,b))/b;
const q=(n,d=1n)=>{if(d<0n){n=-n;d=-d}let g=gcd(n,d);return[n/g,d/g]},add=(a,b)=>q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>[-a[0],a[1]],sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>q(a[0]*b[0],a[1]*b[1]),div=(a,b)=>q(a[0]*b[1],a[1]*b[0]),floor=a=>fl(...a),rem=(a,b)=>sub(a,mul(q(floor(div(a,b))),b)),f=a=>Number(a[0])/Number(a[1]),str=a=>a.map(String).join("/"),eq=(a,b)=>a[0]===b[0]&&a[1]===b[1],check=(v,m)=>{if(!v)throw Error(m)};
const Y=q(34072933n,2n*G),step=div(Y,q(24n)),P=q(M,A),yearByMonths=mul(P,q(8361n,676n));
const printedStep=q(15n*G*48n+10192n*48n+37n,G*48n);
check(eq(step,printedStep),"qi step");check(eq(q(G,A),q(338n,9n))&&G===897n*52n,"units");
const baseR=[28,24,20,20,24,28,-28,-24,-20,-20,-24,-28],baseD=[50,43,36,36,43,50,-50,-43,-36,-36,-43,-50],baseC=[0,28,52,72,92,116,144,116,92,72,52,28],baseS=[0,50,93,129,165,208,258,208,165,129,93,50];
const R=baseR.concat(baseR.map(x=>-x)),D=baseD.concat(baseD.map(x=>-x)),C=baseC.concat(baseC.map(x=>-x)),S=baseS.concat(baseS.map(x=>-x));
let table=[];for(let i=0;i<24;i++){check(C[(i+1)%24]-C[i]===R[i],"angular cumulative");check(S[(i+1)%24]-S[i]===D[i],"time cumulative");table.push({i,angleIncrement:R[i],angleNode:C[i],timeIncrement:D[i],timeNode:S[i]})}
const mean=mul(q(52n),add(q(1n),div(q(17037076n,G),P)));let rates=[];for(const r of [20,24,28])for(const k of [1240,1242]){let val=div(q(BigInt(r*k)),mean);rates.push({angle:r,numerator:k,value:f(val),nearest:Math.round(f(val))})}
const am=N*8361n/676n,leap=N*8361n%676n,base=am*M,p=base%A;
const winterFromMid=q(leap*M+676n*p,18n*G); // half leap*M/9 +338*p/9, gas count / G
const winter=add(q(base/A),winterFromMid),epochWinter=mul(q(N),Y),winterMeanEpoch=mul(q(N),yearByMonths);
const anchorResidual=sub(winter,winterMeanEpoch),yearDrift=sub(epochWinter,winter);
let eqTrials=0;
const F=(a,b,x)=>add(mul(q(a),x),mul(q(a-b,2n),mul(x,sub(q(1n),x))));
const literal=(a,b,x,K)=>{let d=abs(a-b),end=mul(q(a+b,2n),q(dayLimit,K)),total=mul(q(d),q(dayLimit,K)),separate=mul(total,q(dayLimit,K)),h=mul(q(K),x),days=div(h,q(dayLimit));if(a>=b){return add(mul(days,end),mul(div(days,q(2n)),add(total,mul(total,sub(q(1n),x)))))}let initial=sub(end,total);return add(mul(days,initial),div(mul(mul(days,days),separate),q(2n)))};
const grid={n:0,identity:0,actualSpanMAE:0,actualSpanMax:0,actualSpan10MAE:0,actualSpan10Max:0,endpoint:[]};
for(let i=0;i<24;i++){let a=BigInt(D[i]),b=BigInt(D[(i+1)%24]);if(a*b<=0n)continue;let s=a>0n?1n:-1n,K=(i>=6&&i<18)?17n:16n;for(let j=0n;j<=1000n;j++){let x=q(j,1000n),ref=F(a,b,x),got=mul(q(s),literal(abs(a),abs(b),x,K));check(eq(ref,got),"normalized literal");grid.n++;grid.identity++;if(j===1000n){let actual=mul(step,q(dayLimit,K)),ten=div(actual,q(10n));let err=Math.abs(f(sub(mul(q(s),literal(abs(a),abs(b),actual,K)),ref))),err10=Math.abs(f(sub(mul(q(s),literal(abs(a),abs(b),ten,K)),ref)));grid.actualSpanMAE+=err;grid.actualSpanMax=Math.max(grid.actualSpanMax,err);grid.actualSpan10MAE+=err10;grid.actualSpan10Max=Math.max(grid.actualSpan10Max,err10);grid.endpoint.push({i,K:Number(K),literalScaledByRealDaysError:err,tenthsProbeError:err10});}}}
grid.actualSpanMAE/=grid.endpoint.length;grid.actualSpan10MAE/=grid.endpoint.length;
const lunarPairs=new Set([0,1,2,3,4,7,8,9,10,11,14,15,16,17,18,21,22,23,24,25]),period=q(T,B);
let stats={n:0,maskMean:[0,0,0,0],maskSolar:[0,0,0,0],maskChange:0,solarDateChange:0,quadraticVsLinearDateChange:0,quadraticVsLinearMAE:0,max:0,bridge:0,wrongGasDateChange:0,wrongGasMAE:0};
for(let j=0;j<6440;j++){let t=q(4n*base+BigInt(j)*M,4n*A),ph=rem(sub(t,winter),Y),i=Number(floor(div(ph,step))),x=div(sub(ph,mul(q(BigInt(i)),step)),step),a=BigInt(D[i]),b=BigInt(D[(i+1)%24]);if(a*b<=0n)b=a;let lin=add(q(BigInt(S[i])),mul(q(a),x)),quad=add(q(BigInt(S[i])),F(a,b,x)),delta=div(quad,q(A)),t1=add(t,delta),tlin=add(t,div(lin,q(A))),phase0=rem(t,period),phase1=rem(t1,period),bridge=rem(add(phase0,div(mul(quad,q(B,A)),q(B))),period);
check(eq(phase1,bridge),"bridge");stats.bridge++;stats.n++;let m0=lunarPairs.has(Number(floor(phase0))),m1=lunarPairs.has(Number(floor(phase1)));if(m0)stats.maskMean[j%4]++;if(m1)stats.maskSolar[j%4]++;if(m0!==m1)stats.maskChange++;if(floor(t1)!==floor(t))stats.solarDateChange++;if(floor(tlin)!==floor(t1))stats.quadraticVsLinearDateChange++;let err=Math.abs(f(sub(quad,lin)));stats.quadraticVsLinearMAE+=err;stats.max=Math.max(stats.max,err);let wrong=add(t,div(quad,q(G)));if(floor(wrong)!==floor(t1))stats.wrongGasDateChange++;stats.wrongGasMAE+=Math.abs(f(sub(wrong,t1)))*1440;}
stats.quadraticVsLinearMAE/=stats.n;stats.wrongGasMAE/=stats.n;
return{constants:{A:Number(A),B:Number(B),G:Number(G),year:f(Y),yearByMonths:f(yearByMonths),yearDifference:f(sub(Y,yearByMonths)),step:f(step),meanLunar:f(mean),angleMaxDays:144/52,solarCorrectionMaxDays:258/1242},table,rates,epoch:{am:String(am),leap:String(leap),p:String(p),winterFromMid:f(winterFromMid),winter:str(winter),anchorResidual:str(anchorResidual),yearDrift:f(yearDrift)},grid,stats};
};
console.log(JSON.stringify(run(),null,2));
