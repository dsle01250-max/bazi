// GZ589 standalone E1 experiment; run at repo root.
import {readFileSync} from 'node:fs';
function research(report,prior){
const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a};
const q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b}const g=gcd(a,b);return[a/g,b/g]};
const p=s=>q(...s.split("/").map(BigInt)),add=(a,b)=>q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>q(-a[0],a[1]),sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>q(a[0]*b[0],a[1]*b[1]),div=(a,b)=>q(a[0]*b[1],a[1]*b[0]),cmp=(a,b)=>a[0]*b[1]-b[0]*a[1],floor=a=>a[0]/a[1]-(a[0]<0n&&a[0]%a[1]!==0n?1n:0n),mod=(a,b)=>sub(a,mul(q(floor(div(a,b))),b)),min=(a,b)=>cmp(a,b)<=0n?a:b,fmt=a=>a[0]+"/"+a[1],num=a=>Number(a[0])/Number(a[1]),out=a=>({exact:fmt(a),decimal:num(a)}),eq=(a,b)=>cmp(a,b)===0n;
const r=report.execution.result.exactRing,C=p(r.cycle),J=p("3637944/10000"),H=p(prior.moon.exact),m=p(prior.moonWithin.exact),K=p(prior.Kmoon.exact),edges=r.hostEdges.map(p),names=[..."斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸角亢氐房心尾箕"],rot=names.slice(14).concat(names.slice(0,14)),ts=Array.from({length:29},(_,i)=>sub(add(edges[(14+i)%28],i>=14?q(C[0],C[1]):q(0)),H));
if(!eq(ts[0],neg(m))||!eq(ts[28],sub(C,m)))throw Error("edge rotation");
const g=z=>div(mul(sub(q(101),z),z),q(2000));
const fold=(t,quarter)=>{const j=floor(div(t,quarter)),u=mod(t,quarter),z=min(u,sub(quarter,u));return mul(q(j%2n===0n?1:-1),g(z))};
const F=(t,quarter)=>add(t,mul(K,fold(t,quarter)));
const cases=prior.rows.flatMap((r,i)=>r.cases.map(c=>({rateIndex:r.rateIndex,annual:r.annual,name:c.name,solar:p(report.execution.result.exactRing.rows[i].solar.angle),Nlocal:p(c.Nlocal.exact),Nself:p(c.Nself.exact)})));
const rows=[];
for(const mode of ["native_J_fold","normalized_C_fold"]){
 const Q=div(mode==="native_J_fold"?J:C,q(4)),base=ts.map(t=>F(t,Q)),rawClosure=sub(sub(base[28],base[0]),C);
 for(const c of cases)for(const anchor of ["single_chart","independent_L488","independent_L488_forced_ring"]){
 const N=anchor==="single_chart"?c.Nself:c.Nlocal;
 const bs=base.slice();if(anchor!=="single_chart")bs[0]=neg(N);
 if(anchor==="independent_L488_forced_ring")bs[28]=add(bs[0],C);
 const widths=bs.slice(1).map((b,i)=>sub(b,bs[i])),sum=widths.reduce(add,q(0)),closure=sub(sum,C),firstShift=sub(widths[0],sub(base[1],base[0])),lastShift=sub(widths[27],sub(base[28],base[27]));
 // L490 conjunction is stored physical S in same lodge before node. Compare negative coordinate with wrapped previous-edge address.
 const t=sub(c.solar,H),before=F(t,Q),wrapped=sub(F(add(t,C),Q),C),localNeg=sub(before,bs[0]),localWrap=sub(wrapped,bs[0]);
 const nodeLocal=sub(F(q(0),Q),bs[0]),nodeFromChart=neg(base[0]),nodeResidual=sub(nodeLocal,nodeFromChart);
 // Two structural seams: literal cumulative mapping vs independently forced first/last boundaries.
 const startMismatch=sub(bs[0],base[0]),endMismatch=sub(bs[28],base[28]);
 const closeIdentity=eq(closure,sub(add(rawClosure,endMismatch),startMismatch));
 if(!closeIdentity||!eq(sum,sub(bs[28],bs[0]))||widths.some(w=>cmp(w,q(0))<=0n)||cmp(t,ts[0])<0n||cmp(t,q(0))>=0n)throw Error("structural assertion");
 rows.push({mode,anchor,rateIndex:c.rateIndex,annual:c.annual,timeCase:c.name,quarter:out(Q),rawChartClosure:out(rawClosure),closure:out(closure),N:out(N),nodeChartResidual:out(nodeResidual),startMismatch:out(startMismatch),endMismatch:out(endMismatch),firstShift:out(firstShift),lastShift:out(lastShift),minWidth:out(widths.reduce(min)),conjunction:{yellow:out(c.solar),negativeT:out(t),localNegative:out(localNeg),localWrapped:out(localWrap),wrapResidual:out(sub(localWrap,localNeg)),chartPoleEquivalent:out(c.solar)},hosts:rot.map((name,i)=>({name,start:out(sub(bs[i],bs[0])),width:out(widths[i]),end:out(sub(bs[i+1],bs[0]))})),checks:{positive28:true,closureIdentity:closeIdentity,nodeAnchorEqualsN:eq(nodeLocal,N),conjunctionInFirstHost:cmp(localNeg,q(0))>=0n&&cmp(localNeg,widths[0])<0n}});
 }
}
return {scope:"E1 conditional ring experiment. Literal J fold and C-normalized fold are alternatives, not claims of original integer method. L492 pre-node same-anchor mathematical control, not historical node selection.",C:out(C),J:out(J),CminusJ:out(sub(C,J)),rows};
}
const paths=["工具/研究资产_chatgpt/publications/historical-civil-slice-20261204/report.json","原始证据/GZ588_正交太阳与九道首宿实际输出_chatgpt.json"];
console.log(JSON.stringify(research(...paths.map(p=>JSON.parse(readFileSync(p,'utf8')))),null,2));
