function run(d,c,Ms){
const J=x=>{const s=Math.sign(x),v=Math.abs(x),q=Math.floor(v/225);if(v>5400)throw Error("outside");return s*(q===24?c[q]:c[q]+Math.floor(v%225*d[q]/225))};
const R=3438,K=[51506,51566],angles=[-5400,-4050,-2700,-1350,0,1350,2700,4050,5400],rows=[];
for(const M of Ms)for(const x of angles)for(const L of [35,2100]){
let u=Math.trunc(60*J(x)/146)+L,j=J(u),q=K.map(k=>M*j/k),qsec=q.map(v=>Math.trunc(v*60));rows.push({M,x,L,u,j,q,qsec,diff:q[0]-q[1]})}
const gates=[];for(const M of [721,790,859])for(const x of [-5400,0,5400])for(const L of [35,2100]){
const p=rows.find(r=>r.M===M&&r.x===x&&r.L===L).q[1],H=(32+2*M/49)/2; // explicitly synthetic solar diameter 32 arcmin, not recovered 九执日量
let counts=[0,0,0],disagree=[0,0],examples=[],screen=[0,0,0];
for(let z=-900;z<=900;z++){let lat=4*J(z)*M/43041,phys=lat-p,node=z-p;let flags=[Math.abs(phys)<=H,Math.abs(node)<=H,Math.abs(4*J(Math.trunc(node))*M/43041)<=H];flags.forEach((v,i)=>{counts[i]+=+v;if(v&&Math.abs(z)>660)screen[i]++});disagree[0]+=+(flags[0]!==flags[1]);disagree[1]+=+(flags[0]!==flags[2]);if(flags[0]!==flags[1]&&examples.length<2)examples.push({z,lat,phys,node,flags})}gates.push({M,x,L,p,H,counts,disagree,examples,screen});
}
const diffMax=Math.max(...rows.map(r=>Math.abs(r.diff))),secChanged=rows.filter(r=>r.qsec[0]!==r.qsec[1]).length,range=a=>[Math.min(...a),Math.max(...a)],r35=range(rows.filter(r=>r.L===35).map(r=>r.q[1])),r2100=range(rows.filter(r=>r.L===2100).map(r=>r.q[1]));
const fingerprints={Rover146:R/146,obliquityFromSmallAngle:Math.asin(1/146*180/Math.PI)*180/Math.PI,base15R:15*R,deltaK:K.map(k=>k-15*R),relativeK:K.map(k=>15*R/k-1)};
const checks=[rows.length===Ms.length*18,rows.every(r=>Math.abs(r.u)<=5400),diffMax<.08,secChanged>0,gates.every(r=>r.disagree[0]>0),J(5400)===3438,J(-5400)===-3438,r2100[0]>0,Math.abs(fingerprints.deltaK[1])===4];return {rows,gates,diffMax,secChanged,r35,r2100,fingerprints,checks,passed:checks.filter(Boolean).length};}
import {readFileSync} from 'node:fs';
const a=JSON.parse(readFileSync(new URL('../原始证据/GZ1122_九执间量表双编码接缝与整数除法竞争实际输出_chatgpt.json',import.meta.url),'utf8'));const b=JSON.parse(readFileSync(new URL('../原始证据/GZ1123_九执月域寄存器与食限共尺度不变量实际输出_chatgpt.json',import.meta.url),'utf8'));const out=run(a.indianD,a.reconstructedC,[...b.Ms,790]);if(out.passed!==9)throw Error("assertions");console.log(JSON.stringify({...out,sum:[0,1].map(i=>out.gates.reduce((s,r)=>s+r.disagree[i],0))},null,2));
