// P305 formal tests, not historical person data. node this file.
const mod=(x,n=12)=>(x%n+n)%n;
let q=0,match=0,wrong=0,zero=[0,0],pairs=0;
const target=[1,0,11,10,9,8,7,6,5,4,3,2];
for(let n=0;n<12;n++)if(mod(1-n)!==target[n])throw Error("source case");
for(let M=0;M<12;M++)for(let n=0;n<12;n++){let z=mod(10-M),g=mod(z+n),Q=mod(M-n);q++;if(mod(10-g)===Q)match++;if(mod(M+n)===Q)wrong++;for(let b=0;b<12;b++)for(let s of [1,-1]){let X=mod(10-3*b+s*n);if(X===Q)zero[s===1?0:1]++;pairs++;}}
let periods=0;for(let k=0;k<60;k++)for(let s of [1,-1]){let a=mod(k+s,60),b=mod(k+s*13,60);if(mod(a)!==mod(b)||a===b||mod(b-a,60)!==mod(12*s,60))throw Error("cycle");periods++;}
let monthly=[];for(let L of [29,30]){let d=0;for(let day=0;day<L;day++)if(Math.floor(day/28)!==0)d++;monthly.push([L,d])}
let big=[13,23,33,48,57,64,75],diff=big.slice(1).map((x,i)=>x-big[i]);
if(q!==144||match!==144||wrong!==24||zero[0]!==144||zero[1]!==144||pairs!==3456||periods!==120||monthly[0][1]!==1||monthly[1][1]!==2)throw Error("counts");
console.log({q,match,wrong,seven_vs_ziwei:zero,pairs,periods,monthly,big,diff,sixtyThree:63*10});
