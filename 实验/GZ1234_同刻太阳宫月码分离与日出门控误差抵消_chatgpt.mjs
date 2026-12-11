function run(input){
 const mod=(x,n=12)=>(x%n+n)%n, br="子丑寅卯辰巳午未申酉戌亥".split(""), rad=Math.PI/180, eps=23.4392911*rad;
 const month=(l,start)=>1+Math.floor(mod(l-start,360)/30), sunBranch=l=>mod(10-Math.floor(mod(l,360)/30)), approx=m=>mod(1-m), R=(j,h,r=3)=>mod(j+r-h);
 const hourLabel=t=>mod(Math.floor((t+1)/2));
 const rows=input.map(s=>{const J=sunBranch(s.sun), mj=month(s.sun,315), mc=month(s.sun,330), ma=month(s.sun,300),h=s.h;
 const [hh,mm]=s.local.split("T")[1].split("+")[0].split(":").map(Number);const standard=hh+mm/60,wall=standard+1,hwall=hourLabel(wall);
 const anchors={lunar:approx(6),jie:approx(mj),zhong330:approx(mc),palace300:approx(ma),solar:J};
 return {...s,J,mj,mc,ma,standard,wall,hwall,anchors,outputs:Object.fromEntries(Object.entries(anchors).map(([k,j])=>[k,{index:R(j,h),branch:br[R(j,h)],deltaFromSun:mod(j-J)}])),dstClockOnly:{index:R(J,hwall),branch:br[R(J,hwall)],delta:mod(R(J,hwall)-R(J,h))}};
 });
 const s=rows.find(x=>x.utc==="1987-08-09T00:30Z");
 const delta=Math.asin(Math.sin(eps)*Math.sin(s.sun*rad));
 const critical=Math.atan(-Math.cos(105*rad)/Math.tan(delta))/rad;
 const geog=[-55,0,40,55].map(lat=>{const H0=Math.acos(-Math.tan(lat*rad)*Math.tan(delta)),rise=12-H0/rad/15,r=hourLabel(rise),A=s.anchors.lunar,J=s.J,h=s.h,proxy=R(A,h),solar=R(J,h,r);return {lat,declination:delta/rad,rise,r,rBranch:br[r],proxy,solar,proxyBranch:br[proxy],solarBranch:br[solar],error:mod(proxy-solar),monthError:mod(A-J),riseError:mod(3-r),cancels:proxy===solar}});
 const identity=Array.from({length:360},(_,i)=>i).every(l=>approx(month(l,300))===sunBranch(l)&&mod(month(l,300)-month(l,330))===1);
 const priorNative={source:"P372 / GZ821 frozen reported calculations, not rerun",sourceSun:"斗19",reportedLife:"张1",shoushiHalfPoint:{equatorial:"井23.97125",ecliptic:"井23.57125"},halfResidualAncient:{equatorial:32.12875,ecliptic:29.87875},trueDegreeRuler:"BLOCKED_NATIVE_INPUT"};
 const checks={sourceThree:rows.length===3,sourceSector:rows.every(x=>Math.floor(x.sun/30)===x.sector),proxyIdentity:identity,termBoundary:rows.find(x=>x.utc.endsWith("01:15Z")).mj===6&&rows.find(x=>x.utc.endsWith("01:45Z")).mj===7,bothSameSolar:rows.every(x=>x.J===6&&x.ma===7&&x.mc===6),sourceHour:rows.every(x=>hourLabel(x.standard)===x.h),dstOneCase:rows.filter(x=>x.hwall!==x.h).length===1,nearFullMoonNoNewEphemeris:s.moon-s.sun>174&&s.moon-s.sun<175,dynamicRise:geog.map(x=>x.r).join(",")==="4,3,3,2",cancellation:geog[0].cancels&&geog[0].monthError===1&&geog[0].riseError===11,othersDifferent:geog.slice(1).every(x=>!x.cancels),critical:critical>40&&critical<55};
 if(!Object.values(checks).every(Boolean))throw Error(JSON.stringify(checks));
 return {scope:"P287 frozen modern equal tropical sector convention; 315/330/300 labels are distinct adapters. Clock-only DST sensitivity not physical local solar time; latitude experiment freezes solar longitude and reference h label, geometric horizon center at local apparent solar time, no refraction, no actual natal chart or real historical ascendant. Source Ming degree example already tested by P372/GZ821; no rerun or invented ruler.",rows,criticalLat:critical,geog,priorNative,checks};
}
const input=[{"utc":"1987-08-09T00:30Z","local":"1987-08-09T08:30+08","sun":135.918678,"moon":310.098455,"sector":4,"h":4,"source":"E1_MOSEPH"},{"utc":"1987-08-08T01:15Z","local":"1987-08-08T09:15+08","sun":134.990537,"moon":295.326959,"sector":4,"h":5,"source":"E1_MOSEPH"},{"utc":"1987-08-08T01:45Z","local":"1987-08-08T09:45+08","sun":135.010495,"moon":295.644089,"sector":4,"h":5,"source":"E1_MOSEPH"}];
console.log(JSON.stringify(run(input),null,2));
