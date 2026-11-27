// GZ96 exact CRT and phase alias counterexample. Not physical ephemeris.
const mod=(a,m)=>(a%m+m)%m,gcd=(a,b)=>b?gcd(b,a%b):a,lcm=(a,b)=>a/gcd(a,b)*b;
function eg(a,b){if(!b)return[a,1n,0n];let[g,x,y]=eg(b,a%b);return[g,y,x-a/b*y]}
function solve(a,r,m){let[g,x]=eg(a,m);if(r%g)throw Error("unsat");return[mod(x*(r/g),m/g),m/g]}
function crt(a,m,b,n){let[k,p]=solve(m,b-a,n);return[mod(a+m*k,m*p),m*p]}
const S=1110343n,U=3040n,M=89773n,W=44820n,L=49107n;
const p=solve(S,W,60n*U),q=solve(S,L,M),c=crt(...p,...q),[N,period]=c;
const kS=6172608n,kD=16900n,kM=499067n,kw=193440n,kl=163771n;
const p2=solve(kS,kw,60n*kD),q2=solve(kS,kl,kM),c2=crt(...p2,...q2);
const a=9180n,h=19500n,lag=mod(a*kS,kM),diff=mod(kl-lag,kM),ks=solve(h*kS,diff,kM);
const T=6701279n,J=827251322n,D=4441519n;
const phases=n=>{let c=S*n,p=c-mod(c,M);return{n,w:mod(c,60n*U),m:mod(c,M),meanNewMoon:mod(p,60n*U),apogee:mod(80n*p,T),node:mod(10000n*p,J),sidereal:mod(4n*c,D)}};
const aliases=[N,N+period].map(phases);
const orders=[T/gcd(80n*S*period,T),J/gcd(10000n*S*period,J),D/gcd(4n*S*period,D)];
if(N!==96961740n||period!==16374595200n||c2[0]!==7848180n||a+h*ks[0]!==7848180n||ks[0]!==402n)throw Error("CRT regression");
if(aliases[0].w!==aliases[1].w||aliases[0].m!==aliases[1].m||aliases[0].apogee===aliases[1].apogee||aliases[0].node===aliases[1].node||aliases[0].sidereal===aliases[1].sidereal)throw Error("alias regression");
console.log(JSON.stringify({dayan:{p,q,c,bad:[96661740n,97961740n].map(phases)},kaixi:{p2,q2,c2,lag,diff,ks,constrainedPeriod:lcm(c2[1],60n),reconstructed:a+h*ks[0]},aliases,orders,combined:period*orders.reduce(lcm,1n)},(_,v)=>typeof v==="bigint"?v.toString():v,2));