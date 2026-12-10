import {readFileSync} from 'node:fs';
function calculate(raw,ledger,lat,oa){
const rad=x=>x*Math.PI/180,deg=x=>x*180/Math.PI,mod=x=>(x%360+360)%360,phi=36,eps=23+35/60;
const eq=(l,b=0)=>{let L=rad(l),B=rad(b),E=rad(eps);return [mod(deg(Math.atan2(Math.sin(L)*Math.cos(E)-Math.tan(B)*Math.sin(E),Math.cos(L)))),deg(Math.asin(Math.sin(B)*Math.cos(E)+Math.cos(B)*Math.sin(E)*Math.sin(L)))]};
const H=d=>deg(Math.acos(-Math.tan(rad(phi))*Math.tan(rad(d))));
const horizon=(l,b,s)=>{let [a,d]=eq(l,b);return a+s*H(d)};
const alt=(l,lst)=>{let [a,d]=eq(l);return deg(Math.asin(Math.sin(rad(phi))*Math.sin(rad(d))+Math.cos(rad(phi))*Math.cos(rad(d))*Math.cos(rad(lst-a))))};
const dep=(l,D,s,b=0)=>-alt(l-s*D,horizon(l,b,s));
const O=l=>{let k=Math.floor(l/360),x=mod(l),i=Math.floor(x),u=x-i;return (k*21600+(i?oa[i-1].o:0)*(1-u)+oa[i].o*u)/60};
const T=(l,D,s)=>Math.abs(O(l+(s===1?180:0))-O(l-s*D+(s===1?180:0)));
const parse=s=>{let m=s.match(/^(\d+)°\s*(\d+)′$/);return +m[1]*60+ +m[2]};
const cor=Object.fromEntries(ledger.filter(x=>x[3]==="noted").map(x=>[x[0],parse(x[2])]));
const mars=raw.filter(x=>x[4].startsWith("mars")).map(x=>({l:(+x[2]-1)*30,col:x[4],sign:x[3],printed:+x[5]*60+ +x[6],corrected:cor[`p. 142 ${x[4]} ${x[3]}`]??(+x[5]*60+ +x[6])}));
function rms(x){return Math.sqrt(x.reduce((a,b)=>a+b*b,0)/x.length)}
function stat(x){return {n:x.length,rms:rms(x),mae:x.reduce((a,b)=>a+Math.abs(b),0)/x.length,max:Math.max(...x.map(Math.abs))}}
const detail=mars.flatMap(e=>["printed","corrected"].map(v=>{let s=e.col==="mars_app"?-1:1,D=e[v]/60,z=dep(e.l,D,s),theta=deg(Math.asin(Math.sin(rad(z))/Math.sin(rad(D)))),t=T(e.l,D,s);return {...e,v,s,D,z,theta,t,exact145:deg(Math.asin(Math.sin(rad(14.5))/Math.sin(rad(theta)))),linear145:14.5/Math.sin(rad(theta)),exact115:deg(Math.asin(Math.sin(rad(11.5))/Math.sin(rad(theta))))}}));
const scores=["printed","corrected"].map(v=>{let d=detail.filter(x=>x.v===v);return {v,vertical145:stat(d.map(x=>x.z-14.5)),time145:stat(d.map(x=>x.t-14.5)),vertical115:stat(d.map(x=>x.z-11.5)),exact145:stat(d.map(x=>60*(x.exact145-x.D))),linear145:stat(d.map(x=>60*(x.linear145-x.D))),exact115:stat(d.map(x=>60*(x.exact115-x.D)))}});
const latitude=lat.filter(x=>x[1]==="141").map(x=>({n:+x[3],col:x[5],arcmin:+x[6]*60+ +x[7]}));
const latSummary=[...new Set(latitude.map(x=>x.col))].map(col=>{let d=latitude.filter(x=>x.col===col);return {col,n:d.length,min:Math.min(...d.map(x=>x.arcmin)),max:Math.max(...d.map(x=>x.arcmin)),samples:d.filter(x=>[6,18,90,138,180].includes(x.n))}});
const checks={mars24:mars.length===24,dual48:detail.length===48,oa360:oa.length===360,lat150:latitude.length===150,allFinite:detail.every(x=>Number.isFinite(x.exact145)),verticalBeatsTime:scores.every(x=>x.vertical145.rms<x.time145.rms),verticalBeats115:scores.every(x=>x.vertical145.rms<x.vertical115.rms),linearBeatsExact:scores.every(x=>x.linear145.rms<x.exact145.rms),oppositeGeometry:detail.every(x=>Math.abs(dep(x.l+180,x.D,-x.s)-x.z)<1e-10)};
if(!Object.values(checks).every(Boolean))throw Error(JSON.stringify(checks));return {mars,detail,scores,latitude,latSummary,checks};
}
const i=JSON.parse(readFileSync(new URL("../原始证据/GZ1176_火星见伏双弧正控与金水纬度分层输入_chatgpt.json",import.meta.url),'utf8'));
console.log(JSON.stringify(calculate(i.raw,i.ledger,i.lat,i.oa),null,2));
