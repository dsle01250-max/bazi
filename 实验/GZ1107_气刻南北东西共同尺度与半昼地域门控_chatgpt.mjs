function run(){
 const S=182.62875,G=365.2567/2,k=1870*100/478;
 const a=10000/9600, q=x=>x+a*x*(.5-x), inv=y=>((1+a*.5)-Math.sqrt((1+a*.5)**2-4*a*y))/(2*a);
 const seasonal=Array.from({length:1001},(_,i)=>{const f=i/1000,u=f*S,v=f*G;const ns=4.46-Math.min(u,S-u)**2/1870,ng=1744-100*Math.min(v,G-v)**2/478,es=u*(S-u)/1870,eg=100*v*(G-v)/478;return{f,ns,ng,es,eg,nResidual:ng/k-ns,eResidual:eg/k-es}});
 const max=(key)=>Math.max(...seasonal.map(r=>Math.abs(r[key])));
 const Hs=[["大都冬至",3815.92/20000],["春秋分条件",.25],["大都夏至",6184.08/20000]];
 const gates=Hs.map(([name,H])=>({name,H,halfDayHours:H*24,rawAtSunrise:inv(H)*24,leadMinutes:(H-inv(H))*1440,NAtRaw6h:1-q(.25)/H,NAtCorrected6h:1-.25/H}));
 const sites=[["南海",54],["衡岳",56],["岳台",60],["和林",64],["铁勒",70],["北海",82],["大都",62]];
 const local=sites.map(([name,D])=>{const Hw=(100-D)/200,Hs=D/200;return{name,D,Hw,Hs,winterInputBoundary:inv(Hw)*24,summerInputBoundary:inv(Hs)*24,winterN:1-q(.2)/Hw,summerN:1-q(.2)/Hs}});
 // Compare normalized seasonal triangular proxy (Xuanming 2350/26) to quadratic S kernel, with same fractional phase; not physical actual date.
 const shape=Array.from({length:11},(_,i)=>{const f=i/10;return{f,xuan:1-f,shou:1-f*f,delta:f*(1-f)}});
 const checks=[seasonal.length===1001,Math.abs(k-391.2133891213389)<1e-9,max("eResidual")<.00002,max("nResidual")<.004,Math.abs(Hs[0][1]+Hs[2][1]-.5)<1e-12,gates[0].rawAtSunrise<gates[1].rawAtSunrise&&gates[1].rawAtSunrise<gates[2].rawAtSunrise,gates[0].NAtCorrected6h<0&&gates[2].NAtCorrected6h>0,local[5].winterN<0&&local[5].summerN>0,Math.abs(shape[5].delta-.25)<1e-12];
 if(!checks.every(Boolean))throw Error(JSON.stringify({checks,k,n:max("nResidual"),e:max("eResidual"),gates,local}));
 return{constants:{S,G,k,offset:1744/k-4.46,interceptRatio:1744/4.46},maxN:max("nResidual"),maxE:max("eResidual"),seasonal:seasonal.filter((_,i)=>i%100===0),gates,local,shape,checks,scope:"same normalized half-year phase, ancient angular-degree units; scale derived only from quadratic coefficients, not from fitting. Half-day table endpoints historical source, equinox 12h ideal; local summer day-length reused from GZ890, winter mirror conditional; no actual eclipse or location-specific historical three-difference validation"};
}
console.log(JSON.stringify(run(),null,2));
