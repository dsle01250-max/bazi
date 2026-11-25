// ChatGPT-Web P481L8F2c; exact integer residuals; continuous candidates not historical identification.
const run = ()=>{
 const U=3040,D=80n*3040n,T=6701279n,M=89773n;
 const v=[917,930,943,956,970,984,1000,1018,1037,1051,1065,1079,1092,1105,1112,1099,1086,1073,1059,1045,1028,1010,992,978,964,950,937,924];
 const q=v.slice(1).map((x,i)=>x-v[i]); const assert=(x,m)=>{if(!x)throw Error(m)};
 const small=29n*D-T,big=30n*D-T;assert(small===D+1354n*80n+1n&&big===small+D,"next midnight");
 let a=0,nums=[];
 const N=2*U*U;let count=0,zero=0,max=0,sum=0,by=[];
 // G(x) is a candidate with each day average V and slope q, not a historical identification.
 for(let i=0;i<26;i++){let nz=0,ma=0,sm=0; for(let r=1;r<U;r++){
  const advance=2*U*U*v[i]+2*U*r*(v[i+1]-v[i])+(q[i+1]-q[i])*r*(r-U);
  const direct=2*U*U*v[i]+2*U*r*q[i],res=advance-direct;
  assert(res===(q[i+1]-q[i])*r*(r-U),"identity");
  count++; if(res===0)zero++;else nz++;max=Math.max(max,Math.abs(res)/N);ma=Math.max(ma,Math.abs(res)/N);sum+=Math.abs(res)/N;sm+=Math.abs(res)/N;
 }by.push({day:i+1,q:q[i],next:q[i+1],nonzero:nz,max:ma,mae:sm/(U-1)});}
 // Full ordinary-day anchor: W is whole-day displacement in turn-fractions; p is civil fraction.
 let tests={rise:{n:0,positiveLiteral:0,signedLiteral:0,meanLinear:0},fall:{n:0,positiveLiteral:0,signedLiteral:0,meanLinear:0}};
 let err={rise:{mag:0,signed:0,linear:0},fall:{mag:0,signed:0,linear:0}};
 let ends=[];
 for(let i=0;i<27;i++){if(i===13)continue;const s=q[i],a=Math.abs(s),key=s>0?"rise":"fall";let t=tests[key],e=err[key];
 for(let p=1;p<=U;p++){const target=2*U*p*v[i]+s*p*(p-U);
 const mag=2*U*p*v[i]+(s>0?a*p*(p-U):a*p*p);
 const signed=2*U*p*v[i]+(s>0?s*p*(p-U):s*p*p);
 const linear=2*U*p*v[i];t.n++;if(mag===target)t.positiveLiteral++;if(signed===target)t.signedLiteral++;if(linear===target)t.meanLinear++;
 e.mag+=Math.abs(mag-target)/N;e.signed+=Math.abs(signed-target)/N;e.linear+=Math.abs(linear-target)/N;
 if(p===U)ends.push({day:i+1,q:s,magnitudeLiteral:(mag-target)/N,signedLiteral:(signed-target)/N});
 }}
 for(const k of ["rise","fall"])for(const m of Object.keys(err[k]))err[k][m]/=tests[k].n;
 // Daily mean constraints + continuous linear instantaneous rates + periodic endpoint.
 // b_{i+1}=2V_i-b_i; 27 odd means b27+b0 independent of b0.
 let b=0;for(let i=0;i<27;i++)b=2*v[i]-b;const h=Number(T-27n*D)/Number(D);
 const full=v.slice(0,27).reduce((s,x)=>s+x,0),fixedMean=b/2,flatArc=(full+v[27]*h)/76,periodicArc=(full+fixedMean*h)/76;
 const mean=76*(1+4441519/(4*89773));
 let examples=[0,917,910.5,923.5].map(b0=>{let cur=b0;let maxJump=0;let slopes=[];for(let i=0;i<27;i++){let next=2*v[i]-cur;slopes.push(next-cur);maxJump=Math.max(maxJump,Math.abs(next-cur-q[i]));cur=next;}return{b0,b27:cur,terminalSlope:(b0-cur)/h,maxOrdinarySlopeDeviation:maxJump,slopes};});
 // old next month midnight bridge vs erroneous M advance
 return {small:{days:1,remaining:1354,seconds:1},big:{days:2,remaining:1354,seconds:1},phaseGrid:{count,zero,nonzero:count-zero,mae:sum/count,max,by},anchorTests:tests,anchorMeanAbsResidual:err,dayEndResidual:ends,periodic:{fullDaySum:full,terminalLength:h,terminalMeanForced:fixedMean,printedV28:v[27],flatArc,periodicArc,meanMotionTarget:mean*Number(T)/Number(D)/76,examples}};
};
console.log(JSON.stringify(run(),null,2));
