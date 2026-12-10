import {readFileSync} from 'node:fs';
function audit(x){
const a=x.rows[1],sun=a.data[0],rad=Math.PI/180,wrap=v=>((v+180)%360+360)%360-180;
const H=(p,d)=>Math.acos(-Math.tan(p*rad)*Math.tan(d*rad))/rad;
const rows=[0,23.18,34.3,45].map(phi=>({phi,planets:a.data.slice(2).map((p,i)=>{
const east=p[4]<0,sgn=east?-1:1;
const q=wrap(p[2]-sun[2]+sgn*(H(phi,p[3])-H(phi,sun[3])));
const lim=i===3?(p[7]<0?8:10):i===4?(p[7]<0?12:14):[11,17,15][i];
return{name:x.names[i+2],lon:p[4],ra:p[5],arc:p[6],speed:p[7],side:east?"east":"west",timeDegree:Math.abs(q),minutes:Math.abs(q)*4,limit:lim,proxy:Math.abs(q)>lim};})}));
const sat=rows.map(r=>r.planets[2]),mer=rows.map(r=>r.planets[4]),ven=rows.map(r=>r.planets[3]);
const checks={fixedUT:a.ut===1963954.1973888888,samePositions:rows.every(r=>r.planets.every((p,i)=>p.lon===a.data[i+2][4]&&p.ra===a.data[i+2][5])),equatorRA:rows[0].planets.every(p=>Math.abs(p.timeDegree-Math.abs(p.ra))<1e-9),finite:rows.every(r=>r.planets.every(p=>Number.isFinite(p.timeDegree))),saturnFlip:sat[0].proxy&&!sat[1].proxy&&!sat[2].proxy&&!sat[3].proxy,saturnMonotone:sat.every((p,i)=>i===0||p.timeDegree<sat[i-1].timeDegree),mercuryAllBelow:mer.every(p=>!p.proxy&&p.limit===14),venusAllAbove:ven.every(p=>p.proxy&&p.limit===10),differentCoordinate:sat[0].timeDegree>15&&Math.abs(sat[0].lon)<15};
if(!Object.values(checks).every(Boolean))throw Error(JSON.stringify(checks));
return{scope:"fixed midnight geocentric modern snapshot; spherical geometric horizon with frozen positions, no daily sunrise/sunset recomputation, no refraction/extinction, not native Indian or Chinese ephemeris or visibility",ut:a.ut,rows,checks};
}
const path=process.argv[2]||"原始证据/GZ1192_665同日Moshier外验及戊寅麟德木星反证_现代实际输出_chatgpt.json";
console.log(JSON.stringify({source:path,sourceBlob:"e2fd215a3a84cc1c7528554e550453c6d379bc17",...audit(JSON.parse(readFileSync(path,'utf8')))},null,2));
