// IR053: GH1959 pp39–43 printed text via PDF OCR; no manuscript reading.
// Test only the hypothesis that both reported axes are ordinary ecliptic horizon/meridian intersections.
const rad=Math.PI/180,w=x=>((x%360)+360)%360,d=(x,y)=>w(x-y+180)-180;
const asc=255,mc=158,desc=75,ic=338;
function ra(l,e){return w(Math.atan2(Math.sin(l*rad)*Math.cos(e*rad),Math.cos(l*rad))/rad)}
function dec(l,e){return Math.asin(Math.sin(l*rad)*Math.sin(e*rad))}
function invRA(a,e){return w(Math.atan2(Math.sin(a*rad)/Math.cos(e*rad),Math.cos(a*rad))/rad)}
function implied(A,M,e){const H=w(ra(A,e)-ra(M,e)),de=dec(A,e);return {H,declination:de/rad,latitude:Math.atan(-Math.cos(H*rad)/Math.tan(de))/rad,eastBranch:H>0&&H<180}}
function predictedMC(A,e,phi){const H=Math.acos(-Math.tan(phi*rad)*Math.tan(dec(A,e)))/rad;return invRA(ra(A,e)-H,e)}
const eps=23.85;
const geo=[0,25.7,31.2].map(latitude=>{const pred=predictedMC(asc,eps,latitude);return {latitude,predictedMC:pred,residual:d(pred,mc)}});
const nominal=implied(asc,mc,eps);
const corners=[];for(const A of [254,256])for(const M of [157,159])for(const e of [23,25])corners.push({A,M,e,...implied(A,M,e)});
const Hmin=implied(254,159,25).H,Hmax=implied(256,157,23).H;
// Within these angle intervals RA(A) increases with A and decreases with obliquity;
// RA(M) increases with M and increases with obliquity. No wrap occurs.
const shifts=[-3.2,0,3.2].map(z=>({z,...implied(asc+z,mc+z,eps)}));
const sunAB=240+13+23/60,sunC=240+16+35/60,venusA=240+9+54/60,venusB=240+9+4/60,moon=300+3+6/60;
const lots={reported:[289,101],dayFortune:w(asc+moon-sunAB),inverse:w(asc+sunAB-moon),relativeToOppositeAnchors:[d(289,asc),d(101,desc)],lunarElongation:d(moon,sunAB)};
const check={oppositePairs:d(desc,asc)===-180&&d(ic,mc)===-180,nominalSouth:nominal.latitude<0,eastBranch:nominal.eastBranch,cornersSouth:corners.every(x=>x.latitude<0&&x.eastBranch),intervalHOver90:Hmin>90&&Hmax<180,northProxyMismatch:geo.every(x=>x.residual>0),shiftControlsSouth:shifts.every(x=>x.latitude<0),sameCopyVenusDiff:Math.abs(d(venusA,venusB)*60-50)<1e-8,solarGap:Math.abs(d(sunC,sunAB)*60-192)<1e-8,standardLotsNotExact:lots.reported.every(v=>v!==lots.dayFortune&&v!==lots.inverse)};
console.log(JSON.stringify({scope:"old edition conditional axes; no second GH137c longitude; latitude inversion only if tropical geometric axes assumed",source:{asc,mc,desc,ic,sunAB,sunC,venusA,venusB,moon},nominal,geo,roundingControl:{asc:[254,256],mc:[157,159],epsilon:[23,25],Hmin,Hmax,corners},shifts,lots,check},null,2));
if(!Object.values(check).every(Boolean))throw Error("IR053 invariant failed");
