const fs=require('fs');
function inspect(data){
const U=3040,Y=1110343/U,C=4441519/12160,rad=Math.PI/180,wrap=x=>((x+180)%360+360)%360-180;let out={};
for(let [name,p] of Object.entries(data)){
let q=p.q,P=p.P,cosMin=2*Math.sqrt(q)/(1+q),maxD=2*Math.acos(cosMin)/rad*P/360;
function arc(r,D){let t=D/2,ne=360/Y,np=q*ne;let lng=t=>Math.atan2(r*Math.sin(np*t*rad)-Math.sin(ne*t*rad),r*Math.cos(np*t*rad)-Math.cos(ne*t*rad))/rad;return -wrap(lng(t)-lng(-t))}
let inv={};for(let field of ["strict","half","full"]){let D=p[field],cc=Math.cos(D/P*180*rad),b=(1+q)*cc,disc=b*b-4*q;inv[field]={D,possible:D<=maxD,radii:disc>=0&&D<=maxD?[(b-Math.sqrt(disc))/(2*q),(b+Math.sqrt(disc))/(2*q)].map(r=>({r,arc:arc(r,D),arcError:arc(r,D)-p.arc})):[]}}
let first=p.rows[0];let rows=p.rows.map(r=>({i:r.i,LY:(r.L-r.D*(q>1?1:q))*760,LC:(r.L-r.D*(q>1?1:1-C/P))*760}));
out[name]={q,maxD,nominal:{strict:p.strict,half:p.half,full:p.full,arc:p.arc},maxRadius:1/Math.sqrt(q),firstElongation:first.D-first.V,K:first.K,Kderived:first.Kavg,KerrorPct:100*(p.firstKratio-1),inverse:inv,LmaxY:Math.max(...rows.map(x=>Math.abs(x.LY))),LmaxC:Math.max(...rows.map(x=>Math.abs(x.LC))),LmeanAbsY:rows.reduce((s,x)=>s+Math.abs(x.LY),0)/rows.length,LmeanAbsC:rows.reduce((s,x)=>s+Math.abs(x.LC),0)/rows.length,rows};
}return out;
}
console.log(JSON.stringify(inspect(JSON.parse(fs.readFileSync(process.argv[2],'utf8'))),null,2));
