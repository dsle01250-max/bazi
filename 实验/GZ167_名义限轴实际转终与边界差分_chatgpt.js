// GZ167 original nominal / physical phase axis controls, no fitted per-row shifts.
function run(){
const T=27.5546,M=13.36875,Mr=13.3687,a=12.2,V=[14.6764,14.5573,14.4029,14.213,13.9877,13.7271,13.4446,13.2353,12.9475,12.6948,12.4777,12.296,12.1496,12.0462,12.0852,12.2122,12.3752,12.573,12.8063,13.0753,13.3377,13.5712,13.8511,14.0955,14.3046,14.4782,14.6163,14.7154],L=[0,12.2,24.4,36.6,48.8,61,73.2,82.6,70.4,58.2,46,33.8,21.6,9.4,2.8,15,27.2,39.4,51.6,63.8,76,79.8,67.6,55.4,43.2,31,18.8,6.6];
const P=x=>x*(11110000-28100*x-325*x*x)/1e8,mod=(x,m)=>((x%m)+m)%m;
const stat=a=>({n:a.length,rmse:Math.sqrt(a.reduce((s,x)=>s+x*x,0)/a.length),max:Math.max(...a.map(Math.abs)),bias:a.reduce((s,x)=>s+x,0)/a.length});
function f(t,h,fold=h/2){let u=mod(t*a,2*h),q=u<h?u:u-h;return (u<h?1:-1)*P(q<=fold?q:h-q)}
let candidates={nominal:t=>f(t,168),actual:t=>f(t,T*a/2),actualHalfNominalFold:t=>f(t,T*a/2,84),actualTimeNominalFold:t=>{let u=mod(t,T),q=(u<T/2?u:u-T/2)*a;return(u<T/2?1:-1)*P(q<=84?q:168-q)},normalizedNominal:t=>f(t*336/(T*a),168)};
let tests={};
for(let [name,g] of Object.entries(candidates)){
let vals=Array.from({length:29},(_,i)=>g(i)),rates=V.map((x,i)=>Mr+vals[i+1]-vals[i]);
tests[name]={limits:Array.from({length:28},(_,i)=>{let h=name==="nominal"?168:T*a/2,u=mod(i*a,2*h),q=mod(u,h);return Math.min(q,h-q)}),rateErrorFirst27:stat(rates.slice(0,27).map((v,i)=>v-V[i])),rateErrorAll:stat(rates.map((v,i)=>v-V[i])),rate13:rates[13],rate14:rates[14],rate27:rates[27],D14:vals[14],D28:vals[28],lastPhysicalMean:M+(g(T)-g(27))/(T-27),cycleResidual:g(T)-g(0)};
}
let implied14a=1.0168+V[13]-Mr,implied14b=-1.5923-V[14]+Mr,implied28=V[27]-Mr-.7201;
const invert=y=>{let l=0,r=12.2;for(let i=0;i<64;i++){let m=(l+r)/2;if(P(m)<y)l=m;else r=m}return(l+r)/2};
let lastCandidates={nominal28:P(28*a-336),actual28:P((28-T)*a),implied:implied28,impliedLimit:invert(implied28),impliedCycle:(28*a-invert(implied28))/a};
let p14a=invert(-implied14a),p14b=invert(-implied14b);
let ordinary=V.slice(0,27).reduce((s,x)=>s+x,0),partial=T-27,base=M*T;
let integrals={publishedTail:ordinary+V[27]*partial,actualPolynomial:base,nominalPolynomial:M*T+candidates.nominal(T),fixed28Rows:V.reduce((s,x)=>s+x,0)};
return {parameters:{T,M,Mr,nominalT:336/a,actualHalf:T*a/2,actualFull:T*a,offsetMinutes:(T-336/a)*1440},tests,implied14:{a:implied14a,b:implied14b,difference:implied14a-implied14b,limitA:p14a,limitB:p14b,nominalL:2.8,actualL:14*a-T*a/2},lastCandidates,integrals,cycleResidual:integrals.publishedTail-base};
}
console.log(JSON.stringify(run(),null,2));
