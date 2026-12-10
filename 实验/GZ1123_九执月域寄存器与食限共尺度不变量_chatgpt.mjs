function run(d,c){
const R=3438,K=43041;const J=x=>{let q=Math.floor(x/225);return q===24?c[q]:c[q]+Math.floor(x%225*d[q]/225)};
const shifts=[77,71,61,47,30,10].map(x=>Math.floor(x*9/10));const Ms=[...new Set(shifts.flatMap(s=>[790-s,790+s]))].sort((a,b)=>a-b);
const q51=[];for(let m=1;m<=1000;m++)if(Math.floor(K/m)===51)q51.push(m);
const C=1/49+5/96,crit=K*C/4,critTotal=K*(5/96-1/49)/4;
const rows=Ms.map(M=>{let Q=Math.floor(K/M),a=2*M/49,b=5*M/48,half=(a+b)/2;let a60=Math.floor(60*a),b60=Math.floor(60*b),H=(a60+b60)/2;let maxB=0,changed=0,first=null,ends=[-1,-1,-1],totalEnds=[-1,-1,-1],screenMiss=0;for(let x=0;x<=900;x++){const j=J(x),exact=4*j*M/K,staged=4*j/Q,physical60=Math.floor(staged*60);let flags=[exact<=half,staged<=half,physical60<=H];flags.forEach((v,i)=>{if(v)ends[i]=x});[exact<=(b-a)/2,staged<=(b-a)/2,physical60<=(b60-a60)/2].forEach((v,i)=>{if(v)totalEnds[i]=x});if(flags[0]!==flags[2]){changed++;if(first===null)first=x}if(x>720&&flags[2])screenMiss++;maxB=Math.max(maxB,staged-exact)}return {M,Q,a,b,half,peakExact:4*R*M/K,peakStaged:4*R/Q,ends,totalEnds,changed,first,screenMiss,maxB}});
const refM=790,refDia=2*refM/49,refShadow=5*refM/48,refPeak=4*R*refM/K;
const checks=[Ms.length===12,q51[0]===828,q51.at(-1)===843,Ms.filter(M=>q51.includes(M)).join(",")==="832",rows.every(r=>r.ends[0]===788),rows.every(r=>r.totalEnds[0]===341),rows.some(r=>r.changed>0),refDia>30&&refDia<35,rows.every(r=>r.peakExact<270||r.M>845)];
return {shifts,Ms,q51,C,crit,critTotal,rows,refDia,refShadow,refPeak,checks,passed:checks.filter(Boolean).length};}
import {readFileSync} from 'node:fs';
const {indianD,reconstructedC}=JSON.parse(readFileSync(new URL('../原始证据/GZ1122_九执间量表双编码接缝与整数除法竞争实际输出_chatgpt.json',import.meta.url),'utf8'));
const out=run(indianD,reconstructedC);if(out.passed!==9)throw Error("assertion failure");console.log(JSON.stringify({...out,sum:out.rows.reduce((a,r)=>a+r.changed,0),miss:out.rows.reduce((a,r)=>a+r.screenMiss,0),reusedBlob:"d314b8395bbf6306f228959339ed7151182c65cd"},null,2));
