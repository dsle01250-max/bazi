function run(data){
const R=3438,V=731+27/60,eps=24*Math.PI/180,rad=Math.PI/180;
const rows=data.rows.filter(r=>r.L===2100).map(r=>{const s=r.j/R,ind=V*s/15,cn=r.q[1],unit=s*V*R/51566,theta=Math.atan2(Math.cos(eps)*Math.sin(-r.x/60*rad),Math.cos(-r.x/60*rad)),phi=35*rad,geom=Math.sin(phi)*Math.cos(eps)-Math.cos(phi)*Math.sin(eps)*Math.sin(theta),exact=V*geom/15;return {M:r.M,x:r.x,s,cn,ind,unit,exact,scaleError:unit-ind,speedError:cn-unit,geomError:ind-exact,totalError:cn-exact}});
const stat=k=>({max:Math.max(...rows.map(r=>Math.abs(r[k]))),rms:Math.sqrt(rows.reduce((s,r)=>s+r[k]**2,0)/rows.length)});
const rate=[198,232,290,351,260,358],rise=rate.flatMap(D=>[0,.25,.5,.75,.999].map(f=>({D,f,raw:30*f,raw3000:3000*f,centideg:3000*f/100})));
const checks=[rows.length===117,rows.every(r=>Math.abs(r.totalError-r.scaleError-r.speedError-r.geomError)<1e-10),stat("scaleError").max<.01,stat("speedError").max>1,stat("geomError").max>1,rise.every(r=>Math.abs(r.raw-r.centideg)<1e-10),rise.filter(r=>r.raw3000>=30).length===24,rate.reduce((s,r)=>s+r,0)===1689];return {rows,stats:Object.fromEntries(["scaleError","speedError","geomError","totalError"].map(k=>[k,stat(k)])),rise,rateSum:rate.reduce((s,r)=>s+r,0),checks,passed:checks.filter(Boolean).length};
}
import {readFileSync} from 'node:fs';
const data=JSON.parse(readFileSync(new URL('../原始证据/GZ1124_九执日间量双正弦及地域单位竞争实际输出_chatgpt.json',import.meta.url),'utf8'));const out=run(data);if(out.passed!==8)throw Error("assertions");console.log(JSON.stringify({...out,sourceBlob:"e65e115309d17a9c0e8b62f05f90d0f730f4de87"},null,2));
