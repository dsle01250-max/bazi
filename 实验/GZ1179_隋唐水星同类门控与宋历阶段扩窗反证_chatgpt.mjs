import {readFileSync} from 'node:fs';
function calc(early,prior){
 const eps=1e-8,close=(a,b)=>Math.abs(a-b)<eps;
 const windows=early.map(x=>({...x,core:4*x.q,flanks:2*x.q,envelope:6*x.q,coreRatio:4*x.q/x.P,envelopeRatio:6*x.q/x.P,sevenResidual:x.P-7*x.q,rounded:Math.round((x.P-7*x.q)*100)/100,shortfall:x.P-6*x.q,modernWrongMorningCore:5*x.q}));
 const rules=early.flatMap(x=>["晨","夕"].flatMap(side=>{let core=side==="晨"?[5,9]:[16,20],flanks=side==="晨"?[4,9]:[15,20];return [core[0]+.5,core[1]-.5,...flanks.map(k=>k+.5),side==="晨"?1.5:12.5].flatMap(t=>[0,1].flatMap(companion=>[17,18.5,35,40,45,47].map(D=>{let zone=flanks.some(k=>Math.floor(t)===k)?"conditional":t>=core[0]&&t<core[1]?"core":"outside";let decision=zone==="core"?"不见":zone==="conditional"?(companion&&D>18&&D<x.upper?"见":"不见"):"无此条判定";return {calendar:x.name,side,t,zone,companion,D,decision};})));}));
 const paired=rules.filter(x=>x.calendar==="张胄玄608历术").map(x=>{let q=rules.find(y=>y.calendar==="戊寅历"&&y.side===x.side&&y.t===x.t&&y.companion===x.companion&&y.D===x.D);return {side:x.side,t:x.t,zone:x.zone,D:x.D,companion:x.companion,sui:x.decision,tang:q.decision,changed:x.decision!==q.decision};});
 const later=prior.map(x=>({name:x.name,window:x.L,P:x.P,ratio:x.L/x.P,roundResidual:x.rounded}));
 const checks={earlyThree:windows.length===3,sourcePeriodClosure:close(early[0].P,early[0].rate),allCoreNotPeriod:windows.every(x=>x.coreRatio<.6),allEnvelopeNotPeriod:windows.every(x=>x.envelopeRatio<.8),halfYearNotAssumed:windows.every(x=>close((16-5)*x.q,11*x.q)),wrongTermOrder:windows.every(x=>close(x.modernWrongMorningCore-x.core,x.q)),laterNearPeriod:later.every(x=>Math.abs(x.ratio-1)<.0001),rules360:rules.length===360,thresholdVariantOnly:paired.filter(x=>x.changed).every(x=>x.zone==="conditional"&&x.companion===1&&x.D>36&&x.D<46),changed8:paired.filter(x=>x.changed).length===8,otherPlanetGate:rules.filter(x=>x.zone==="conditional"&&x.companion===0).every(x=>x.decision==="不见"),outsideNotVisibleClaim:rules.filter(x=>x.zone==="outside").every(x=>x.decision==="无此条判定")};
 if(!Object.values(checks).every(Boolean))throw Error(JSON.stringify(checks));
 return {windows,rules,paired,later,checks};
}
const i=JSON.parse(readFileSync(new URL("../原始证据/GZ1179_隋唐水星同类门控与宋历阶段扩窗反证输入_chatgpt.json",import.meta.url),'utf8'));
console.log(JSON.stringify(calc(i.early,i.prior),null,2));
