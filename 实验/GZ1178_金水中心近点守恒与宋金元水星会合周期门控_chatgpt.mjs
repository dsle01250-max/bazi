import {readFileSync} from 'node:fs';
function calc(qrows,calendars){
 const mod=x=>(x%360+360)%360,close=(a,b,t=1e-9)=>Math.abs(a-b)<t;
 const phase=(p,n)=>{const l=p==="ven"?137:112,u=360-l;return n<l?"夕见":n<180?"夕伏":n<u?"晨见":"晨伏"};
 const address=qrows.filter(x=>x.c!==180).flatMap(e=>[e.c,360-e.c].flatMap(c=>{let k=c<180?e.q:-e.q,edges=e.p==="ven"?[137,180,223]:[112,180,248];return edges.flatMap(edge=>[-.25,.25].map(offset=>{let n=edge+offset,C=mod(c-k),N=mod(n+k);return {p:e.p,c,n,q:e.q,C,N,invariant:mod(c+n),correctedInvariant:mod(C+N),uncorrectedPhase:phase(e.p,n),correctedPhase:phase(e.p,N),edge}}))}));
 const windows=calendars.map(x=>{let Y=24*x.q,L=7*x.q+9.35,R=x.P-7*x.q;return {...x,Y,L,residual:L-x.P,minutes:(L-x.P)*1440,required:R,rounded:Math.round(R*100)/100,morning:[2*x.q,9*x.q+9.35],evening:[14*x.q,21*x.q+9.35],wrongNativeUnit:x.name==="纪元历"?7*x.q+9+35/7290:x.name==="金大明历"?7*x.q+9+35/5230:7*x.q+9+35/10000}});
 const gates=windows.flatMap(w=>["晨留","夕疾"].flatMap(stage=>{let [lo,hi]=stage==="晨留"?w.morning:w.evening;return [lo-.0001,lo,lo+.0001,hi-.0001,hi,hi+.0001].flatMap(t=>[stage,stage==="晨留"?"夕疾":"晨留","合伏"].map(s=>({calendar:w.name,stage:s,t,lo,hi,targetStage:stage,blocked:s===stage&&t>=lo&&t<=hi})))}));
 const durations=[15,15,15,2,10,10,2,15,15,15],stage=["合伏","夕疾","夕迟","夕留","夕伏退","合伏退","晨留","晨迟","晨疾","晨伏"];let sum=0;const segments=stage.map((s,i)=>{const t=sum;sum+=durations[i];return {stage:s,start:t,end:sum}});
 const checks={qRows8:qrows.length===8,address72:address.length===72,sumInvariant:address.every(x=>close(x.invariant,x.correctedInvariant)),phaseChanges:address.some(x=>x.uncorrectedPhase!==x.correctedPhase),roundAll935:windows.every(w=>w.rounded===9.35),windowWithinHundredth:windows.every(w=>Math.abs(w.residual)<.01),unitCounterexample:windows.every(w=>Math.abs(w.wrongNativeUnit-w.P)>.3),halfYearPair:windows.every(w=>close(w.evening[0]-w.morning[0],w.Y/2)&&close(w.evening[1]-w.morning[1],w.Y/2)),gateBoundaries:gates.filter(g=>g.stage===g.targetStage).every(g=>g.blocked===(g.t>=g.lo&&g.t<=g.hi)),noOtherStage:gates.filter(g=>g.stage!==g.targetStage).every(g=>!g.blocked),nominal114:sum===114};
 if(!Object.values(checks).every(Boolean))throw Error(JSON.stringify(checks));
 return {qrows,address,windows,gates,segments,nominalPeriod:sum,periodGap:calendars[0].P-sum,changed:address.filter(x=>x.uncorrectedPhase!==x.correctedPhase).length,checks};
}
const i=JSON.parse(readFileSync(new URL("../原始证据/GZ1178_金水中心近点守恒与宋金元水星会合周期门控输入_chatgpt.json",import.meta.url),'utf8'));
console.log(JSON.stringify(calc(i.qrows,i.calendars),null,2));
