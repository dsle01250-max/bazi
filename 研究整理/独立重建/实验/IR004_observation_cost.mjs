function run(){
const r=Math.PI/180,mod=(x,n)=>(x%n+n)%n,e=23.4392911;
function alpha(l){return l===360?360:mod(Math.atan2(Math.sin(l*r)*Math.cos(e*r),Math.cos(l*r))/r,360)}
function oa(l,p){return alpha(l)-Math.asin(Math.tan(p*r)*Math.tan(Math.asin(Math.sin(l*r)*Math.sin(e*r))))/r}
function asc(t,p){return mod(Math.atan2(Math.cos(t*r),-Math.sin(t*r)*Math.cos(e*r)-Math.tan(p*r)*Math.sin(e*r))/r,360)}
const index=x=>Math.floor(mod(x,360)/30);
const out=[];
for(const p of [0,20,40,55]){
const bounds=Array.from({length:12},(_,k)=>oa(k*30,p)-90);
function possible(lo,hi){const v=new Set([index(asc(lo,p)),index(asc(hi,p))]);for(let k=0;k<12;k++){const x=bounds[k];for(let n=-3;n<=3;n++)if(x+360*n>lo+1e-9&&x+360*n<hi-1e-9)v.add(k)}return [...v].sort((a,b)=>a-b)}
const cells=[];let n=0,solar=0,clock=0,adaptive=0,full=0,cover=0,thetaOnly=0;
for(let s=0;s<12;s++)for(let h=0;h<12;h++){
const lo=alpha(30*s),hi=alpha(30*(s+1)),t0=30*h-180;
const coarse=possible(lo+t0-15,hi+t0+15);let ns=0,nt=0,cnt=0;
for(let u=0;u<30;u++)for(let j=0;j<8;j++){
const l=30*s+u+.5,t=t0-15+(j+.5)*30/8,theta=alpha(l)+t,truth=index(asc(theta,p));
const S=possible(alpha(l)+t0-15,alpha(l)+t0+15),T=possible(lo+t,hi+t);
if(!coarse.includes(truth)||!S.includes(truth)||!T.includes(truth))throw Error('coverage');
cover++;ns+=+(S.length===1);nt+=+(T.length===1);cnt++;
const q=mod(theta,360);const k=bounds.findIndex((v,i)=>mod(q-v,360)<mod(bounds[(i+1)%12]-v,360));
if(k!==truth)throw Error('boundary lookup');thetaOnly++;
}
cells.push({s,h,coarse,solar:ns,clock:nt,n:cnt,prefer:ns>nt?'solar':ns<nt?'clock':'tie'});
n+=cnt;solar+=ns;clock+=nt;adaptive+=Math.max(ns,nt);full+=+(coarse.length===1)*cnt;
}
const gaps=bounds.map((v,i)=>mod(bounds[(i+1)%12]-v,360));
const precision=[.5,1,1.8,3.6,7.5,15].map(d=>({halfWidthDegrees:d,halfWidthSiderealMinutes:4*d,uniquePhaseFraction:gaps.reduce((s,v)=>s+Math.max(0,v-2*d),0)/360}));
out.push({p,n,full,solar,clock,adaptive,thetaOnly,coverage:cover,queryCost:{solarFirst:2-solar/n,clockFirst:2-clock/n,adaptive:2-adaptive/n},preferences:{solar:cells.filter(c=>c.prefer==='solar').length,clock:cells.filter(c=>c.prefer==='clock').length,tie:cells.filter(c=>c.prefer==='tie').length},boundaryDegrees:bounds.map(v=>mod(v,360)),gaps,precision,cells});
}
const checks=[out.every(x=>x.n===34560),out.every(x=>x.full===0),out.every(x=>x.coverage===x.n),out.every(x=>x.thetaOnly===x.n),out.every(x=>x.adaptive>=Math.max(x.solar,x.clock)),out.every(x=>x.solar<x.n&&x.clock<x.n),out.every(x=>Math.abs(x.gaps.reduce((s,v)=>s+v,0)-360)<1e-8),out.every(x=>Math.abs(x.precision[1].uniquePhaseFraction-336/360)<1e-10),out.every(x=>x.precision.every((v,i,a)=>i===0||v.uniquePhaseFraction<=a[i-1].uniquePhaseFraction+1e-12))];
if(checks.some(x=>!x))throw Error(JSON.stringify(checks));return {scope:'conditional interval sets; samples only for query cost; no historical frequencies',e,out,assertions:checks.length};
}
console.log(JSON.stringify(run(),null,2));
