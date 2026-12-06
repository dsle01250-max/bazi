import {readFileSync} from 'node:fs';
function exp(old){
const r=Math.PI/180,sec=3600/r,R=550505,B=117315;const mod=(x,p)=>((x%p)+p)%p;
const a=D=>{let x=R+B*Math.cos(2*D*r),y=B*Math.sin(2*D*r);return {angle:Math.atan2(y,x)*sec,radius:Math.hypot(x,y)}};
const f=(M,e)=>{let u=M*r,p=Math.atan2(e*Math.sin(u),1+e*Math.cos(u)),q=Math.atan2(e*Math.sin(u-p),1+e*Math.cos(u-p)),V=u-p-q;let z=Math.atan2(Math.sqrt(1-e*e)*Math.sin(V),Math.cos(V));let simple=u-2*p;return {native:(z-u)*sec,simple:(Math.atan2(Math.sqrt(1-e*e)*Math.sin(simple),Math.cos(simple))-u)*sec,p:p*sec,q:q*sec}};
const n=D=>Math.atan2(1.5*Math.sin(2*D*r),57.5+1.5*Math.cos(2*D*r))*sec;
const aRows=[106+10/60,106.25,106+20/60].map(D=>({D,...a(D)}));
const cells=[108+40/60,108+50/60].flatMap(M=>[433190,550505].map(E=>({M,E,...f(M,E/1e7)})));
const actual=f(108+43/60,455941/1e7);
const node=[242+40/60,242+46/60,242+50/60].map(D=>({D,angle:n(D)}));
let stats={count:0,maxSimple:0,maxFixed:0,maxLinear:0,witnessSimple:null,witnessFixed:null,witnessLinear:null,inverseMax:0,singular:[]};
for(let d=0;d<1800;d++){let D=d/10,v=a(D),angle=v.angle/sec,inv=mod(Math.atan2(v.radius*Math.sin(angle),v.radius*Math.cos(angle)-R)/r/2,180);let err=Math.abs(inv-D);stats.inverseMax=Math.max(stats.inverseMax,Math.min(err,180-err));if(d%900===0)stats.singular.push({D,...v});for(let m=0;m<=1800;m++){let M=m/10,x=f(M,v.radius/1e7),fixed=f(M,R/1e7).native;let lo=v.radius<R?R-B:R,hi=lo+B,t=(v.radius-lo)/B,lin=(1-t)*f(M,lo/1e7).native+t*f(M,hi/1e7).native;for(let [key,e] of [["Simple",Math.abs(x.native-x.simple)],["Fixed",Math.abs(x.native-fixed)],["Linear",Math.abs(x.native-lin)]])if(e>stats["max"+key]){stats["max"+key]=e;stats["witness"+key]={D,M,E:v.radius,native:x.native,simple:x.simple,fixed,lin}}stats.count++}}
const checks=[Math.round(aRows[0].angle)===-28490,Math.round(aRows[2].angle)===-28725,Math.round(aRows[0].radius)===455720,Math.round(aRows[2].radius)===456163,Math.round(aRows[1].radius)===455941,Math.round(aRows[1].angle)===-28608,cells.every((x,i)=>Math.round(x.native)===[-17211,-21963,-17197,-21946][i]),Math.round(node[0].angle)===4456,Math.round(node[2].angle)===4438,Math.abs(actual.native+old.initial)<3,stats.inverseMax<1e-8,stats.count===3241800,stats.maxSimple>100,stats.maxFixed>1000];if(!checks.every(Boolean))throw Error(JSON.stringify(checks));return {aRows,cells,actual,tableInitial:-old.initial,node,stats,checks}
}
const old=JSON.parse(readFileSync(new URL('../原始证据/GZ808_后编月离三年根与一平均异读及初均插值顺序实际输出_chatgpt.json',import.meta.url),'utf8'));console.log(JSON.stringify(exp(old),null,2));
