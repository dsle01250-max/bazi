// Exact BigInt arithmetic, no modern ephemeris; synthetic limit scaling is conditional.
const run = ()=>{
const A=1242n,B=2263n,M=36677n,T=62356n,N=1008840n,yr=676n,mo=8361n,P=4n*A,cycle=T*P,dt=M*B;
const abs=x=>x<0n?-x:x,mod=(x,y)=>(x%y+y)%y,floor=(x,y)=>(x-mod(x,y))/y,gcd=(x,y)=>y?gcd(y,x%y):abs(x),check=(x,msg)=>{if(!x)throw Error(msg)},n=(x,y)=>Number(x)/Number(y);
check(T===27n*B+1255n&&B-1255n===1008n,"T");
const repr=t=>{let day=floor(t,P*B),r=mod(t,P*B);return {day:Number(day),rem:Number(r/P),quarterSeconds:Number(r%P)}};
const qprints=[[7,865,4643],[14,1731,4318],[22,334,3993],[1,2208,3668]];
const quarter=qprints.map((p,j)=>{let t=mod(BigInt(j+1)*dt,cycle),c=repr(t),e=BigInt(p[0])*P*B+BigInt(p[1])*P+BigInt(p[2]);check(t===e,"quarter print");return {j:j+1,...c,seconds:c.quarterSeconds/4,printed:p}});
const synPrinted=[[7,475,1],[14,950,2],[22,183,3],[29,659,0]];
synPrinted.forEach((p,i)=>check(BigInt(i+1)*M===BigInt(p[0])*4n*A+BigInt(p[1])*4n+BigInt(p[2]),"synodic print"));
const complements=[[2,15,531,650],[4,2,54,1300]].map(([j,d,r,s])=>{let z=mod(BigInt(j)*dt,cycle),p=BigInt(d)*P*B-BigInt(r)*P-BigInt(s);check(z===p,"complement print");return {quarter:j,day:d,subtractRem:r,subtractSeconds:s/4};});
const boundaries=[2011,1759,1507,1255].map((v,i)=>{let r=BigInt(i+1)*T/4n-B*BigInt(7*i+6);check(r===BigInt(v),"boundary");return {day:7*(i+1),r:Number(r),fraction:n(r,B),approx:(8-i)/9,differenceB:n(9n*r-B*BigInt(8-i),9n)}});
let am=N*mo/yr,leap=N*mo%yr,base=am*M,phase=mod(base*4n*B,cycle),initial=phase;
let phases=0,wrong=0,shiftRound=0,deltaSum=0,max=0,wrongMAE=0,wrongMax=0,by=[0,0,0,0];
for(let i=0;i<6440;i++){let t=base*4n+BigInt(i)*M,exact=mod(t*B,cycle),day=floor(t,P),rem=mod(t,P),mid=mod(day*B*P,cycle);check(exact===phase&&mod(mid+rem*B,cycle)===exact,"phase bridge");phases++;by[i%4]++;
let wrongPhase=mod(mid+rem*A,cycle);if(wrongPhase!==exact)wrong++;let diff=abs(rem*(B-A));wrongMAE+=n(diff,B*P);wrongMax=Math.max(wrongMax,n(diff,B*P));let x=rem*B,rounded=(x+P/2n)/P,e=abs(rounded*P-x);if(e)shiftRound++;deltaSum+=n(e,B*P);max=Math.max(max,n(e,B*P));phase=mod(phase+dt,cycle);}
let near=0,trunc=0,nearestError=0,truncateError=0;for(let r=0n;r<A;r++){let x=r*B,nb=(x+A/2n)/A,fl=x/A;if((nb*A+B/2n)/B===r)near++;if(fl*A/B===r)trunc++;nearestError=Math.max(nearestError,n(abs(nb*A-x),A*B));truncateError=Math.max(truncateError,n(x-fl*A,A*B));}
let synthetic=0;for(const [a,b] of [[20n,15n],[15n,20n],[-20n,-15n],[-15n,-20n]])for(let r=0n;r<=B;r++){let numerator=2n*B*a+(a-b)*(B-r),qNum=numerator*r,qDen=2n*B*A; // q in A-counts if native limit formula R*r/A is interpreted as such
let deltaBNum=qNum*B,deltaBDen=qDen*A;check(deltaBNum*A*qDen===qNum*B*deltaBDen,"conversion");synthetic++;}
return {constants:{A:Number(A),B:Number(B),M:Number(M),T:Number(T),synodic:n(M,A),anomalistic:n(T,B),delta:n(M*B-T*A,A*B),gcd:Number(gcd(A,B)),commonDay:Number(A*B)},quarter,synodicPrintMatches:4,complements,boundaries,epoch:{N:Number(N),am:String(am),leap:Number(leap),base:String(base),initial:repr(initial),meanDay:String(base/A),meanRemainder:Number(base%A)},phases:{phases,night:phases,by,wrong,wrongMeanDays:wrongMAE/phases,wrongMaxDays:wrongMax,shiftRound,roundMeanSeconds:deltaSum/phases*86400,roundMaxSeconds:max*86400,cycleQuarterSteps:String(cycle/gcd(dt,cycle))},roundtrip:{count:Number(A),near,trunc,nearestMaxSeconds:nearestError*86400,truncateMaxSeconds:truncateError*86400},synthetic,unit:{BoverA:n(B,A),AoverB:n(A,B)},day法WrongSubstitutionFactor:n(A,B)};
};
console.log(JSON.stringify(run(),null,2));
