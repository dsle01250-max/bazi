// Goryeo-sa 51, L704–731, source readings preserved. Compare Ming V and independent Goryeo table columns; not independent observations.
function run(){
const V=[146764,145573,144029,142130,139877,137271,134446,132353,129475,126948,124777,122960,121496,120462,120852,122122,123752,125730,128063,130753,133377,135712,138511,140955,143046,144782,146163,147154];
const L=[0,12.2,24.4,36.6,48.8,61,73.2,82.6,70.4,58.2,46,33.8,21.6,9.4,2.8,15,27.2,39.4,51.6,63.8,76,79.8,67.6,55.4,43.2,31,18.8,6.6];
const D=[0,13077,24963,35305,43748,49938,53522,54281,52947,48735,41996,33086,22359,10168,null,-15923,-27488,-37423,-45380,-51004,-53938,-54248,-52223,-47399,-40131,-30772,-19677,-7201];
const A=[0,146764,292337,436366,578496,718373,855644,990090,1122443,1251918,1378866,1503643,1626603,1748099,1868561,1989413,2111535,2235287,2361017,2489080,2619833,2753210,2888922,3027433,3168388,3311434,3456216,3602379,3749533];
const p=x=>x*(11110000-(325*x+28100)*x)/1e8,M=13.36875,T=27.5546;
const s=L.map((x,i)=>(i<14?1:-1)*p(x));
const stat=a=>({n:a.length,rmse:Math.sqrt(a.reduce((t,x)=>t+x*x,0)/a.length),max:Math.max(...a.map(Math.abs)),exact:a.filter(x=>Math.abs(x)<1e-9).length});
let modes={},rows=[];
for(let i=0;i<28;i++)rows.push({i,L:L[i],D:D[i],p:s[i],V:V[i],A:A[i],cumDiff:A[i+1]-A[i],sourceDiff:i<27&&D[i]!==null&&D[i+1]!==null?133687+D[i+1]-D[i]:null,polyDiff:i<27?M+s[i+1]-s[i]:null,pointDiff:D[i]===null?null:s[i]-D[i]/1e4});
for(let mode of ["source","poly","polyRound","polyTrunc","polyRateTrunc","polyRateRound"]){let e=rows.filter(x=>mode==="source"?x.sourceDiff!==null:x.i<27).map(x=>{let i=x.i;let y=mode==="source"?x.sourceDiff:mode==="poly"?(M+s[i+1]-s[i])*1e4:mode==="polyRound"?133687+Math.round(s[i+1]*1e4)-Math.round(s[i]*1e4):mode==="polyTrunc"?133687+Math.trunc(s[i+1]*1e4)-Math.trunc(s[i]*1e4):mode==="polyRateTrunc"?Math.floor((M+s[i+1]-s[i])*1e4):Math.round((M+s[i+1]-s[i])*1e4);return (y-x.V)/1e4;});modes[mode]=stat(e)}
const d14a=D[13]/1e4+V[13]/1e4-M,d14b=D[15]/1e4-V[14]/1e4+M;
return {rows,modes,point:stat(rows.filter(x=>x.pointDiff!==null).map(x=>x.pointDiff)),cumulative:stat(rows.map(x=>(x.cumDiff-x.V)/1e4)),d14:{fromPrev:d14a,fromNext:d14b,poly:s[14]},last:{actual:V[27]/1e4,requiredExactPeriodRate:(M*T-A[27]/1e4)/(T-27),meanPlusResidual:M-s[27]/(T-27),full28:A[28]/1e4,partial:A[27]/1e4+V[27]/1e4*(T-27),target:M*T}};
}
console.log(JSON.stringify(run(),null,2));
