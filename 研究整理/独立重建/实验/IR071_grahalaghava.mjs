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
const scores={};for(const k of ['g','v','single'])scores[k]={mean:rows.filter(r=>r[k].meanTithi===r.obs).length,true:rows.filter(r=>r[k].trueTithi===r.obs).length,nakshatra:rows.slice(0,16).filter(r=>r[k].nakshatra===r.obsNak).length,yoga:rows.slice(0,16).filter(r=>r[k].yoga===r.obsYoga).length,errors:rows.filter(r=>r[k].trueTithi!==r.obs).map(r=>[r.date,r.obs,r[k].trueTithi]),nakErrors:rows.slice(0,16).filter(r=>r[k].nakshatra!==r.obsNak).map(r=>[r.date,r.obsNak,r[k].nakshatra]),yogaErrors:rows.slice(0,16).filter(r=>r[k].yoga!==r.obsYoga).map(r=>[r.date,r.obsYoga,r[k].yoga])};
const circular=(x)=>mod(x+180,360)-180;
const cycleClosure=Object.fromEntries(Object.entries(g).map(([k,x])=>[k,{perCycleDegrees:circular(4016*x[2]+x[1]),at34CyclesDegrees:circular(34*(4016*x[2]+x[1]))}]));
const comparisonSunAtFullMoon=Object.fromEntries(['g','v','single'].map(k=>[k,{published:deg(4,29,27,9),candidate:rows[15][k].st,diffArcmin:60*circular(rows[15][k].st-deg(4,29,27,9))}]));
const checks={civilCount:A===34*4016+227,prolepticGregorianWrong:target-date(1520,3,19)===A,rawAhargana:a===227,weekdayAdjustedAhargana:a+adj[0]===227,nativeTithi:scores.g.true===30,meanTithi:scores.g.mean===30,allTithiModelsDiscriminated:scores.g.true>scores.v.true&&scores.g.true>scores.single.true,nativeNakshatra:scores.g.nakshatra===16,nativeYoga:scores.g.yoga===16,nativeSunWithinArcminute:Math.abs(comparisonSunAtFullMoon.g.diffArcmin)<1,cycleEquivalent:Object.values(cycleClosure).every(x=>Math.abs(x.perCycleDegrees)<1e-9)};
console.log(JSON.stringify({scope:'1894 Poona conditional calendar labels, base Grahalaghava standard-meridian orbital correction only; not local time, velocities, termination or historical full horoscope; source table electronic transcription',A,wrongGregorian:target-date(1520,3,19),epochWeekday:new Date(epoch*86400000).getUTCDay(),c,yr,m,tau,solarMonths,leap,t,a,week,adj,corrected:a+adj[0],g,v,cycleClosure,scores,rows,comparisonSunAtFullMoon,checks},null,2));
