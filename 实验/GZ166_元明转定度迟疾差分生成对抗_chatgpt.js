// Ming source V; Yuan Siku electronic witnesses YV,L,D,A, preserve apparent variants and null missing day14 D. All units ancient degrees.
const V=[146764,145573,144029,142130,139877,137271,134446,132353,129475,126948,124777,122960,121496,120462,120852,122122,123752,125730,128063,130753,133377,135712,138511,140955,143046,144782,146163,147154],YV=[146764,145573,144029,142130,139877,137271,134446,132353,129475,126948,124777,122960,120466,120462,120858,122122,123752,125730,128062,130753,133377,135712,138511,140955,143046,144782,146163,147154],L=[0,12.2,24.4,36.6,48.8,61,73.2,82.6,70.4,58.2,46,33.6,21.6,9.4,2.8,15,27.2,39.4,51.6,63.8,76,79.8,67.6,55.4,43.2,31,18.8,6.6],D=[0,1.3077,2.4963,3.5305,3.3748,4.9938,5.3522,5.4281,5.2974,4.8735,4.1996,3.3086,2.2359,1.0168,null,-1.5923,-2.7488,-3.7422,-4.538,-5.1004,-5.3938,-5.4248,-5.2223,-4.7399,-4.0131,-3.0772,-1.9677,-0.7201],A=[0,14.6764,29.2337,43.6366,57.8496,71.8373,85.5644,99.009,112.2443,125.1918,137.8866,150.3843,162.6603,174.8099,186.8561,198.9411,211.1535,223.5287,236.1017,248.908,261.9833,275.321,288.8922,302.7433,316.8388,331.1434,345.6216,360.2279];
function run(V,YV,L,D,A){
const M=13.36875,T=27.5546,k=360/365.2575,mod=(x,m)=>((x%m)+m)%m,p=x=>x*(11110000-(325*x+28100)*x)/1e8,dp=x=>(11110000-56200*x-975*x*x)/1e8;
const sum=a=>a.reduce((s,x)=>s+x,0),stat=a=>({n:a.length,rmse:Math.sqrt(sum(a.map(x=>x*x))/a.length),max:Math.max(...a.map(Math.abs)),bias:sum(a)/a.length});
const make=(speed,half,peak)=>t=>{let u=mod(t,T),sign=u<T/2?1:-1,x=(u<T/2?u:u-T/2)*speed;return sign*p(x<=peak?x:half-x)};
const old=t=>{let u=mod(t,T),z=T/2;return u<6.888?p(u/.082):u<z?p((z-u)/.082):u<z+6.888?-p((u-z)/.082):-p((T-u)/.082)};
let fns={old,nominal:make(12.2,168,84),actual:make(12.2,T/2*12.2,T/4*12.2),printedLimits:t=>{if(t===28)return null;return(t<14?1:-1)*p(L[t])}};
let models={},rows=[];
for(let [key,f] of Object.entries(fns)){let a=[];for(let i=0;i<28;i++){let end=i+1,delta=end===28&&key==="printedLimits"?null:f(end)-f(i);let val=delta===null?null:M+delta;a.push(val)}
models[key]={first27:stat(a.slice(0,27).map((x,i)=>(x-V[i]/1e4))),last:a[27],rates:a,pointResidual:stat(Array.from({length:28},(_,i)=>D[i]===null?null:f(i)-D[i]).filter(x=>x!==null))}}
for(let [key,f] of Object.entries(fns).filter(([key])=>key!=="printedLimits")){let i=27;let rate=M+(f(T)-f(i))/(T-i);models[key].lastFractionRate=rate;models[key].lastFractionError=rate-V[27]/1e4;}
let instant={};for(let shift of [0,.5,1]){let f=fns.actual,a=V.map((x,i)=>{let t=i+shift;return M+(f(t+1e-5)-f(t-1e-5))/2e-5});instant[shift]=stat(a.map((x,i)=>x-V[i]/1e4))}
let cum=0;for(let i=0;i<28;i++){let c=A[i],expected=M*i+fns.actual(i),calc=V[i]/1e4;rows.push({i,V:calc,YV:YV[i]/1e4,limit:L[i],D:D[i],pLimit:fns.printedLimits(i),pActual:fns.actual(i),cum:c,fromMplusD:c-M*i,cumFromMing:cum,cumError:c-cum,expectedCum:expected,cumDiff:i<27?A[i+1]-c:null,fromD:i<27&&D[i]!==null&&D[i+1]!==null?M+D[i+1]-D[i]:null,fromP:models.actual.rates[i]});cum+=calc;}
let dd=rows.filter(x=>x.fromD!==null),cd=rows.slice(0,27);return {M,T,models,instant,rows,sourceD:stat(dd.map(x=>x.fromD-x.V)),cumulativeVsMing:stat(cd.map(x=>x.cumDiff-x.V)),cumulativeVsYuan:stat(cd.map(x=>x.cumDiff-x.YV)),cumulativeVsModel:stat(rows.map(x=>x.cum-x.expectedCum)),meanCycle:M*T,partial:sum(V.slice(0,27))/1e4+V[27]/1e4*(T-27),full:sum(V)/1e4};
}
console.log(JSON.stringify(run(V,YV,L,D,A),null,2));
