// GZ590 standalone direct research. Run at repo root.
import {readFileSync} from 'node:fs';
function research(node,solar,ring,report,table){
const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a};
const q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b}const g=gcd(a,b);return[a/g,b/g]},p=s=>q(...s.split("/").map(BigInt)),add=(a,b)=>q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>q(-a[0],a[1]),sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>q(a[0]*b[0],a[1]*b[1]),div=(a,b)=>q(a[0]*b[1],a[1]*b[0]),cmp=(a,b)=>a[0]*b[1]-b[0]*a[1],floor=a=>a[0]/a[1]-(a[0]<0n&&a[0]%a[1]!==0n?1n:0n),mod=(a,b)=>sub(a,mul(q(floor(div(a,b))),b)),min=(a,b)=>cmp(a,b)<=0n?a:b,abs=a=>cmp(a,q(0))<0n?neg(a):a,fmt=a=>a[0]+"/"+a[1],num=a=>Number(a[0])/Number(a[1]),out=a=>({exact:fmt(a),decimal:num(a)}),eq=(a,b)=>cmp(a,b)===0n;
const stored=report.execution.result.exactRing,C=p(stored.cycle),J=p(ring.J.exact),D=q(7290),T=p("200873099/1000"),Jt=p("198377088/1000"),Q=div(C,q(4)),Jq=div(J,q(4)),H=p(node.result[0].L.exact),K=p(solar.Kmoon.exact),winter=p(stored.winterAnchor),autumn=add(winter,mul(q(3),Q)),summer=add(winter,mul(q(2),Q)),edges=stored.hostEdges.map(p),M=p(node.meanIntegral.exact),E=add(M,sub(Jt,p(node.R.exact))),meanDay=floor(div(M,D)),B=edges[14];
const coeff=h=>{if(cmp(h,summer)<=0n||cmp(h,autumn)>=0n)throw Error("not summer-autumn sector");return mul(q(9,8),sub(q(1),div(abs(sub(h,autumn)),Q)))};
const locate=h=>{let j=edges.findIndex((x,i)=>i>0&&cmp(h,x)<0)-1;if(j<0)throw Error("out of range");return{index:j,local:sub(h,edges[j])}};
const g=z=>div(mul(sub(q(101),z),z),q(2000)),fold=t=>{const j=floor(div(t,Jq)),u=mod(t,Jq);return mul(q(j%2n===0n?1:-1),g(min(u,sub(Jq,u))))},F=(t,k)=>add(t,mul(k,fold(t)));
const phaseAt=x=>{let a=mod(x,T);return{day:Number(floor(div(a,D)))+1,rem:mod(a,D)}};
const nodeRows=[-1,0,1].map(k=>{
 const lift=add(H,mul(q(k),J)),h=mod(lift,C),flat=add(E,mul(q(k),Jt)),ft=phaseAt(flat),night=phaseAt(sub(flat,mod(flat,D))),row=table.rows[ft.day-1];
 if(ft.day!==22||row[5]!==-120||row[6]!==-2983)throw Error("unexpected row");
 const P= k===0?p(node.result[1].P.exact):sub(q(row[6]),div(mul(q(row[5]),ft.rem),D));
 const correct=sub(flat,P),day=x=>node.meanJDN+Number(floor(div(x,D))-meanDay);
 const L=locate(h),Kk=coeff(h);
 if(L.index!==14||!eq(P,sub(q(row[6]),div(mul(q(row[5]),ft.rem),D))))throw Error("input mismatch");
 return {k,lift:out(lift),longitude:out(h),hostIndex:L.index,within:out(L.local),K:out(Kk),flatJDN:day(flat),flatFraction:out(div(mod(flat,D),D)),flatRemainder:out(mod(flat,D)),nightTurnDay:night.day,nightTurnRemainder:out(night.rem),eventTurnDay:ft.day,eventTurnRemainder:out(ft.rem),P:out(P),correctedJDN:day(correct),correctedFraction:out(div(mod(correct,D),D)),correctedHour:24*num(div(mod(correct,D),D)),source:k===0?"GZ587 readdress result reused":"new continuous readdress row22"};
});
const prev=p(nodeRows[0].lift.exact),Kprev=p(nodeRows[0].K.exact);
if(!eq(p(nodeRows[2].longitude.exact),p(node.result[0].nextL.exact))||!eq(p(nodeRows[1].K.exact),K)||!eq(sub(p(nodeRows[0].longitude.exact),H),sub(C,J)))throw Error("node pin mismatch");
const results=stored.rows.map(row=>{
 const S=p(row.solar.angle),t=sub(S,H),b=sub(B,H),tPrev=sub(S,prev),bPrev=sub(B,prev);
 const current=sub(F(t,K),F(b,K)),prevFixed=sub(F(tPrev,K),F(bPrev,K)),prevActual=sub(F(tPrev,Kprev),F(bPrev,Kprev)),currentWrapFixedBoundary=sub(F(add(t,C),K),add(F(b,K),C)),currentWrapBoth=sub(F(add(t,C),K),F(add(b,C),K));
 const old=ring.rows.find(z=>z.mode==="native_J_fold"&&z.anchor==="single_chart"&&z.rateIndex===row.rateIndex&&z.annual===row.annualRateAllocation);
 if(!old||!eq(current,p(old.conjunction.localNegative.exact))||!eq(currentWrapFixedBoundary,p(old.conjunction.localWrapped.exact)))throw Error("old result mismatch");
 const phaseDiff=sub(tPrev,t),deltaK=sub(Kprev,K),shapeDiff=sub(fold(t),fold(b));
 if(!eq(phaseDiff,J)||!eq(sub(bPrev,b),J)||!eq(prevFixed,current)||!eq(sub(prevActual,current),mul(deltaK,shapeDiff)))throw Error("reanchor identity");
 if(cmp(tPrev,q(0))<=0n||cmp(tPrev,J)>=0n||cmp(t,q(0))>=0n||cmp(t,b)<=0n)throw Error("chronology/domain");
 return {rateIndex:row.rateIndex,annual:row.annualRateAllocation,solar:out(S),nextAnchorNegativePhase:out(t),previousAnchorPositivePhase:out(tPrev),nextHostStart:out(b),previousHostStart:out(bPrev),currentNegativeLocal:out(current),previousFixedKLocal:out(prevFixed),previousOwnKLocal:out(prevActual),previousOwnKMinusCurrent:out(sub(prevActual,current)),fixedRingWrongPhase:out(add(t,C)),fixedRingWrongPhaseMinusPrevious:out(sub(add(t,C),tPrev)),oldOneAddressWrapResidual:out(sub(currentWrapFixedBoundary,current)),wrapBothResidual:out(sub(currentWrapBoth,current)),deltaK:out(deltaK),shapeDifference:out(shapeDiff),checks:{phaseDiffJ:true,hostStartDiffJ:true,fixedKReanchorIdentity:true,ownKDiffFactor:true,oldResultReused:true,chronologyDomain:true}};
});
return {scope:"E1 conditional dynamic reanchor; E2 electronic L475/L482 and L484-L492. Previous/full next crossings, not opposite half-cycle nodes; no historical L492 selection claim.",C:out(C),J:out(J),drift:out(sub(C,J)),nodeRows,results};
}
const paths=["原始证据/GZ587_1135平交跨转日与正交实际输出_chatgpt.json","原始证据/GZ588_正交太阳与九道首宿实际输出_chatgpt.json","原始证据/GZ589_九道整环与L492实际输出_chatgpt.json","工具/研究资产_chatgpt/publications/historical-civil-slice-20261204/report.json","原始证据/GZ583_纪元月离二十八行电子原表结构化_chatgpt.json"];
console.log(JSON.stringify(research(...paths.map(p=>JSON.parse(readFileSync(p,'utf8')))),null,2));
