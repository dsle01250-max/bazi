// IR073 frozen IR071 prefix; actual V8 double run.
const result=(()=>{
// IR071: Grahalaghava chapters 1 and 2. Mean sunrise on standard meridian; no local sunrise corrections.
const mod=(x,m)=>(x%m+m)%m, F=Math.floor, deg=(s,d,m=0,z=0)=>30*s+d+m/60+z/3600;
const date=(y,m,d)=>Date.UTC(y,m-1,d)/86400000;
const epoch=date(1520,3,29), target=date(1894,9,15), A=target-epoch;
const c=F((1816-1442)/11), yr=mod(1816-1442,11), m=5, tau=14;
const solarMonths=12*yr+m, leap=F((solarMonths+2*c+10)/33), t=30*(solarMonths+leap)+tau+F(c/6), a=t-F(t/64), week=mod(a+5*c,7);
const adj=[-1,0,1].filter(d=>mod(a+d+5*c,7)===5);
const g={sun:[deg(11,19,41),deg(0,1,49,11),1-1/70-1/9000],moon:[deg(11,19,6),deg(0,3,46,11),14-14/17-1/8400],apogee:[deg(5,17,33),deg(9,2,45),1/9+1/4200]};
const v={sun:[deg(11,19,47,13),deg(0,1,49,8),g.sun[2]],moon:[deg(11,18,53,25),deg(0,3,46,37),g.moon[2]],apogee:[deg(5,16,4,41),deg(9,2,45,20),g.apogee[2]]};
function mean(x,n,mode){const q=F(n/4016),r=mod(n,4016);return mod(x[0]+(mode==='single'?n*x[2]:r*x[2]-q*x[1]),360)}
function correction(k,isSun){k=mod(k,360);const half=k%180,b=Math.min(half,180-half),z=b/(isSun?9:6),p=((isSun?20:30)-z)*z;return (k<180?1:-1)*p/((isSun?57:56)-p/(isSun?9:20))}
function state(n,params,mode){let s=mean(params.sun,n,mode),m=mean(params.moon,n,mode),p=mean(params.apogee,n,mode),st=mod(s+correction(78-s,true),360),mt=mod(m+correction(p-m,false),360);return {s,m,p,st,mt,meanTithi:F(mod(m-s,360)/12)+1,trueTithi:F(mod(mt-st,360)/12)+1,nakshatra:F(mt/(360/27))+1,yoga:F(mod(mt+st,360)/(360/27))+1}}
const obs=[1,2,3,4,5,6,7,8,9,10,11,12,13,13,14,15,16,17,18,19,20,21,23,24,25,26,27,28,29,30];
const nak=[11,12,13,14,15,16,17,18,19,20,21,21,22,23,24,25],yog=[21,22,23,24,25,26,27,1,2,3,4,5,6,7,8,9];
const start=date(1894,8,31);
const rows=obs.map((o,i)=>({date:new Date((start+i)*86400000).toISOString().slice(0,10),obs:o,obsNak:nak[i]??null,obsYoga:yog[i]??null,n:start+i-epoch,g:state(start+i-epoch,g,'cycle'),v:state(start+i-epoch,v,'cycle'),single:state(start+i-epoch,g,'single')}));

const P={
 Mars:{k:deg(10,7,8),d:deg(1,25,32),v:10/19-10/(73*60),ap:120,sh:[0,58,117,174,228,279,325,365,393,400,368,249,0],ma:[0,29,57,85,109,124,130],vel:31+26/60,ms:1/5,ss:1/5},
 Mercury:{k:deg(8,29,33),d:deg(4,3,27),v:87/28-1/(38*60),ap:210,sh:[0,41,81,117,150,178,199,212,212,195,155,89,0],ma:[0,12,21,28,33,35,36],vel:59+8/60,ms:2/5,ss:6/5,inner:true},
 Jupiter:{k:deg(7,2,16),d:deg(0,26,18),v:1/12-1/(70*60),ap:180,sh:[0,25,47,68,85,98,106,108,102,89,66,36,0],ma:[0,14,27,39,48,55,57],vel:5,ms:1/30,ss:1/3},
 Venus:{k:deg(7,20,9),d:deg(1,14,2),v:3/5+3/181,ap:90,sh:[0,63,126,186,246,302,354,402,440,461,443,326,0],ma:[0,6,11,13,14,15,15],vel:59+8/60,ms:2/5,ss:1/4,inner:true},
 Saturn:{k:deg(9,15,21),d:deg(7,15,42),v:1/30+1/(156*60),ap:240,sh:[0,15,28,39,48,54,57,57,53,45,33,18,0],ma:[0,19,40,60,77,89,93],vel:2,ms:1/75,ss:2/5}
};
const N=[deg(0,27,38),deg(7,2,50),-1/19-1/(45*60)];
function interp(tab,x){const i=Math.min(tab.length-2,F(x/15));return {y:(tab[i]+(tab[i+1]-tab[i])*(x-i*15)/15)/10,diff:tab[i+1]-tab[i]}}
function sh(p,k){k=mod(k,360);const q=interp(p.sh,Math.min(k,360-k));return {...q,y:q.y*(k<=180?1:-1)}}
function ma(p,k){k=mod(k,360);const h=k%180,b=Math.min(h,180-h),q=interp(p.ma,b);return {...q,y:q.y*(k<180?1:-1),diff:q.diff*(k>=90&&k<270?1:-1)}}
function planet(p,n,mode='native'){const sun=mean(g.sun,n,'cycle'),pm=mean([p.k,p.d,p.v],n,'cycle'),m=p.inner?sun:pm,ap=p.inner?mod(sun+pm,360):sun,k=ap-m,first=sh(p,k),mid=m+first.y/2,mc=ma(p,p.ap-(mode==='noHalf'?m:mid)),m2=m+mc.y,sc=sh(p,mode==='noRecompute'?k:ap-m2),lon=mod(m2+sc.y,360),speed=p.vel+mc.diff*p.ms+sc.diff*p.ss;return {m,pm,k:mod(k,360),first:first.y,mid,manda:mc.y,finalAnomaly:mod(ap-m2,360),sighra:sc.y,lon,speed,sign:F(lon/30)+1}}
const published=[
{n:A,Sun:[4,29,27,9,58,30],Mars:[0,10,26,2,-5,-6],Mercury:[5,8,37,22,106,20],Jupiter:[2,12,25,7,7,54],Venus:[4,12,19,44,73,44],Saturn:[6,3,48,43,6,15],Node:[11,9,16,7,-3,-11],moonSign:11},
{n:A+14,Sun:[5,13,10,7,59,1],Mars:[0,9,13,30,-8,-4],Mercury:[6,2,27,1,95,56],Jupiter:[2,13,49,4,5,54],Venus:[4,28,31,4,73,44],Saturn:[6,5,17,7,7,2],Node:[11,8,31,35,-3,-11],moonSign:6}
];
const result=published.map(r=>{const predictions={};for(const mode of ['native','noHalf','noRecompute']){predictions[mode]=Object.fromEntries(Object.entries(P).map(([k,p])=>{const q=planet(p,r.n,mode),o=r[k],lon=deg(...o.slice(0,4)),speed=o[4]+o[5]/60;return [k,{...q,observed:lon,observedSpeed:speed,err:mod(q.lon-lon+180,360)-180,speedErr:q.speed-speed,signMatch:q.sign===o[0]+1}]}))}
const z=state(r.n,g,'cycle'),node=mean(N,r.n,'cycle'),nodeObserved=deg(...r.Node.slice(0,4));
return {n:r.n,node,nodeObserved,nodeErrArcsec:(node-nodeObserved)*3600,moon:z.mt,moonSign:r.moonSign,sun:z.st,sunObserved:deg(...r.Sun.slice(0,4)),predictions}});
const stats=Object.fromEntries(['native','noHalf','noRecompute'].map(k=>{const q=result.flatMap(r=>Object.values(r.predictions[k]));return [k,{sign:q.filter(z=>z.signMatch).length,within3Arcsec:q.filter(z=>Math.abs(z.err)*3600<3).length,velocityWithin1Arcsec:q.filter(z=>Math.abs(z.speedErr)*60<1).length,maeDegrees:q.reduce((s,z)=>s+Math.abs(z.err),0)/q.length}]}));
const checks={allFiveSign:stats.native.sign===10,allFivePosition3Arcsec:stats.native.within3Arcsec===10,allFiveVelocity1Arcsec:stats.native.velocityWithin1Arcsec===10,nodeBoth1Arcsec:result.every(r=>Math.abs(r.nodeErrArcsec)<1),moonSignsBoth:result.every(r=>F(r.moon/30)+1===r.moonSign),sunSignsBoth:result.every(r=>F(r.sun/30)===F(r.sunObserved/30)),noHalfEqual:stats.noHalf.within3Arcsec===stats.native.within3Arcsec,noRecomputeEqual:stats.noRecompute.sign===stats.native.sign};
return {scope:'two printed panchanga charts; five planets chapter 3 standard mean sunrise, no local correction or historical rounding; moon sign only; node retrograde; velocity sign and anomaly branch provisional; no target fitting',sourceBlob:'0ee295d595576618f565ca4a855a8c3ffc67daf1',P,N,published,result,stats,checks};

})();
console.log(JSON.stringify(result,null,2));
