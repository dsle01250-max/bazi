// IR087. Reuses IR086 frozen data; no original almanac claims.
import fs from 'node:fs';
const data=JSON.parse(fs.readFileSync(new URL('../原始结果/IR086_month_general.json',import.meta.url),'utf8'));
const result=(()=>{
const F=10590,Y=3867940/F,C=3868065.02/F,ps=125.02/F,mod=(x,m)=>(x%m+m)%m,ls="斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸角亢氐房心尾箕";
const R=[26,8,12,10+C-365,17,16,9,16,12,14,11,17,1,10,33,3,15,7,18,18,17,12,9,15,5,5,18,11];
// Songshi 72 literal printed Huangdao widths. Do not repair deficits.
const H=[23.75,7.5,11.5,10.0064,17.75,17,9.25,17.5,12.75,14.75,11,16,1,9.25,30,2,14,7,18.75,19.25,18,13,9.5,15.5,5,4,17,10];
const printedQuadrants=[97.5064,82,110,74];
const S=[0,7347,13568,18064,21460,23530,24287,23530,21460,18064,13367,7347,0,-7347,-13368,-18064,-21460,-23530,-24287,-23530,-21460,-18064,-12368,-7347];
const sym=S.map((v,i)=>i<12?([10].includes(i)?13568:v):-(i===12?0:([2,10].includes(i-12)?13568:S[i-12])));
const sum=a=>a.reduce((s,v)=>s+v,0),acc=a=>a.map((x,i)=>sum(a.slice(0,i))),r=acc(R),h=acc(H);
function winter(y){return mod(r[3]+7-Number((12502n*BigInt(97556340+y-1024))%386806502n)/100/F,C)}
// Vol 72 fold into quarter cycle, take initial/final limit, alternating sign. Full precision candidate, no ancient rounding claimed.
function convert(t){let a=mod(t,C),k=Math.floor(a/(C/4)),z=mod(a,C/4),b=Math.min(z,C/4-z);return t+(k%2===0?-1:1)*b*(125-b)/1200}
// Exact geometric comparator, same winter-zero equator input, conventional 24 deg obliquity.
function geo(t){const a=t*360/C*Math.PI/180,theta=Math.atan2(Math.sin(a)*Math.cos(24*Math.PI/180),Math.cos(a));return t+mod(theta*C/(2*Math.PI)-t+C/2,C)-C/2}
const mean=(a)=>sum(a.map(Math.abs))/a.length;
function compare(y,fn,cor){let w=winter(y),starts=r.map(x=>fn(x-w)),widths=starts.map((x,i)=>(starts[i+1]??starts[0]+C)-x);
 const rows=data.rows.map((o,i)=>{let printed=starts[ls.indexOf(o.l)]+o.d,expected=i*Y/24+cor[i]/10000;return {term:o.term,printed,expected,error:printed-expected};});
 return {year:y,winterRA:w,winterH:-starts[0],widthSum:sum(widths),widths,rows,mae:mean(rows.map(x=>x.error)),max:Math.max(...rows.map(x=>Math.abs(x.error)))};
}
const tracks=[compare(1034,convert,S),compare(1033,convert,S),compare(1035,convert,S),compare(1034,convert,sym),compare(1034,geo,S)];
const literal=data.rows.map((o,i)=>({term:o.term,error:h[ls.indexOf(o.l)]+o.d-(6.26+i*Y/24+S[i]/10000)}));
// A conditional transfer, not native Huitian: use newly derived H boundaries, old numeric lodge degrees,
// and linearly interpolate solar longitude between mean-term positions. No calendar dates or target fitting.
function offsets(y){let w=winter(y),starts=r.map(x=>convert(x-w));let pos=Array.from({length:25},(_,i)=>i*Y/24+(S[i%24]??0)/10000);
 const map=Object.fromEntries(data.boundaries.map(([l,d,b])=>[b,starts[ls.indexOf(l)]+d]));
 const out=data.rows.filter((_,i)=>i%2===0).map((o,i)=>{let t=2*i*Y/24,b="子丑寅卯辰巳午未申酉戌亥".indexOf(o.principal),x=map[b]; while(x-t> C/2)x-=C;while(x-t< -C/2)x+=C;
 let k=Math.floor(x/(Y/24));const P=i=>Math.floor(i/24)*Y+pos[mod(i,24)];
 while(P(k)>x)k--;while(P(k+1)<=x)k++;
 let u=(k+(x-P(k))/(P(k+1)-P(k)))*Y/24;
 return {term:o.term,offset:u-t};});return out;
}
const held1211=[{term:"小满",obs:4},{term:"霜降",obs:8}];
const held1256=data.offRows.filter(x=>x.observed1256!==null).map(x=>({term:x.term,obs:x.observed1256}));
const predictions=[1034,1211,1256].map(year=>({year,rows:offsets(year)}));
const audit=(y,held)=>{let m=Object.fromEntries(predictions.find(x=>x.year===y).rows.map(x=>[x.term,x.offset]));let rows=held.map(x=>({...x,pred:m[x.term],error:m[x.term]-x.obs}));return {year:y,rows,mae:mean(rows.map(x=>x.error)),within1:rows.filter(x=>Math.abs(x.error)<=1).length};};
const out={scope:"literal electronic Songshi widths vs dynamic historical quadratic conversion; full precision candidate, no Huitian reconstruction or manuscript time verification; offsets use mean-term interpolation, day-label observations not exact durations",previousBlob:"3da34177145096aad9ad6091a6bed269dc397bbe",constants:{F,Y,C,ps},closure:{R:sum(R),H:sum(H),Hdeficit:C-sum(H),quadrants:[0,7,14,21].map((i,k)=>({computed:sum(H.slice(i,i+7)),printed:printedQuadrants[k],residual:sum(H.slice(i,i+7))-printedQuadrants[k]})),printedQuadrantSum:sum(printedQuadrants)},tracks,literal:{rows:literal,mae:mean(literal.map(x=>x.error)),anchor:"given 斗6.26, not independent"},predictions,held1211:audit(1211,held1211),held1256:audit(1256,held1256)};
if(Math.abs(out.closure.R-C)>1e-8||tracks.some(x=>Math.abs(x.widthSum-C)>1e-8)||!Number.isFinite(out.held1256.mae))throw Error("closure");
return out;
})();
console.log(JSON.stringify(result,null,2));
