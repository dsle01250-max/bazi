function run(){
const mod=(x,n=360)=>(x%n+n)%n,r=x=>x*Math.PI/180,d=x=>x*180/Math.PI,wrap=x=>mod(x+180)-180,eps=23.53262054077542,br="子丑寅卯辰巳午未申酉戌亥";
const obs=[302.32393585347324,332.5946571938975,4.8212151701197286,36.596464138313365,66.18918708034744,94.08075398862445,122.32684339130606,152.58751155007087,184.81594217777865,216.59730190345167,246.1815486334983,273.0856368452393+360/365.2575];
const ra=l=>mod(d(Math.atan2(Math.cos(r(eps))*Math.sin(r(l)),Math.cos(r(l))))),dec=l=>d(Math.asin(Math.sin(r(eps))*Math.sin(r(l))));
function asc(l,t,phi){const theta=r(ra(l)+15*(t-12)),p=r(phi),A=Math.cos(p)*Math.cos(theta),B=Math.cos(p)*Math.sin(theta)*Math.cos(r(eps))+Math.sin(p)*Math.sin(r(eps));let v=mod(d(Math.atan2(A,-B)));if(-Math.sin(theta)*Math.cos(r(v))+Math.cos(theta)*Math.cos(r(eps))*Math.sin(r(v))<0)v=mod(v+180);return v}
const rise=(l,p)=>12-d(Math.acos(-Math.tan(r(p))*Math.tan(r(dec(l)))))/15;
const eq=l=>mod(10-Math.floor(mod(l+1e-9)/30),12);
const eqRA=a=>mod(0-Math.floor(mod(a-304.428143159278+1e-9)/30),12);
const jHist=(l,y)=>{const b=obs.map((v,i)=>[mod(v+(y-1280)*51/3600),mod(-i,12)]).sort((a,b)=>a[0]-b[0]);let k=b.findLastIndex(x=>x[0]<=l);return b[k<0?11:k][1]};
const h=t=>Math.floor(mod(t+1,24)/2);
const build=l=>mod(2+Math.floor(mod(l-315)/30),12);
const A=l=>mod(2-build(l),12);
const m=(a,H)=>mod(a+3-H,12);
const models=["month","zhongqi","historic","linear","riseLinear","projectRA","equatorDiscrete"];
let lat=[];
for(const p of [0,20,40,55]){
 let stats=Object.fromEntries(models.map(k=>[k,{hit:0,n:0}]));let geo={max:0,sum:0,n:0},eqTest={hit:0,n:0},hist2026={hit:0,n:0},season=[];
 for(let i=0;i<360;i++){let l=i+.5,rt=rise(l,p);for(let j=0;j<144;j++){let t=(j+.5)/6,H=h(t),as=asc(l,t,p),q=eq(as),qH=jHist(as,1280),q2=jHist(as,2026),aRA=mod(ra(l)+15*(t-6)),lin=mod(l+15*(t-6)),rl=mod(l+15*(t-rt)),proj=mod(d(Math.atan2(Math.sin(r(aRA))/Math.cos(r(eps)),Math.cos(r(aRA))))),pred={month:m(A(l),H),zhongqi:m(eq(l),H),historic:m(jHist(l,1280),H),linear:eq(lin),riseLinear:eq(rl),projectRA:eq(proj),equatorDiscrete:m(eqRA(ra(l)),H)};
 for(let k of models){let target=k==="historic"?qH:k==="equatorDiscrete"?eqRA(aRA):q;stats[k].hit+=Number(pred[k]===target);stats[k].n++}
 hist2026.hit+=Number(m(jHist(l,2026),H)===q2);hist2026.n++;
 geo.sum+=Math.abs(wrap(as-lin));geo.max=Math.max(geo.max,Math.abs(wrap(as-lin)));geo.n++;
 }
 for(let H=0;H<12;H++){const t=2*H,alpha=mod(ra(l)+15*(t-6));eqTest.hit+=Number(m(eqRA(ra(l)),H)===eqRA(alpha));eqTest.n++}
 }
 for(const l of [0,90,180,270]){const t=rise(l,p);season.push({l,rise:t,asc:asc(l,t,p),hour:br[h(t)],fixed6:asc(l,6,p),dawnError:wrap(asc(l,6,p)-l),dawnM:br[m(eq(l),3)],trueDawnM:br[m(eq(l),h(t))]})}
 lat.push({p,stats,geo:{max:geo.max,mae:geo.sum/geo.n},eqTest,hist2026,season})
}
let discrete={n:0,match:0,shiftHist:0};for(let i=0;i<360;i++){let l=i+.5;for(let H=0;H<12;H++){discrete.n++;discrete.match+=Number(m(A(l)-(mod(l-315,30)>=15?1:0),H)===m(eq(l),H));discrete.shiftHist+=Number(mod(m(jHist(l,1280),H)-m(eq(l),H),12)===mod(jHist(l,1280)-eq(l),12))}}
const counterexamples=[100,280].map(l=>({l,time:6,input:br[eq(l)],M:br[m(eq(l),3)],results:[0,20,40,55].map(p=>({p,asc:asc(l,6,p),pal:br[eq(asc(l,6,p))]}))}));
return {eps,obs,lat,discrete,counterexamples,sourceExample:{month:3,h:"戌",start:"戌",m:br[m(10,10)]},notes:"Geometric, no Swiss, solar apparent local time, no refraction; uniform longitude and time grid, not empirical birth data. RA model tests equatorial east rather than true ecliptic asc."}
}
console.log(JSON.stringify(run(),null,2));
