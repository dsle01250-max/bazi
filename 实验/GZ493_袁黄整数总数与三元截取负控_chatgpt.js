// GZ493 actual V8 calculations, no modern ephemeris or fitted epochs.
const U=72576000n,S=73632888n,B=897639909n,A=962011956n,N=974115187n,P=8203953n,H=3899270n,L=970215909n,yr=52950849n,local=4566849n,Y=365.2425;
const mod=(x,m)=>(x%m+m)%m;const f=(n)=>Number(mod(yr*n,U))/Number(U);
console.log({solarDerived:String(L-B),gasResidual:String(S-U),moonMinusApsis:String(L-P-A),moonPlusNodeMinusDrac:String(L+H-N),altNode:String(N-L),yearResid:Number(S)/Number(U)*360-Y,solarRateIdentity:2*(13.1763935-.9856465)-24.381494});
let rows=[["syn",B,29.530594,24.381494/2],["moon",L,27.321588,13.1763935],["anomaly",A,27.5545844,13.0649766],["drac",N,27.212223,null],["node",H,null,null],["apsis",P,null,null]].map(([name,n,p,r])=>({name,period:Y*Number(U)/Number(n),rate:360*Number(n)/Number(U)/Y,periodDiffSec:p===null?null:(Y*Number(U)/Number(n)-p)*86400,rateDiffArcsec:r===null?null:(360*Number(n)/Number(U)/Y-r)*3600,phase:f(n)*360}));console.log(rows);
let w=f(S)*360%60,b=f(B)*29.530594;console.log({w,b,meanNewMoon:(w-b+60)%60,data:[["moon",L,27.321588],["anomaly",A,27.5545844],["drac",N,27.212223]].map(([name,n,p])=>({name,winter:f(n)*p,newMoon:(f(n)*p-b+p)%p,advanceOneDay:360/p})),precessionPerYear:360*2700/Number(U),precessionCycle:Number(U)/2700});
function gcd(a,b){return b?gcd(b,a%b):a}const nums={gas:S,syn:B,moon:L,anomaly:A,drac:N,node:H,apsis:P,prec:2700n};console.log(Object.entries(nums).map(([k,n])=>({k,period:String(U/gcd(U,n)),full:f(n)*360,local:Number(mod(local*n,U))*360/Number(U),delta:Number(mod((yr-local)*n,U))*360/Number(U)})));
for(let n of [H,N-L])console.log({n:String(n),full:f(n)*360,local:Number(mod(local*n,U))*360/Number(U),sum:String(L+n),delta:Number(mod((yr-local)*n,U))*360/Number(U)});
console.log({difference:360*Number(8n*yr)/Number(U),localDiff:360*Number(8n*local)/Number(U)});
// Actual output: periods 29.530593965603195,27.32158835379394,27.554584446349647,27.21222298323535.
// W=25.8825, B=6.513828688852431, S0=19.368671311147565;
// moon winter/new 6.02656836971875/26.834327680866316; anomaly .09060483134305555/21.131360542490626;
// drac 4.926727305488716/25.625121616636285.
// full/local identical gas,syn,moon,anomaly,apsis,prec; drac 65.1773958333/185.1773958333; node 44.5447916667/284.5447916667.
// alt node 3899278 -> full345.7689583333 local105.7689583333; raw diff2101.2241666667° full or181.2241666667° local.
// conditional electronic readings; not full absolute celestial ephemeris.