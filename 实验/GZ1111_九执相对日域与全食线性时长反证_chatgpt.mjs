function run(){
 const xList=[0,.1,.25,.5,.7,Math.SQRT1_2,.75,.9,1];
 const rows=[];
 for(const M of [750,790,830])for(let S=57;S<=61;S++)for(const x of xList){
  const D=M*(5/96-1/49),R=M*(5/96+1/49),b=D*x,v=M-S;
  const linear=120*(D-b)/v,chord=120*Math.sqrt(Math.max(0,D*D-b*b))/v,outer=120*Math.sqrt(R*R-b*b)/v;
  rows.push({M,S,x,D,R,b,v,linear,chord,outer,deltaMinutes:24*(chord-linear),normLinear:linear/(120*D/v),normChord:chord/(120*D/v)});
 }
 const anchor=rows.filter(r=>r.M===790&&r.S===60);
 const analytic=anchor.find(r=>r.x===Math.SQRT1_2);
 const allMax=rows.reduce((a,b)=>b.deltaMinutes>a.deltaMinutes?b:a);
 const D=790*(5/96-1/49),R=790*(5/96+1/49),v=730;
 const domains={D,R,v,totalityAtCenterMinutes:120*D/v*24,outerAtCenterMinutes:120*R/v*24,wrongMonthDomainAtCenterMinutes:120*D/790*24};
 const checks=[rows.length===135,rows.every(r=>r.chord+1e-12>=r.linear),rows.every(r=>r.outer>=r.chord),rows.filter(r=>r.x===0||r.x===1).every(r=>Math.abs(r.chord-r.linear)<1e-10),Math.abs(analytic.normChord-analytic.normLinear-(Math.SQRT2-1))<1e-12,Math.abs(analytic.deltaMinutes-domains.totalityAtCenterMinutes*(Math.SQRT2-1))<1e-10,domains.totalityAtCenterMinutes>domains.wrongMonthDomainAtCenterMinutes,anchor.find(r=>r.x===.5).normChord>anchor.find(r=>r.x===.5).normLinear,rows.every(r=>r.v===r.M-r.S)];
 if(!checks.every(Boolean))throw Error(JSON.stringify(checks));
 return {rows,anchor,analytic,allMax,domains,checks,scope:"Synthetic common angular unit model using printed ratios and nominal month-domain 790 from source. Physical angular unit identification, rounding of degree/minute fields, ambiguous totality wording and source errors are not adjudicated; no astronomical eclipse simulation."};
}
console.log(JSON.stringify(run(),null,2));
