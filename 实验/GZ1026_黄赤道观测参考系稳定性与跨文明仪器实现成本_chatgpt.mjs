// GZ1026 synthetic geometry; not historical observational precision.
function run(){
 const rad=Math.PI/180,e=23.44*rad,cl=x=>Math.max(-1,Math.min(1,x)),dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),norm=a=>Math.sqrt(dot(a,a)),ang=(a,b)=>Math.acos(cl(dot(a,b)))/rad;
 const n=t=>[Math.sin(e)*Math.cos(t),Math.sin(e)*Math.sin(t),Math.cos(e)],z=[0,0,1],n0=n(0),u=[Math.cos(e),0,-Math.sin(e)],v=[0,1,0];
 const phase=(m)=>2*Math.PI*m/1440;
 const rows=[0,1,4,10,30,60,120,180,360,720,1440].map(m=>{const p=phase(m),nt=n(p),a=ang(n0,nt);let max=0;for(let l=0;l<360;l++){let q=l*rad,r=[u[0]*Math.cos(q)+v[0]*Math.sin(q),u[1]*Math.cos(q)+v[1]*Math.sin(q),u[2]*Math.cos(q)+v[2]*Math.sin(q)],rr=[Math.cos(p)*r[0]-Math.sin(p)*r[1],Math.sin(p)*r[0]+Math.cos(p)*r[1],r[2]];max=Math.max(max,Math.abs(Math.asin(cl(dot(n0,rr)))/rad));}return {siderealMinutes:m,rotationDegrees:p/rad,equatorPlaneTilt:0,eclipticPoleDisplacement:a,maxFixedRingApparentLatitudeGrid:max,gridResidual:a-max,analytic:Math.acos(cl(Math.cos(e)**2+Math.sin(e)**2*Math.cos(p)))/rad};});
 const time=[1,5,10,30,60,180,360].map(m=>({meanSolarMinutes:m,moonMeanSiderealMotion:360/27.321661/24*m/60,moonSunMeanElongationMotion:360/29.530589/24*m/60,solarMotion:360/365.2422/24*m/60,earthRotationAboutPole:360/23.9344696*m/60}));
 // Identical observation vector recovered by either full calibrated frame; explicit longitude offset not determined by plane normal alone.
 let maxVectorRoundTrip=0,maxTrackedLatitude=0, count=0;
 for(let tm=0;tm<1440;tm+=15){const p=phase(tm),rot=r=>[Math.cos(p)*r[0]-Math.sin(p)*r[1],Math.sin(p)*r[0]+Math.cos(p)*r[1],r[2]],U=rot(u),V=rot(v),N=n(p);for(let L=0;L<360;L+=5){for(let B of [-5,0,5]){let l=L*rad,b=B*rad,r=U.map((x,i)=>x*Math.cos(b)*Math.cos(l)+V[i]*Math.cos(b)*Math.sin(l)+N[i]*Math.sin(b));let a=[dot(U,r),dot(V,r),dot(N,r)];let rr=U.map((x,i)=>x*a[0]+V[i]*a[1]+N[i]*a[2]);maxVectorRoundTrip=Math.max(maxVectorRoundTrip,norm(rr.map((x,i)=>x-r[i])));maxTrackedLatitude=Math.max(maxTrackedLatitude,Math.abs(Math.asin(cl(a[2]))/rad-B));count++;}}}
 const at=m=>rows.find(x=>x.siderealMinutes===m);
 const checks=[],ok=(s,v)=>{if(!v)throw Error(s);checks.push(s)};
 ok("fixed equator normal",rows.every(r=>r.equatorPlaneTilt===0)&&Math.abs(dot(z,n(0))-dot(z,n(Math.PI)))<1e-12);
 ok("ecliptic plane returns after sidereal day",at(1440).eclipticPoleDisplacement<1e-5);
 ok("half sidereal day maximum pole displacement 2 obliquity",Math.abs(at(720).eclipticPoleDisplacement-46.88)<1e-10);
 ok("analytic pole displacement matches vector geometry",rows.every(r=>Math.abs(r.analytic-r.eclipticPoleDisplacement)<1e-5));
 ok("fixed ring can exhibit apparent latitude equal to plane difference, within 1-degree sampling",rows.every(r=>Math.abs(r.gridResidual)<.01));
 ok("calibrated frame full-vector roundtrip",count===20736&&maxVectorRoundTrip<1e-12);
 ok("tracked frame latitude recovered",maxTrackedLatitude<1e-10);
 ok("mean sidereal lunar motion and synodic elongation distinct",time.every(r=>r.moonMeanSiderealMotion>r.moonSunMeanElongationMotion));
 ok("zero longitude phase cannot be derived from normal alone",Math.abs(dot(n0,u))<1e-12&&Math.abs(dot(n0,v))<1e-12&&Math.abs(dot(u,v))<1e-12);
 return {scope:"Modern ideal rigid frame geometry, fixed site, obliquity 23.44°, sidereal minutes for plane motion; mean solar minutes for approximate timing error budgets; moon sidereal period 27.321661d, synodic 29.530589d, tropical 365.2422d. No model of actual ancient instrument errors, observational data or historical epoch. Pole angle is NOT universal measurement error; fixed ring experiment only. Single polar-axis rotation suffices for diurnal tracking if initial orientation calibrated, no second independent celestial rotation.",rows,time,tracked:{count,maxVectorRoundTrip,maxTrackedLatitude},checks};
}
console.log(JSON.stringify(run(),null,2));
