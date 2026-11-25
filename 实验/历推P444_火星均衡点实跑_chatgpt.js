function run(){
const s=(...a)=>a.reduce((x,y,i)=>x+y/60**i,0), D=Math.PI/180, w=x=>(x%360+360)%360, z=x=>w(x+180)-180, u=x=>[Math.cos(x*D),Math.sin(x*D)], cross=(a,b)=>a[0]*b[1]-a[1]*b[0], dot=(a,b)=>a[0]*b[0]+a[1]*b[1];
const nm=s(0,31,26,36,53,51,33),na=s(0,27,41,40,19,20,58),ns=s(0,59,8,17,13,12,31);
function pos(k,a,A=0,e=6,r=39.5,eq=e){let [c,h]=u(k),rho=-eq*c+Math.sqrt(3600-eq*eq*h*h),x=e+eq+rho*c,y=rho*h,l=Math.atan2(y,x)/D,b=w(k+a),p=w(A+Math.atan2(y+r*Math.sin(b*D),x+r*Math.cos(b*D))/D);return {rho,x,y,d:Math.hypot(x,y),center:w(A+l),q:z(l-k),epic:z(p-A-l),p}}
const epoch=[79.25,79.75,79.75+1/24].map(d=>{let t=475*365+d;return {days:d,lon:w(t*nm),anom:w(t*na),epochL:w(s(184,12)-t*nm),epochA:w(s(109,42)-t*na)}})
const cases=[[s(135,39),s(171,25),s(115,30),s(242,34)],[s(137,11),s(172,46),s(115,30),s(241,36)],[s(72,47),s(109,42),s(111,25),s(212,15)]].map(([k,a,A,obs])=>{let p=pos(k,a,A);return {k,a,A,obs,...p,residualArcmin:z(p.p-obs)*60}})
const k=s(137,11),a=s(172,46),A=s(115,30),c=pos(k,a,A);
const radii=[s(241,3),s(241,36)].map(obs=>({obs,r:-cross([c.x,c.y],u(obs-A))/cross(u(k+a),u(obs-A))}));
const obs=s(212,15),A9=s(111,25),sun=s(293,54),v=u(obs-A9),b=u(sun-A9),off=[6+39.5*b[0],39.5*b[1]],d0=dot(v,off),disc=3600-dot(off,off)+d0*d0;
const inverse=[d0-Math.sqrt(disc),d0+Math.sqrt(disc)].map(dist=>{let x=dist*v[0]-39.5*b[0],y=dist*v[1]-39.5*b[1],k=w(Math.atan2(y,x-12)/D);return {dist,k,a:w(sun-A9-k),centerRadius:Math.hypot(x-6,y)}})
const t=885*365+314+9/24,ap=s(106,40)+t/36525,M=w(s(3,32)+t*nm),an=w(s(327,13)+t*na),p=pos(w(M-ap),an,ap),tableM=s(252,40,21),tableA=s(172,46,18),tableAp=s(115,32),tableGeom=pos(w(tableM-tableAp),tableA,tableAp);
let delta=0,neg=0,qmax=0,rmin=100,rmax=0,n=0;for(let k=0;k<360;k++){for(let a=0;a<360;a++){let p=pos(k,a),q=pos(k,a,0,6,39.5,0);delta=Math.max(delta,Math.abs(z(p.p-q.p)));neg=Math.max(neg,Math.abs(z(p.p-pos(k,-a).p)));qmax=Math.max(qmax,Math.abs(p.q));rmin=Math.min(rmin,p.d);rmax=Math.max(rmax,p.d);n++}}
if(Math.abs(nm+na-ns)>1e-14||Math.abs(cases[0].residualArcmin)>1||Math.abs(cases[1].residualArcmin)>2||n!==129600||Math.abs(rmin-54)>1e-9||Math.abs(rmax-66)>1e-9)throw Error("regression");
return {nm,na,ns,sumError:nm+na-ns,synodic:360/na,epoch,cases,radii,inverse,appendix:{t,ap,M,an,...p,tableGeom,tableReconstruction:s(244,18)-s(2,43),residualArcmin:z(tableGeom.p-s(241,35))*60},grid:{n,delta,neg,qmax,rmin,rmax}}
}
console.log(JSON.stringify(run(),null,2));
