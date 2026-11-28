// Historical table transcription and conditional discrete-phase test.
const run=()=>{
const v=[14.6764,14.5573,14.4029,14.2130,13.9877,13.7271,13.4446,13.2353,12.9475,12.6948,12.4777,12.2960,12.1496,12.0462,12.0852,12.2122,12.3752,12.5730,12.8063,13.0753,13.3377,13.5712,13.8511,14.0955,14.3046,14.4782,14.6163,14.7154].map(x=>Math.round(x*1e4));
const table=`85.5644 99.0090 112.2443
84.3326 97.5679 110.5154
83.0106 95.9581 108.6529
81.5552 94.2500 106.7277
80.0370 92.5147 104.8107
78.5270 90.8230 102.9726
77.0959 89.2455 101.2917
75.8009 87.8471 99.9323
74.6118 86.6970 98.9092
73.7495 85.9617 98.3369
73.2669 85.6421 98.2151
73.1644 85.7374 98.5437
73.4414 86.2477 99.3230
74.0981 87.1734 100.5111
75.1272 88.4649 102.0361
76.3997 89.9509 103.8020
77.7387 91.5898 105.6853
79.2146 93.3101 107.6107
80.7371 95.0417 109.5199
82.2354 96.7136 111.3299
83.6383 98.2546 112.9700
84.9168 99.6323 114.3078
86.0611 100.7375 115.2948
86.8864 101.4437 115.8466
87.3482 101.7511 115.9641
87.4465 101.6595 115.6472
87.1813 101.1690 114.8961
86.5527 100.2798 113.7244`.split("\n").map(l=>l.split(" ").map(x=>Math.round(Number(x)*1e4)));
const sum=(i,n)=>Array.from({length:n},(_,j)=>v[(i+j)%28]).reduce((a,b)=>a+b,0);
const errs=table.flatMap((r,i)=>r.map((x,j)=>({i,n:j+6,e:sum(i,j+6)-x})));
const T=275546,branches=[];
for(const n of [6,7,8]){
 let out={n,phaseCount:T,ordinary:0,extra:0,other:0,extraIncludes27:0,skipMatches:0,originalAvailable:0,originalMatches:0,originalMaxErrorOld:0,affectedStartDays:[]};let starts=new Set();
 for(let u=0;u<T;u++){let i=Math.floor(u/10000),j=Math.floor(((u+n*10000)%T)/10000),d=(j-i+28)%28;
 if(d===n){out.ordinary++;continue;}if(d!==n+1){out.other++;continue;}out.extra++;starts.add(i);
 let indices=Array.from({length:d},(_,k)=>(i+k)%28);if(indices.includes(27))out.extraIncludes27++;
 let reduced=indices.filter(x=>x!==27).reduce((a,b)=>a+v[b],0);
 if(sum(i,d)-v[27]===reduced)out.skipMatches++;
 if(d<=8){out.originalAvailable++;let e=table[i][d-6]-v[27]-reduced;if(!e)out.originalMatches++;out.originalMaxErrorOld=Math.max(out.originalMaxErrorOld,Math.abs(e)/1e4);}
 }out.affectedStartDays=[...starts];branches.push(out);
}
const C=365.2575,M=13.36875,dayLengthWinter=.381592,dayLengthSummer=.618408;
const twilight=[dayLengthWinter,.5,dayLengthSummer].map((d,i)=>{let sunrise=(1-d)/2,dawn=sunrise-.025;return {season:["winter","equinox","summer"][i],sunrise,dawn,dusk:1-dawn,shiftMin:(dawn-.25)*1440,maxMoonShiftOld:Math.abs(dawn-.25)*v[27]/1e4}});
const weighted=(v.reduce((a,b)=>a+b)-v[27]*(1-.5546))/1e4;
return {v,table,match:errs.filter(x=>!x.e).length,errors:errs.filter(x=>x.e),rmseOld:Math.sqrt(errs.reduce((s,x)=>s+x.e*x.e,0)/84)/1e4,branches,twilight,weighted,meanArc:M*T/10000,weightedResidual:weighted-M*T/10000,denominatorControl:[6,7,8].map(n=>({n,correctEndpointResidual:0,wrongEndpointResidualPerDegree:-1/(n+1)}))};
};
console.log(JSON.stringify(run(),null,2));
