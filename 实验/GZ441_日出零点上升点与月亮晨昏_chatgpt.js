// GZ441: ideal spherical geometry and phase model. Run with Node; no ephemeris or real historical observation implied.
function run(){
const R=n=>Array.from({length:n},(_,i)=>i),D=Math.PI/180,mod=(x,n=360)=>(x%n+n)%n,err=(a,b,n=360)=>mod(a-b+n/2,n)-n/2,rad=x=>x*D,deg=x=>x/D,eps=rad(23.4393),br="子丑寅卯辰巳午未申酉戌亥",round=x=>+x.toFixed(6);
const equ=l=>{let L=rad(l);return [mod(deg(Math.atan2(Math.sin(L)*Math.cos(eps),Math.cos(L)))),Math.asin(Math.sin(eps)*Math.sin(L))]};
const arc=(p,d)=>deg(Math.acos(-Math.tan(rad(p))*Math.tan(d)));
const asc=(p,theta)=>{let t=rad(theta),k=Math.sin(t)*Math.cos(eps)+Math.tan(rad(p))*Math.sin(eps),l=Math.atan2(-Math.cos(t),k);let deriv=-Math.sin(t)*Math.cos(l)+Math.cos(t)*Math.cos(eps)*Math.sin(l);if(deriv<0)l+=Math.PI;return mod(deg(l))};
const hbin=t=>Math.floor(mod(t+1+1e-9,24)/2),pal=l=>mod(10-Math.floor(mod(l+1e-9)/30),12);
const metric=(xs,field)=>({mae:round(xs.reduce((a,x)=>a+Math.abs(x[field]),0)/xs.length),max:round(Math.max(...xs.map(x=>Math.abs(x[field])))),same:xs.filter(x=>x[field.replace("Err","Same")]).length,n:xs.length});
let rows=[],summ=[];
for(const phi of [0,20,40,55])for(const sun of [0,90,180,270]){
const [ra,dec]=equ(sun),rise=12-arc(phi,dec)/15,set=24-rise,anchor=sun===90?4:sun===270?8:6;
const xs=R(24).map(t=>{let a=asc(phi,ra+15*(t-12)),fixed=mod(sun+15*(t-6)),season=mod(sun+15*(t-anchor)),exact=mod(sun+15*(t-rise));return {phi,sun,t,a:round(a),fixed:round(fixed),season:round(season),exact:round(exact),fixedErr:round(err(fixed,a)),seasonErr:round(err(season,a)),exactErr:round(err(exact,a)),fixedSame:pal(fixed)===pal(a),seasonSame:pal(season)===pal(a),exactSame:pal(exact)===pal(a)}});
rows.push(...xs);summ.push({phi,sun,rise:round(rise),set:round(set),riseBranch:br[hbin(rise)],anchor,anchorError:round(anchor-rise),zeroError:round(err(asc(phi,ra+15*(rise-12)),sun)),fixed:metric(xs,"fixedErr"),season:metric(xs,"seasonErr"),exact:metric(xs,"exactErr")})
}
const moonTable=[9,9,9,10,10,11,11,11,0,0,1,1,1,2,2,3,3,3,4,4,5,5,5,6,6,7,7,7,8,8];let moon=[];
for(const phi of [0,20,40,55])for(const sun of [0,90,180,270]){
const [ra]=equ(sun);const xs=R(30).map(i=>{const L=mod(sun+i*360/29.53059),[r,d]=equ(L),h=arc(phi,d),rise=mod(12+(r-ra-h)/15,24),set=mod(12+(r-ra+h)/15,24);return {day:i+1,rise:round(rise),set:round(set),table:br[moonTable[i]],riseMatch:hbin(rise)===moonTable[i],setMatch:hbin(set)===moonTable[i],riseBinErr:Math.abs(err(hbin(rise),moonTable[i],12)),setBinErr:Math.abs(err(hbin(set),moonTable[i],12))}});
moon.push({phi,sun,riseMatch:xs.filter(x=>x.riseMatch).length,setMatch:xs.filter(x=>x.setMatch).length,riseBinMAE:round(xs.reduce((a,x)=>a+x.riseBinErr,0)/30),setBinMAE:round(xs.reduce((a,x)=>a+x.setBinErr,0)/30),xs});
}
let palace=[];for(let m=1;m<=12;m++)for(let h=0;h<12;h++){let g=mod(-m,12),bazi=mod(g+3-h,12),exampleVariant=mod(bazi+1,12),zm=mod(m+1-h,12),zs=mod(m+1+h,12);palace.push({m,h,bazi,exampleVariant,zm,zs,bodyReflect:mod(4-zs,12)===bazi,lifeReflect:mod(4-zm,12)===bazi,bodyReflectVariant:mod(5-zs,12)===exampleVariant})}
const ideal=R(30).map(i=>mod(9+Math.floor(2*i/5),12));
const dayLengthLat=deg(Math.atan(-Math.cos(rad(108))/Math.tan(eps)));
let out={summ,all:{fixed:metric(rows,"fixedErr"),season:metric(rows,"seasonErr"),exact:metric(rows,"exactErr"),seasonZeroCloser:summ.filter(x=>Math.abs(x.anchor-x.rise)<Math.abs(6-x.rise)).length,seasonZeroWorse:summ.filter(x=>Math.abs(x.anchor-x.rise)>Math.abs(6-x.rise)).length,seasonRiseBin:summ.filter(x=>hbin(x.anchor)===hbin(x.rise)).length},moon:moon.map(({xs,...a})=>a),moonTotal:{rise:moon.reduce((a,x)=>a+x.riseMatch,0),set:moon.reduce((a,x)=>a+x.setMatch,0),n:480,ideal:ideal.filter((v,i)=>v===moonTable[i]).length,idealTable:ideal.map(i=>br[i])},dayLengthLat:round(dayLengthLat),palace:{n:palace.length,bodyReflect:palace.filter(x=>x.bodyReflect).length,lifeReflect:palace.filter(x=>x.lifeReflect).length,bodyReflectVariant:palace.filter(x=>x.bodyReflectVariant).length,example:palace.find(x=>x.m===3&&x.h===10)},rows,moonDetails:moon,palaceDetails:palace};
if(out.all.seasonZeroCloser!==4||out.all.seasonZeroWorse!==4||!summ.every(x=>x.zeroError===0)||out.moonTotal.ideal!==30||out.moonTotal.rise!==0||out.palace.bodyReflect!==144||out.palace.lifeReflect!==24||out.palace.bodyReflectVariant!==144)throw Error("regression");
return out;
}
console.log(JSON.stringify(run(),null,2));
