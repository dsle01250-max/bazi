// IR028: conditional transformation of published historical coordinates.
const R=Math.PI/180, eps=23+31/60+30/3600;
function eq(l,b){l*=R;b*=R;const e=eps*R;return [Math.atan2(Math.cos(b)*Math.sin(l)*Math.cos(e)-Math.sin(b)*Math.sin(e),Math.cos(b)*Math.cos(l))/R,Math.asin(Math.sin(b)*Math.cos(e)+Math.cos(b)*Math.sin(l)*Math.sin(e))/R]}
function gap(p,s){return eq(...p)[0]-eq(...s)[0]}
function row(n){const p=[144+39/n,50/n],s=[144+47/n,27/n];const a=eq(...p),b=eq(...s);const zero=gap([p[0],0],[s[0],0]);const same=gap([p[0],s[1]],s);const req=Math.atan((Math.sin(p[0]*R)*Math.cos(eps*R)-Math.tan(b[0]*R)*Math.cos(p[0]*R))/Math.sin(eps*R))/R;
const corners=[];for(const x of [-.5,.5])for(const y of [-.5,.5])for(const z of [-.5,.5])for(const w of [-.5,.5])corners.push(gap([p[0]+x/n,p[1]+y/n],[s[0]+z/n,s[1]+w/n])*60);
const d=2*Math.asin(Math.sqrt(Math.sin((p[1]-s[1])*R/2)**2+Math.cos(p[1]*R)*Math.cos(s[1]*R)*Math.sin((p[0]-s[0])*R/2)**2))/R;
return {n,p,s,eqP:a,eqS:b,longitudeDiffArcmin:(p[0]-s[0])*60,raDiffArcmin:(a[0]-b[0])*60,decDiffArcmin:(a[1]-b[1])*60,zeroLatRaDiffArcmin:zero*60,equalLatRaDiffArcmin:same*60,requiredPlanetLat:req,latResidualArcmin:(p[1]-req)*60,roundingCornerRangeArcmin:[Math.min(...corners),Math.max(...corners)],sphericalDistanceArcmin:d*60,compensation:1-Math.abs((a[0]-b[0])/zero)}}
const rows=[row(100),row(60)];
const follow={old:2-(3+1/5),new:6+1/6-4,reported:"east"};
const checks=[];function ck(k,v){checks.push({k,v});if(!v)throw Error(k)}
ck("both full coordinate residual < 1 arcminute",rows.every(x=>Math.abs(x.raDiffArcmin)<1));
ck("zero latitude residual > 4 arcminutes",rows.every(x=>Math.abs(x.zeroLatRaDiffArcmin)>4));
ck("equal latitude residual > 4 arcminutes",rows.every(x=>Math.abs(x.equalLatRaDiffArcmin)>4));
ck("both rounding ranges include zero",rows.every(x=>x.roundingCornerRangeArcmin[0]<0&&x.roundingCornerRangeArcmin[1]>0));
ck("nonzero spherical separation",rows.every(x=>x.sphericalDistanceArcmin>10));
ck("inverse root closes",rows.every(x=>Math.abs(gap([x.p[0],x.requiredPlanetLat],x.s))<1e-9));
ck("old versus new directional prediction",follow.old<0&&follow.new>0);
const result={eps,rows,follow,checks,scope:"published coordinates conditional; no native planet production; no modern epoch/date conversion"};

console.log(JSON.stringify(result,null,2));
