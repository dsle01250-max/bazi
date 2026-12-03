// Static source-table algebra, not a production ephemeris.
function compare(data){
const m=13+29913000/81120000,Q=92+7520562.75/81120000,F=x=>x*(201.09-x)/1976;
const a=201.09*m/1976,b=2*m/1976,c=1.27,d=10/739,k=m*m/1976,offset=a-k-c;
const rows=Array.from({length:6},(_,i)=>{let x=i*m;return {i,x,increment:F(x+m)-F(x),rate:c-d*x,residual:F(x+m)-F(x)-(c-d*x)}});
const derived={denominator:10*1976/(2*m),interceptCentidu:100*m*(201.09-m)/1976};
const curves=data.series.map(s=>({name:s.name,normalized:s.P.map(x=>x/s.peak),seamResidual:s.nextP-(s.peak+s.tailRate7)}));
const target=curves.find(x=>x.name==="jiyuan").normalized;
const comparison=curves.filter(x=>x.name!=="jiyuan").map(s=>({name:s.name,mae:s.normalized.slice(1).reduce((t,y,i)=>t+Math.abs(y-target[i+1]),0)/6}));
return {scope:"static source algebra; no production ephemeris; no fitting",m,Q,instantIntercept:a,instantSlope:b,rateIntercept:c,rateSlope:d,slopeRel:(d-b)/b,instantInterceptGap:a-c,finiteInterceptGap:offset,finiteSlopeGap:d-b,formalExtrapolationBound:offset+(d-b)*Q,derived,rows,maxFullIntervalResidual:Math.max(...rows.map(x=>Math.abs(x.residual))),curves,comparison}
}
if(typeof require!=="undefined"&&require.main===module){const fs=require("node:fs");console.log(JSON.stringify(compare(JSON.parse(fs.readFileSync(process.argv[2]||"原始证据/GZ583_唐宋四历首四分段时间积对照_chatgpt.json","utf8"))),null,2));}
