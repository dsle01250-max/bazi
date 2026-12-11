import {readFileSync} from 'node:fs';
function run(a,b){
const mod=(x,n)=>(x%n+n)%n, rad=Math.PI/180, signs=['羊','牛','婬','蟹','狮','女','秤','蝎','弓','摩','瓶','鱼'];
const ring=(N)=>a.ring[mod(N-a.anchor.jdn,28)];
const pal=h=>b.pal.filter(([p,ss])=>ss.some(([s])=>s===h)).map(([p])=>p);
const dayCases=[{id:'P4071',N:2061016,observed:'蝎'},{id:'Tenei',N:2127596,observed:'蝎'},{id:'Bunei',N:2184413,observed:null}].map(r=>({...r,days:[-1,0,1].map(d=>{const h=ring(r.N+d),p=pal(h);return {d,h,p,compatible:r.observed===null?null:p.includes(r.observed)}})}));
function asc(N,h,lat,lon){ // local mean solar time h; approximate GMST and mean obliquity, no nutation/deltaT.
const jd=N-.5+(h-lon/15)/24,T=(jd-2451545)/36525;
const theta=mod(280.46061837+360.98564736629*(jd-2451545)+.000387933*T*T-T*T*T/38710000+lon,360)*rad;
const eps=(23.439291111-.013004167*T-.000000164*T*T+.000000504*T*T*T)*rad;
const phi=lat*rad,lam0=Math.atan2(-Math.cos(theta),Math.sin(theta)*Math.cos(eps)+Math.tan(phi)*Math.sin(eps));
const altDerivative=l=>Math.cos(phi)*(-Math.sin(theta)*Math.cos(l)+Math.cos(theta)*Math.sin(l)*Math.cos(eps));
const l=altDerivative(lam0)>0?lam0:lam0+Math.PI;const lambda=mod(l/rad,360);
const altitude=Math.asin(Math.sin(phi)*Math.sin(l)*Math.sin(eps)+Math.cos(phi)*(Math.cos(theta)*Math.cos(l)+Math.sin(theta)*Math.sin(l)*Math.cos(eps)))/rad;
return {jd,lambda,sign:signs[Math.floor(lambda/30)],altitude,ascending:altDerivative(l)>0};
}
const geo=[];for(const d of [-1,0,1])for(const lat of [30,35,40])for(const lon of [130,135.75,145])for(let k=0;k<=8;k++){const h=1+k/4;geo.push({d,lat,lon,h,...asc(2127596+d,h,lat,lon)})}
const center=asc(2127596,2,35,135.75), groups={};for(const r of geo)groups[r.sign]=(groups[r.sign]||0)+1;
const byDay=[-1,0,1].map(d=>({d,n:geo.filter(r=>r.d===d).length,scorpio:geo.filter(r=>r.d===d&&r.sign==='蝎').length,signs:[...new Set(geo.filter(r=>r.d===d).map(r=>r.sign))]}));
const checks=[dayCases[0].days[1].h==='房',dayCases[0].days[1].compatible===true,dayCases[1].days[1].h==='轸',dayCases[1].days.every(r=>!r.compatible),geo.length===243,geo.every(r=>Math.abs(r.altitude)<1e-9&&r.ascending),center.sign==='蝎'];
if(checks.some(x=>!x))throw Error(JSON.stringify({checks,center,groups,dayCases}));return {dayCases,center,groups,byDay,geo,assertions:checks.length};
}
const a=JSON.parse(readFileSync("原始证据/GZ1162_七元日宿独立历日锚与P4071双积日职责负控输入_chatgpt.json",'utf8')),b=JSON.parse(readFileSync("原始证据/GZ1024_敦煌P4071整宿取宫与宿曜宫足末端选择及角色留出实际输出_chatgpt.json",'utf8'));console.log(JSON.stringify(run(a,b),null,2));
