import fs from 'node:fs';
function run(old){
const qRaw=[7267,5981,4680,3363,2029,680,-680,-2029,-3363,-4680,-5981,-7267,-7267,-5981,-4680,-3363,-2029,-680,680,2029,3363,4680,5981,7267];
const cum=a=>a.reduce((s,x)=>(s.push(s.at(-1)+x/10000),s),[0]);
const printed=cum(qRaw); printed[4]=2.12; printed[8]=2.1291;
const models=[{name:"Jiyuan",raw:old.raw,corr:old.corr,qi:old.qi,f:old.epochs[0].fraction,m:119/1811},{name:"Qiandao-derived",raw:qRaw,corr:cum(qRaw),qi:10957308/30000/24,f:old.epochs[1].fraction,m:87/1324},{name:"Qiandao-literal-rain",raw:qRaw,corr:printed,qi:10957308/30000/24,f:old.epochs[1].fraction,m:87/1324}];
const results=models.flatMap(M=>[0,1].flatMap(offset=>["unrounded","trunc"].map(rounding=>{
const quant=x=>rounding==="trunc"?Math.trunc(x):x;
const pieces=Array.from({length:24},(_,k)=>{
const t0=M.f+k*M.qi,t1=t0+M.qi;
const mid=quant(M.raw[k]*M.m), diff=quant((k%6===5?M.raw[k]-M.raw[k-1]:M.raw[(k+1)%24]-M.raw[k])*M.m), dd=quant(diff*M.m);
const initial=quant(mid-quant(diff/2)+quant(dd/2));
const rate=j=>1+(initial+j*dd)/10000;
const a0=old.winter+k*M.qi+M.corr[k],a1=old.winter+(k+1)*M.qi+M.corr[k+1];
let t=t0,a=a0,j=0,segments=[];
while(t<t1-1e-10){const end=Math.min(Math.floor(t+1e-10)+1,t1),v=rate(j===0?0:j-1+offset);segments.push({t,end,a,v});a+=(end-t)*v;t=end;j++;}
return{k,t0,t1,a0,a1,initial,dd,segments,end:a,seam:a-a1};
});
const hits=g=>pieces.flatMap(p=>p.segments.filter(s=>g>=s.a&&g<s.a+(s.end-s.t)*s.v).map(s=>({time:s.t+(g-s.a)/s.v,qi:p.k,halfShi:Math.floor(24*((s.t+(g-s.a)/s.v)%1)),ke:100*((s.t+(g-s.a)/s.v)%1)})));
const solveLinear=g=>{let k=pieces.findIndex(p=>g>=p.a0&&g<p.a1);if(k<0)return null;const p=pieces[k];return p.t0+(g-p.a0)/(p.a1-p.a0)*M.qi};
const rows=old.scenarios.map(sc=>({name:sc.name,rows:sc.rows.map(v=>{const base=hits(v.oldGate),newH=hits(v.gate);return {b:v.b,base,newH,deltaTicks:base.length===1&&newH.length===1?100*(newH[0].time-base[0].time):null,baseVsLinearTicks:base.length===1&&solveLinear(v.oldGate)!==null?100*(base[0].time-solveLinear(v.oldGate)):null,oldProxy:v.piecewiseLinearSolarTicks}})}));
return {name:M.name,offset,rounding,qi:M.qi,frac:M.f,rows,seams:pieces.map(p=>({k:p.k,seam:p.seam,initial:p.initial,dd:p.dd,n:p.segments.length})),maxSeam:Math.max(...pieces.map(p=>Math.abs(p.seam))),maxBaseVsLinearTicks:Math.max(...rows[0].rows.map(v=>Math.abs(v.baseVsLinearTicks??0)))};
})));
const checks=[Math.abs(cum(qRaw)[6]-2.4)<1e-12,Math.abs(cum(qRaw)[4]-2.1291)<1e-12,Math.abs(cum(qRaw)[24])<1e-12,results.length===12,results.every(x=>x.seams.length===24),results.every(x=>x.rows.length===6),results.every(x=>x.rows.every(s=>s.rows.length===12)),results.every(x=>x.seams.every(s=>Number.isFinite(s.seam)))];if(!checks.every(Boolean))throw Error(JSON.stringify(checks));
return {scope:"Conditional native-form civil-midnight propagation with common GZ833 angular origin; annual frame drift omitted deliberately. Qiandao full contemporaneous gates and native rounding not established. Derived vs literal rain anchor; two day indexing and two rounding choices. GZ532 prior general seam experiment reused, not repeated. No unique root assumed across discontinuous seams.",checks,results};
}
const old=JSON.parse(fs.readFileSync(new URL('../原始证据/GZ833_乾道己丑娄胃收复与入宫刻敏感性实际输出_chatgpt.json',import.meta.url),'utf8'));
console.log(JSON.stringify(run(old),null,2));
