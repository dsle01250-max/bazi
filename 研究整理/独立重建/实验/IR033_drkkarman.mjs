import {readFileSync} from 'node:fs';
const prior=JSON.parse(readFileSync("研究整理/独立重建/原始结果/IR028_regulus_latitude.json","utf8"));
const r=Math.PI/180,D=1/r,eps=23.525;
const wrap=x=>(x%360+360)%360, diff=(x,y)=>wrap(x-y+180)-180;
const sin=x=>Math.sin(x*r),cos=x=>Math.cos(x*r),asin=x=>Math.asin(x)*D,atan2=(y,x)=>Math.atan2(y,x)*D;
const dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0),cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
const norm=a=>Math.hypot(...a);
const X=[1,0,0],Y=[0,cos(eps),sin(eps)];
function vector(l,b){return [cos(b)*cos(l),cos(b)*sin(l)*cos(eps)-sin(b)*sin(eps),cos(b)*sin(l)*sin(eps)+sin(b)*cos(eps)]}
function ra(v){return wrap(atan2(v[1],v[0]))}
function project(l,b,phi,theta){const p=vector(l,b),N=[-sin(phi)*cos(theta),-sin(phi)*sin(theta),cos(phi)],n=cross(N,p);const c=dot(n,X),d=dot(n,Y);if(Math.hypot(c,d)<1e-10)throw Error("degenerate projection");let L=wrap(atan2(-c,d));if(Math.abs(diff(L,l))>90)L=wrap(L+180);return {L,planeResidual:Math.abs(dot(n,vector(L,0)))/norm(n)}}
function approx(l,b,phi,theta){const v=vector(l,0),H=diff(theta,ra(v)),dec=asin(v[2]);const x=-Math.tan(phi*r)*Math.tan(dec*r);if(Math.abs(x)>=1)throw Error("circumpolar");const H0=Math.acos(x)*D;if(Math.abs(H)>H0)throw Error("outside above-horizon contract");const ay=-b*asin(sin(eps)*cos(l))/60,ak=b*Math.tan(phi*r)*H/H0;return {H,H0,ay,ak,L:wrap(l+ay+ak)}}
const row=(tag,p,s,phi,theta)=>{const a=project(...p,phi,theta),b=project(...s,phi,theta),ap=approx(...p,phi,theta),bp=approx(...s,phi,theta);return {tag,phi,theta,p,s,raGap:60*diff(ra(vector(...p)),ra(vector(...s))),eclGap:60*diff(p[0],s[0]),exactGap:60*diff(a.L,b.L),nativeGap:60*diff(ap.L,bp.L),ayanaOnlyGap:60*diff(p[0]+ap.ay,s[0]+bp.ay),exactP:a,exactS:b,approxP:ap,approxS:bp}}
const p=prior.rows[0].p,s=prior.rows[0].s,center=(prior.rows[0].eqP[0]+prior.rows[0].eqS[0])/2;
const rows=[row("equator",p,s,0,center-45),...[-45,0,45].map(H=>row("IR028 latitude40 H="+H,p,s,40,center+H)),row("zero latitude control",[144.39,0],[144.47,0],40,center-45),row("synthetic same longitude",[0,1],[0,-1],40,60),row("synthetic same longitude opposite hour",[0,1],[0,-1],40,300)];
const checks={
 plane:rows.every(x=>x.exactP.planeResidual<1e-12&&x.exactS.planeResidual<1e-12),
 zeroLatitude:Math.abs(rows[4].exactGap-rows[4].eclGap)<1e-9&&Math.abs(rows[4].nativeGap-rows[4].eclGap)<1e-9,
 equatorAksha:rows[0].approxP.ak===0&&rows[0].approxS.ak===0,
 equatorSameRAProjection:Math.abs(rows[0].exactGap)<0.2,
 historicalLocalReversal:rows[1].exactGap<0&&rows[3].exactGap>0,
 approximateLocalReversal:rows[1].nativeGap<0&&rows[3].nativeGap>0,
 sameLongitudeNotLocal:Math.abs(rows[5].exactGap)>1&&Math.abs(rows[6].exactGap)>1,
 nativeNotExact:rows.some(x=>Math.abs(x.nativeGap-x.exactGap)>1)
};if(!Object.values(checks).every(Boolean))throw Error(JSON.stringify({checks,rows}));const result={scope:"IR028 archived inputs conditional, artificial sidereal angles and latitudes; no historical same-time conversion; verse VII.7-10 endpoint with modern declination and half-day producers",eps,rows,checks};
console.log(JSON.stringify(result,null,2));
