// P481L8F2bp; synthetic diagnostic, not historical ephemeris.
// Reproduce with node. Integer products are within Number.MAX_SAFE_INTEGER.
const rates=[1012,1026,1042,1060,1078,1096,1115,1134,1153,1172,1191,1209,1223,1234,1234,1220,1203,1185,1167,1149,1131,1112,1093,1074,1056,1039,1024,1012];
let n=0,identity=0,swap=0,mean=0,max=0,min=Infinity,signWrong=0,wrongMax=0; const U=8400;
for(let r of rates)for(let u=0;u<U;u+=420)for(let L=20;L<=30;L++){
 let a=r*(84*L-u),b=r*(U-84*L-u),gap=r*(U-168*L);
 n++;if(b-a===gap)identity++;if(a+b===r*(U-2*u))swap++;
 let err=Math.abs(gap)/U/84;mean+=err;max=Math.max(max,err);min=Math.min(min,err);
 if(a!==0)signWrong++;wrongMax=Math.max(wrongMax,2*Math.abs(a)/U/84);
}
let cycles=0,cyclePass=0,uncorrected=0,maxResidual=0;
for(let i=0;i<n;i++){
 let R=[0,1,2,3,4].map(j=>rates[(i+7*j)%28]),u=[0,1,2,3,4].map(j=>420*((i+3*j)%20)),L=[0,1,2,3,4].map(j=>84*(20+(i+2*j)%11));
 let a=R.map((r,j)=>r*(L[j]-u[j])),b=R.map((r,j)=>r*(U-L[j]-u[j]));
 let ds=[b[1]-b[0],b[2]-b[1],a[3]-a[2],a[4]-a[3]];
 let sum=ds.reduce((x,y)=>x+y,0),expected=a[4]-b[0]+b[2]-a[2];cycles++;
 if(sum===expected)cyclePass++;let err=sum-(a[4]-b[0]);if(err!==0)uncorrected++;
 maxResidual=Math.max(maxResidual,Math.abs(err)/U/84);
}
if(identity!==n||swap!==n||cyclePass!==cycles||uncorrected!==cycles)throw Error("regression");
console.log(JSON.stringify({n,identity,swap,meanGapDegree:mean/n,minGapDegree:min,maxGapDegree:max,wrongSignNonzero:signWrong,wrongSignMaxDegree:wrongMax,cycles,cyclePass,uncorrected,maxResidualDegree:maxResidual},null,2));
