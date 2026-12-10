import {readFileSync} from 'node:fs';
function calc(raw,ledger,oa){
const mod=x=>(x%360+360)%360;const parse=s=>{const m=s.match(/^(\d+)°\s*(\d+)′$/);if(!m)throw Error(s);return +m[1]*60+ +m[2]};const corrections=Object.fromEntries(ledger.filter(x=>x[3]==="noted").map(x=>[x[0],parse(x[2])]));const entries=raw.filter(x=>x[1]==="143").map(x=>({l:(+x[2]-1)*30,sign:x[3],col:x[4],printed:+x[5]*60+ +x[6],corrected:corrections[`p. 143 ${x[4]} ${x[3]}`]??(+x[5]*60+ +x[6])})); 
function O(l){let k=Math.floor(l/360),x=mod(l),i=Math.floor(x),u=x-i;return (k*21600+(i?oa[i-1].o:0)*(1-u)+oa[i].o*u)/60}
function F(l,side){return O(l+(side===1?180:0))}
function T(p,s,h){return Math.abs(F(p,h)-F(s,h))}
function stats(xs){return {n:xs.length,mean:xs.reduce((a,b)=>a+b,0)/xs.length,rms:Math.sqrt(xs.reduce((a,b)=>a+b*b,0)/xs.length),mae:xs.reduce((a,b)=>a+Math.abs(b),0)/xs.length,max:Math.max(...xs.map(Math.abs))}}
const details=entries.flatMap(e=>["printed","corrected"].map(v=>{const D=e[v]/60,h=e.col.endsWith("vesp")?1:-1,K=e.col.startsWith("ven")?5+40/60:11.5,s=e.l-h*D;return {...e,version:v,D,sun:s,h,K,time:T(e.l,s,h),opposite:T(e.l,s,-h),sunAddress:T(e.l+h*D,e.l,h)}}));
const scores=[...new Set(entries.map(x=>x.col))].flatMap(col=>["printed","corrected"].map(v=>{const d=details.filter(x=>x.col===col&&x.version===v);return {col,v,physical:stats(d.map(x=>x.time-x.K)),opposite:stats(d.map(x=>x.opposite-x.K)),wrongAddress:stats(d.map(x=>x.sunAddress-x.K)),nativeRange:[Math.min(...d.map(x=>x.D)),Math.max(...d.map(x=>x.D))]}}));
const holdout=scores.map(({col,v})=>{const d=entries.filter(x=>x.col===col).sort((a,b)=>a.l-b.l);let residual=[];for(let i=1;i<12;i+=2)residual.push({l:d[i].l,err:(d[(i+11)%12][v]+d[(i+1)%12][v])/2-d[i][v]});return {col,v,stats:stats(residual.map(x=>x.err)),residual}});
const checks={cells96:entries.length===96,oa360:oa.length===360,corrected41:entries.filter(x=>x.printed!==x.corrected).length===41,thresholds192:details.length===192,allHoldout:holdout.every(x=>x.stats.n===6),monotonic:oa.every((x,i)=>!i||x.o>oa[i-1].o),cycle:Math.abs(O(390)-O(30)-360)<1e-8,allPhysicalRmsAbove3:scores.filter(x=>x.v==="corrected").every(x=>x.physical.rms>3),oppositeFiveBetter:scores.filter(x=>x.v==="corrected"&&x.opposite.rms<x.physical.rms).length===5,holdoutNotExact:holdout.every(x=>x.stats.max>0)};if(!Object.values(checks).every(Boolean))throw Error(JSON.stringify(checks));
return {entries,details,scores,holdout,checks};
}
const i=JSON.parse(readFileSync(new URL("../原始证据/GZ1175_巴塔尼金水见伏专表双版本与时间弧取址判别输入_chatgpt.json",import.meta.url),'utf8'));
console.log(JSON.stringify(calc(i.raw,i.ledger,i.oa),null,2));
