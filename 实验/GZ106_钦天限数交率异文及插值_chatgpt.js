// GZ106: exact rates, competing node readings and interpolation counterexample.
// No historical ephemeris or missing Qin-tian table reconstruction.
const U=720000n,S=262976040n,M=21262028n,T=19839309n,L=80000n,D=262984480n,J=1959279756n,alt=1959379756n,mod=(a,b)=>(a%b+b)%b;
const near=Number(T)/Number(U),short=248/9,month=Number(M)/Number(U),tail=248n*L-T,adv=Number(M-T)/Number(L);
const node={preferred:Number(J)/72000000,alternative:Number(alt)/72000000,fromMoonMinusGap:M*100n-(2n*72000000n+22923044n),fromHalf:2n*(13n*72000000n+43639878n),differenceSeconds:Number(alt-J)/72000000*86400};
const cases=[955,956,957,960,963,1000].map(y=>{let N=72698452n+BigInt(y-956),C=N*S,P=C-mod(C,M);return{label:y,N:String(N),winter:Number(mod(C,60n*U))/Number(U),meanNewMoon:Number(mod(P,60n*U))/Number(U),phase:Number(mod(P,T))/Number(L),lag:Number(mod(C,M))/Number(U)}});
const q=x=>{let r=(x%248+248)%248,u=r%124;return(r<124?1:-1)*u*(124-u)};
let max=0,mae=0,n=0;for(let i=0;i<248;i++)for(let f of [.25,.5,.75]){let e=(1-f)*q(i)+f*q(i+1)-q(i+f);max=Math.max(max,Math.abs(e));mae+=Math.abs(e);n++}
if(tail!==691n||node.fromMoonMinusGap!==J||node.fromHalf!==J||n!==744||max!==.25)throw Error("GZ106 regression");
console.log(JSON.stringify({year:Number(S)/Number(U),sidereal:Number(D)/Number(U),near,short,month,tail,tailDays:Number(tail)/Number(U),adv,shortAdv:Number(9n*M-248n*U)/Number(U),node,cases,interpolation:{n,max,mae:mae/n,seconds:max/10000*86400}},(_,v)=>typeof v==="bigint"?v.toString():v,2));