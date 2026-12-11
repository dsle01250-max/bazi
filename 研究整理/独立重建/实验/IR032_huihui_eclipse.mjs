// IR032: 1447 solar eclipse endpoint, conditional on published Qizheng tuibu worked inputs.
// All angle quantities arcseconds, time quantities seconds, ratio dimensionless.
const a=(d,m=0,s=0)=>3600*d+60*m+s;
const t=(h,m=0,s=0)=>3600*h+60*m+s;
const mix=(x,y,f)=>x+(y-x)*f;
const inputs={sun:[a(175,21,47),a(176,20,41)],moon:[a(173,13,21),a(185,51,52)],equation:[t(0,22,15),t(0,22,36)],table:{p5:[[a(0,31,9),a(0,38,21),t(0,67)],[a(0,30,15),a(0,40,28),t(0,66)]],p6:[[a(0,28,4),a(0,40,30),t(0,60)],[a(0,30,5),a(0,41,28),t(0,64)]]},anomaly:a(66,47),anomalyRate:a(13,4,54),node:a(6,41),nodeRate:191,latRow:a(0,57,39),latDiff:a(0,5,11),sunAnomaly:a(84,55,49)+15/60,sunMeanRate:a(0,59,8),weight:[210,240],sunDiameter:[2004,2012],moonDiameter:[1928,1941]};
const pub={time:[t(16,47,25),t(17,50,22),t(18,53,19)],magnitude:0.625,old:[t(16,50,27),t(17,53,10),t(18,55,53)],oldMagnitude:0.621};
function run(round,weightOn=true){const q=round?Math.round:x=>x;const i=inputs,rel=i.moon[1]-i.moon[0]-(i.sun[1]-i.sun[0]),dt=q((i.sun[0]-i.moon[0])*86400/rel),sun=i.sun[0]+q(dt*(i.sun[1]-i.sun[0])/86400),eq=q(mix(...i.equation,(sun-a(175))/3600)),syzygy=t(12)+dt+eq,f=(syzygy-t(16))/3600,g=(sun-a(150))/a(30);
const p5=i.table.p5[0].map((x,k)=>q(mix(x,i.table.p5[1][k],f))),p6=i.table.p6[0].map((x,k)=>q(mix(x,i.table.p6[1][k],f))),p=p5.map((x,k)=>q(mix(x,p6[k],g)));
const anomaly=i.anomaly+q(i.anomalyRate*dt/86400),weight=q(mix(...i.weight,(anomaly-a(66))/a(6))),ew=p[0]+(weightOn?q(p[0]*weight/3600):0),ns=p[1]+(weightOn?q(p[1]*weight/3600):0),max=syzygy+p[2],node=i.node-q(i.nodeRate*dt/86400),arg=sun+ew-node,lat=i.latRow-q(i.latDiff*(arg-a(169))/3600),b=lat-ns,sa=i.sunAnomaly+q(i.sunMeanRate*dt/86400),ds=q(mix(...i.sunDiameter,(sa-a(84))/a(6))),dm=q(mix(...i.moonDiameter,(anomaly-a(66))/a(6))),r=(ds+dm)/2,mag=(r-Math.abs(b))/ds,half=q(Math.sqrt(r*r-b*b)*86400/rel);return {round,weightOn,rel,dt,sun,eq,syzygy,f,g,p5,p6,p,anomaly,weight,ew,ns,max,node,arg,lat,b,sa,ds,dm,r,mag,half,times:[max-half,max,max+half]};}
const rows=[run(false),run(true),run(true,false)];
const r=rows[1],z=rows[2];
const decomp=(times)=>({center:times[1],half:(times[2]-times[0])/2,symmetry:times[1]-(times[0]+times[2])/2});
const native=decomp(pub.old),recon=decomp(pub.time);
const checks={timeInterpolation:Math.abs(r.p[2]-3815)<=1,positionInterpolation:Math.abs(r.p[0]-1785)<=1&&Math.abs(r.p[1]-2464)<=1,weightedTimeInvariant:r.max===z.max,weightChangesMagnitude:Math.abs(r.mag-z.mag)>.03,threeContacts:r.times.every((v,k)=>Math.abs(v-pub.time[k])<5),magnitude:Math.abs(r.mag-pub.magnitude)<.002,nativeNotSame:r.times.every((v,k)=>Math.abs(v-pub.old[k])>100),nativeCenterShift:native.center-recon.center===168};
if(!Object.values(checks).every(Boolean))throw Error(JSON.stringify({checks,rows}));
const result={inputs,pub,rows,decomp:{native,recon,centerShift:native.center-recon.center,halfShift:native.half-recon.half},checks,scope:"conditional published Qizheng tuibu table interpolation, not Oepyeon original full-chain; nearest-second rounding diagnostic"};

console.log(JSON.stringify(result,null,2));
