// GZ588 standalone research. Run at repo root.
import {readFileSync} from 'node:fs';
function research(report,node){
 const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a};
 const q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b}const g=gcd(a,b);return[a/g,b/g]};
 const parse=s=>q(...s.split("/").map(BigInt)),add=(a,b)=>q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>add(a,[-b[0],b[1]]),mul=(a,b)=>q(a[0]*b[0],a[1]*b[1]),div=(a,b)=>q(a[0]*b[1],a[1]*b[0]),cmp=(a,b)=>a[0]*b[1]-b[0]*a[1],abs=a=>a[0]<0n?[-a[0],a[1]]:a,fmt=a=>a[0]+"/"+a[1],num=a=>Number(a[0])/Number(a[1]),out=a=>({exact:fmt(a),decimal:num(a)}),eq=(a,b)=>cmp(a,b)===0n;
 const solar=report.execution.result.exactRing,C=parse(solar.cycle),W=parse(solar.winterAnchor),Q=div(C,q(4)),summer=add(W,mul(q(2),Q)),spring=add(W,Q),autumn=add(W,mul(q(3),Q)),edges=solar.hostEdges.map(parse),moon=parse(node.result[0].L.exact),m=parse(node.result[0].within.exact),D=q(7290),a=div(parse(node.flatRemainder.exact),D),g=(x,y)=>div(mul(sub(q(101),x),y),q(2000));
 const locate=z=>{const j=edges.findIndex((e,i)=>i>0&&cmp(z,e)<0)-1;if(j<0)throw Error("out of ring");return {index:j,within:sub(z,edges[j]),width:sub(edges[j+1],edges[j])}};
 const Km=mul(q(9,8),sub(q(1),div(abs(sub(moon,autumn)),Q))),KmPrinted=mul(q(9,8),sub(q(1),div(abs(sub(moon,autumn)),q(913109,10000))));
 const rows=solar.rows.map(r=>{
 const prev=r.days[1],B=parse(prev.midnightUnwrapped),rate=parse(prev.rate),step=parse(prev.step),Bnew=add(B,rate),rateNew=add(rate,step),flat=add(B,mul(a,rate));
 if(prev.day!==node.flatJDN||prev.day+1!==node.result[0].correctedJDN||prev.day+1>=prev.nextAnchorDay)throw Error("not same qi next day");
 const off=q(prev.offset+1),anchor=parse(prev.anchor),slope=parse(prev.firstSlope),closed=add(add(anchor,mul(off,slope)),mul(step,div(mul(off,sub(off,q(1))),q(2))));
 if(!eq(closed,Bnew)||!eq(add(slope,mul(off,step)),rateNew))throw Error("same-qi recurrence mismatch");
 const cases=node.result.map(n=>{
 const b=div(sub(sub(parse(node.flatRemainder.exact),parse(n.P.exact)),D),D),S=add(Bnew,mul(b,rateNew)),loc=locate(S),x=loc.within,flatLoc=locate(flat),Ksun=mul(q(-7,8),sub(q(1),div(abs(sub(S,spring)),Q)));
 const G=g(x,m),N=add(m,mul(Km,G)),Nflat=add(m,mul(Km,g(flatLoc.within,m))),Nself=add(m,mul(Km,g(m,m))),Nabs=add(m,mul(Km,g(S,m))),NsunClass=add(m,mul(Ksun,G)),yCompatible=div(mul(sub(q(101),m),m),sub(q(101),x)),expected=sub(mul(Km,g(x,m)),mul(Km,g(flatLoc.within,m)));
 const extrap=add(B,mul(add(q(1),b),rate)),leak=sub(S,extrap);
 const closure=sub(N,Nself);
 if(!eq(leak,mul(b,step))||!eq(sub(N,Nflat),expected)||!eq(closure,mul(Km,sub(G,g(m,m))))||!eq(g(x,yCompatible),g(m,m)))throw Error("identity failed");
 if(!(cmp(S,summer)<0n&&cmp(moon,summer)>0n&&loc.index===14&&flatLoc.index===14))throw Error("season or host changed");
 return {name:n.name,fraction:out(b),solar:out(S),solarWithin:out(x),solarIndex:loc.index,flatSolar:out(flat),flatWithin:out(flatLoc.within),actualSolarMovement:out(sub(S,flat)),oldDayExtrapolationLeak:out(leak),KsunSeasonNegativeControl:out(Ksun),Glocal:out(G),Nlocal:out(N),Nflat:out(Nflat),Nself:out(Nself),NabsoluteXNegativeControl:out(Nabs),NsunSeasonNegativeControl:out(NsunClass),flatToCorrectedN:out(sub(N,Nflat)),closureResidual:out(closure),yCompatible:out(yCompatible),printedQOnlyDeltaN:out(mul(sub(KmPrinted,Km),G))};
 });
 return {rateIndex:r.rateIndex,annual:r.annualRateAllocation,previousMidnight:out(B),previousRate:out(rate),newMidnight:out(Bnew),newRate:out(rateNew),step:out(step),cases,checks:{sameQiRecurrence:true,rateRecurrence:true,solarAndMoonOppositeSummerSides:true,sameLodge:true,leakIdentity:true,correctionIdentity:true,closureIdentity:true,compatibleMultiplierIdentity:true}};
 });
 return {scope:"E1 historical-date conditional continuous model, E2 electronic L488; not native integer or historical observation",previousDay:node.flatJDN,newDay:node.result[0].correctedJDN,summer:out(summer),spring:out(spring),autumn:out(autumn),quarter:out(Q),moon:out(moon),moonWithin:out(m),hostWidth:out(locate(moon).width),Kmoon:out(Km),KmoonPrintedQOnly:out(KmPrinted),rows};
}
const paths=["工具/研究资产_chatgpt/publications/historical-civil-slice-20261204/report.json","原始证据/GZ587_1135平交跨转日与正交实际输出_chatgpt.json"];
console.log(JSON.stringify(research(...paths.map(p=>JSON.parse(readFileSync(p,'utf8')))),null,2));
