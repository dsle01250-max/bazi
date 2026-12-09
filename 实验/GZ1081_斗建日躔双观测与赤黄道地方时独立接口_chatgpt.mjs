function run(){
 const rad=Math.PI/180,d=180/Math.PI,eps=23.44*rad,rate=360/365.25;
 const wrap=x=>((x+180)%360+360)%360-180;
 function state(l,p,h){let L=l*rad,P=p*rad,H=h*rad;let a=Math.atan2(Math.cos(eps)*Math.sin(L),Math.cos(L))*d,delta=Math.asin(Math.sin(eps)*Math.sin(L));let u=(Math.sin(H)-Math.sin(P)*Math.sin(delta))/(Math.cos(P)*Math.cos(delta));if(Math.abs(u)>1)return null;let t=Math.acos(u)*d;return {a,delta:delta*d,H:t,theta:a+t};}
 const lat=[0,15,25,35,45,55],alt=[0,-6,-12,-18],anchors=[330,0,30],days=[1,4,5],rows=[];
 for(const p of lat)for(const h of alt){let samples=anchors.map((l,i)=>{let x=state(l,p,h),y=state(l+rate*days[i],p,h);return {lambda:l,day:days[i],ra:wrap(y.a-x.a),hourAngle:y.H-x.H,sidereal:wrap(y.theta-x.theta),anchorTheta:x.theta};});rows.push({p,h,samples,spread:Math.max(...samples.map(x=>x.sidereal))-Math.min(...samples.map(x=>x.sidereal))});}
 let fixed=rows.map(x=>({p:x.p,h:x.h,theta:anchors.map((l,i)=>x.samples[i].anchorTheta)}));
 const gap=[0,1,2].map(i=>({lambda:anchors[i],min:Math.min(...rows.map(x=>x.samples[i].sidereal)),max:Math.max(...rows.map(x=>x.samples[i].sidereal))}));
 const spans=anchors.map((l,i)=>Math.max(...fixed.map(x=>x.theta[i]))-Math.min(...fixed.map(x=>x.theta[i])));
 const checks={count:rows.length===24,allFinite:rows.every(x=>x.samples.every(s=>Number.isFinite(s.sidereal))),identity:rows.every(x=>x.samples.every(s=>Math.abs(s.ra+s.hourAngle-s.sidereal)<1e-10)),equatorSunset:rows[0].samples.every(s=>Math.abs(s.hourAngle)<1e-10),nonoverlap:gap[0].max<gap[1].min&&gap[0].max<gap[2].min,noCommonShift:rows.every(x=>x.spread>0.1),siteDependence:spans.every(x=>x>1)};
 if(!Object.values(checks).every(Boolean))throw Error(JSON.stringify(checks));
 return {parameters:{lat,alt,anchors,days,eps:23.44,rate,domain:"uniform tropical longitude, fixed solar altitude, no historical star or date fit"},checks,gap,spans,minSpread:Math.min(...rows.map(x=>x.spread)),maxSpread:Math.max(...rows.map(x=>x.spread)),rows};
}
console.log(JSON.stringify(run(),null,2));
