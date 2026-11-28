// GZ138 source-conditioned white-circle coordinate candidate. Not historical ephemeris.
const run=()=>{
const C=365.2575,Q=C/4,k=360/C,mod=(x,m)=>(x%m+m)%m,rad=x=>x*Math.PI/180,deg=x=>x*180/Math.PI;
function delta(a,K,div=1000){let q=Math.floor(mod(a,C)/Q),u=mod(a,Q),x=Math.min(u,Q-u);return (q%2?-1:1)*x*(K-x)/div;}
function exact(a,I){let r=rad(mod(a,C)*k),t=deg(Math.atan2(Math.sin(r)/Math.cos(rad(I*k)),Math.cos(r)));return (mod(t-mod(a,C)*k+180,360)-180)/k;}
const rows=[];
for(let z of [-1,-.5,0,.5,1]){
let K=98+24*z,I=23.9+14.66*25/61*z,stats={};
for(let div of [100,1000,10000]){let s=0,max=0,m=0,n=0;for(let j=0;j<3600;j++){let a=j*C/3600,x=delta(a,K,div),y=exact(a,I),e=(x-y)*k;s+=e*e;max=Math.max(max,Math.abs(e));m=Math.max(m,Math.abs(x*k));n++;}stats[div]={rmse:Math.sqrt(s/n),max,peak:m};}
let minSlope=Infinity,maxSlope=-Infinity;for(let j=0;j<3600;j++){let a=j*C/3600,b=(j+1)*C/3600,v=1+(delta(b,K)-delta(a,K))/(b-a);minSlope=Math.min(minSlope,v);maxSlope=Math.max(maxSlope,v);}
rows.push({z,K,I,I_modern:I*k,stats,minSlope,maxSlope,atQuarter:delta(Q/2,K)*k});
}
let crossing={n:0,max:0,sum:0,example:null};
for(let K of [74,98,122])for(let v of [12,13.36875,15])for(let a=0;a<C;a+=.5){let b=a+v,wa=a+delta(a,K),wb=b+delta(b,K);for(let t of [.25,.5,.75]){let left=(1-t)*wa+t*wb,right=a+t*v+delta(a+t*v,K),e=(left-right)*k;crossing.n++;crossing.sum+=e*e;if(Math.abs(e)>crossing.max){crossing.max=Math.abs(e);crossing.example={K,v,a,t,e}}}}
crossing.rmse=Math.sqrt(crossing.sum/crossing.n);delete crossing.sum;
return {C,Q,rows,crossing};
};
console.log(JSON.stringify(run(),null,2));
