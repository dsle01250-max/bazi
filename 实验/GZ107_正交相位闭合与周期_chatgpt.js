// GZ107 synthetic mean-phase experiment; no historical epoch or correction tables.
const D=195927.9756/7200,M=21262028/720000,C=365.2562222222222,v=254/19,S=365.2445;
const q=C/D,solar=C/S,gap=C-v*D,r=360*(1/D-1/M-1/S),r2=(v*(M-D)/M-solar)*360/C,drift=gap*(M-D)/D/M*360/C;
const N=1200,mod=(x,m)=>((x%m)+m)%m,err=[];let wraps=0,prev=0;
for(let i=0;i<N;i++){const a=mod(i*M,D);err.push((q-v)*a*360/C);if(i&&a<prev)wraps++;prev=a;}
const altD=195937.9756/7200;
console.log(JSON.stringify({D,M,C,v,q,gap,modernGap:gap*360/C,r,r2,drift,period:360/r,altPeriod:1/(1/altD-1/M-1/S),N,wraps,mean:err.reduce((s,x)=>s+x,0)/N,max:Math.max(...err),rms:Math.sqrt(err.reduce((s,x)=>s+x*x,0)/N)},null,2));
if(Math.abs(r-r2-drift)>1e-10)throw Error('decomposition');