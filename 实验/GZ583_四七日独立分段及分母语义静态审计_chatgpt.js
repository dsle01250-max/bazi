// Static source-table QA only.
function audit(raw){
 const D=raw.constants.dayLaw,T=raw.constants.turn.whole+raw.constants.turn.second/raw.constants.turn.secondDenominator;
 const range=(z,n)=>[(Math.abs(z)-.5)*D/n,(Math.abs(z)+.5)*D/n];
 const interp=(t,b,a,z)=>t<=b?a*t/b:a+z*(t-b)/(1-b);
 const rows=raw.constants.special.map((sp,i)=>{
  const row=raw.rows[sp.day-1],sign=j=>(sp.day===14&&j===1)||sp.day>=21?-1:1;
  const a=row[3].map((x,j)=>x===null?null:x*sign(j)),p=row[5].map((x,j)=>x===null?null:x*sign(j));
  const exact=T*(i+1)/4-(sp.day-1)*D,b=sp.initial/D,b2=sp.initialApprox/100;
  const seg=(j,n)=>({duration:n/D,angle:a[j]*D/n,time:p[j]*D/n,angleRange:range(a[j],n),timeRange:range(p[j],n)});
  const init=seg(0,sp.initial),tail=sp.tail===null?null:seg(1,sp.tail);
  const ordinary=tail?{angle:a[0]-(a[0]+a[1])*b,time:p[0]-(p[0]+p[1])*b}:null;
  if(ordinary)ordinary.seconds=ordinary.time*86400/D;
  const compare=(v)=>Math.max(...[b,b2].map(t=>Math.abs(interp(t,b,...v)-interp(t,b2,...v))));
  return {day:sp.day,exact,nominal:sp.initial,approx:sp.initialApprox,approxShiftSec:(b2-b)*86400,init,tail,a,p,ordinary,approxBreakpointComparison:tail?{maxAngleCentidu:compare(a),maxTimeParts:compare(p)}:null,short:tail?null:{missingDurationSeconds:(exact-sp.initial)*86400/D,conditionalLinearExtrapolationTime:p[0]*(exact-sp.initial)/sp.initial,ordinaryUnscaledEndpointResidual:p[0]*(b-1),normalizedRate:1337+a[0]/b}};
 });
 const overlap=(a,b)=>Math.max(a[0],b[0])<=Math.min(a[1],b[1]);
 const j7=rows[0],j14=rows[1],j21=rows[2],j28=rows[3];
 if(overlap(j14.init.timeRange,j14.tail.timeRange)||overlap(j7.init.angleRange,j21.init.angleRange))throw Error("source QA regression");
 return {scope:"Frozen source static QA and counterfactual interpolation, no historical event or production run",D,T,rows,tests:{j14TimeSharedSlope:overlap(j14.init.timeRange,j14.tail.timeRange),j14AngleSharedSlope:overlap(j14.init.angleRange,j14.tail.angleRange),j7j21InitialAngleSharedSlope:overlap(j7.init.angleRange,j21.init.angleRange),j7j21TailAngleMagnitudeEqual:Math.abs(j7.tail.angle)===Math.abs(j21.tail.angle),j14j28InitialAngleSharedSlope:overlap(j14.init.angleRange,j28.init.angleRange),j7j21TailTimeSharedSlope:overlap(j7.tail.timeRange,j21.tail.timeRange)}}
}
if(typeof require!=="undefined"&&require.main===module){const fs=require("node:fs");console.log(JSON.stringify(audit(JSON.parse(fs.readFileSync(process.argv[2]||"原始证据/GZ583_纪元月离二十八行电子原表结构化_chatgpt.json","utf8"))),null,2));}
