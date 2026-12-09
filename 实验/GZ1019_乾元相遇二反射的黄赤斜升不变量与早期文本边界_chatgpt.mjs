function experiment(){
 const R=Math.PI/180,mod=x=>(x%360+360)%360,wrap=x=>mod(x+180)-180,abs=Math.abs,checks=[],check=(n,v)=>{if(!v)throw Error(n);checks.push(n)};
 function geo(l,b,p,e){let L=l*R,B=b*R,P=p*R,E=e*R,x=Math.cos(B)*Math.cos(L),y=Math.cos(B)*Math.sin(L)*Math.cos(E)-Math.sin(B)*Math.sin(E),z=Math.cos(B)*Math.sin(L)*Math.sin(E)+Math.sin(B)*Math.cos(E),a=mod(Math.atan2(y,x)/R),d=Math.asin(z)/R,k=Math.tan(P)*Math.tan(d*R);if(abs(k)>=1)throw Error("outside horizon domain");let q=Math.asin(k)/R;return {ra:a,dec:d,q,F:mod(a-q),D:12+2*q/15};}
 const results=[];
 for(const e of [23.5,24])for(const p of [0,20,35,45,60]){
 let mx={eqRA:0,eqF:0,eqDay:0,eqRiseInterval:0,solRA:0,solDay:0,solF:0,solFpred:0,solRiseInterval:0,eqFixedBeta:0,eqReflectedBeta:0,solBeta:0},n=0;
 for(let l=0;l<360;l++){let a=geo(l,0,p,e),u=geo(-l,0,p,e),v=geo(180-l,0,p,e),width=x=>mod(geo(x+.5,0,p,e).F-geo(x-.5,0,p,e).F);
 let t={eqRA:abs(wrap(a.ra+u.ra)),eqF:abs(wrap(a.F+u.F)),eqDay:abs(a.D+u.D-24),eqRiseInterval:abs(width(l)-width(-l)),solRA:abs(wrap(a.ra+v.ra-180)),solDay:abs(a.D-v.D),solF:abs(wrap(a.F+v.F-180)),solFpred:abs(wrap(a.F+v.F-180+2*a.q)),solRiseInterval:abs(width(l)-width(180-l)),eqFixedBeta:0,eqReflectedBeta:0,solBeta:0};
 for(let beta of [-5,5]){let w=geo(l,beta,p,e),f=geo(-l,beta,p,e),g=geo(-l,-beta,p,e),s=geo(180-l,beta,p,e);t.eqFixedBeta=Math.max(t.eqFixedBeta,abs(w.dec+f.dec));t.eqReflectedBeta=Math.max(t.eqReflectedBeta,abs(w.dec+g.dec),abs(wrap(w.F+g.F)),abs(w.D+g.D-24));t.solBeta=Math.max(t.solBeta,abs(w.dec-s.dec),abs(w.D-s.D),abs(wrap(w.ra+s.ra-180)));}
 for(const k of Object.keys(mx))mx[k]=Math.max(mx[k],t[k]);n++;}
 const intervals=[[-30,0],[0,30],[60,90],[90,120]].map(([a,b])=>({a,b,arc:mod(geo(b,0,p,e).F-geo(a,0,p,e).F),siderealMinutes:4*mod(geo(b,0,p,e).F-geo(a,0,p,e).F)}));
 const examples=[[355,5],[85,95],[340,20],[20,160]].map(([a,b])=>({a,b,left:geo(a,0,p,e),right:geo(b,0,p,e)}));
 check(`反射不变量 ε${e} φ${p}`,["eqRA","eqF","eqDay","eqRiseInterval","solRA","solDay","solFpred","eqReflectedBeta","solBeta"].every(k=>mx[k]<1e-9));
 check(`非赤道斜升差 ε${e} φ${p}`,p===0?mx.solF<1e-9&&mx.solRiseInterval<1e-9:mx.solF>1&&mx.solRiseInterval>0.01);
 results.push({p,e,n,mx,intervals,examples});}
 check("黄纬不翻转破坏春分轴反射",results.every(x=>x.mx.eqFixedBeta>9));
 check("3600个中心点",results.reduce((s,x)=>s+x.n,0)===3600);
 return {scope:"Modern spherical geometry ideal horizon; lambda tropical longitude, beta ecliptic latitude, phi observer latitude. D is ideal solar daylight for beta=0 and ideal diurnal arc duration for other objects. F=alpha−q, rising sidereal angle F−90. No historical ephemeris. Epsilon23.5/24 and five latitudes sensitivity conditions. First execution failed from uninitialized three beta statistic keys, fixed and rerun.",results,checks};}
console.log(JSON.stringify(experiment(),null,2));
