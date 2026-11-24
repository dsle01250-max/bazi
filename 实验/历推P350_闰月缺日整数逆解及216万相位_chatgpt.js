// P350 BigInt core executed in V8; saved combined script not independently rerun.
const S=51840000n,I=1593336n,L=S+I,Q=30n*L,T=1577917828n,D=Q-T,gcd=(a,b)=>b?gcd(b,a%b):a;
const f=(m,d)=>{let i=m*I/S,l=m+i,q=30n*l+d,k=q*D/Q;return {m,i,l,q,k,n:q-k}};
const print=o=>console.log(JSON.stringify(o,(_,v)=>typeof v==="bigint"?v.toString():v));
const M0=1955880000n*12n,a=f(1955884960n*12n+9n,7n),b=f(4960n*12n+9n,7n),z=f(M0,0n);
print({S,I,L,Q,T,D,a,b,z,delta:a.n-z.n,weekday:[a.n%7n,b.n%7n,z.n%7n],periods:[S/gcd(S,I),Q/gcd(Q,T),T/gcd(Q,T)],year:Number(T)/4320000,month:Number(T)/Number(L),tithi:Number(T)/Number(Q)});
let leap=0,bad=0,ex=[],base=4960n*12n;
for(let m=base;m<base+1200n;m++){let x=f(m,0n),y=f(m+1n,0n);if(y.l-x.l===2n){leap++;if(ex.length<4)ex.push({m:m-base,l:x.l,next:y.l,unrepresented:x.l+1n})}else if(y.l-x.l!==1n)bad++}
let counts={0:0,1:0,2:0},errors=0;
for(let n=b.n;n<b.n+36525n;n++){let lo=(n-1n)*Q/T+1n,hi=n*Q/T;let k=Number(hi-lo+1n);counts[k]=(counts[k]||0)+1;for(let q=lo;q<=hi;q++)if(q-q*D/Q!==n)errors++;if((lo-1n)-(lo-1n)*D/Q===n||(hi+1n)-(hi+1n)*D/Q===n)errors++;}
let collapsed=0;for(let q=b.q;q<b.q+36525n;q++)if(q-q*D/Q===(q+1n)-(q+1n)*D/Q)collapsed++;
let hist={};for(let m=base;m<base+1200n;m++)for(let d=0n;d<30n;d++){let e=f(M0+m,d).n-z.n-f(m,d).n;hist[e.toString()]=(hist[e.toString()]||0)+1}
let c={7:0,8:0};for(let m=base;m<base+S/gcd(S,I);m++){let k=Number((m+228n)*I/S-m*I/S);c[k]=(c[k]||0)+1}
print({leap,bad,ex,counts,errors,collapsed,hist,monthRemainder:M0*I%S,dayRemainder:z.q*D%Q,cycle19:c,meanIntercalations19:Number(228n*I)/Number(S),meanLunarDriftDays:(Number(228n*I)/Number(S)-7)*Number(T)/Number(L)});
