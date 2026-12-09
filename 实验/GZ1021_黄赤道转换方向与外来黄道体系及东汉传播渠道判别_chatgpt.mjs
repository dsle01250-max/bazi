// Conditional model; frozen GZ1018 vector, exact source blob 060902f9ea4e1f45bf7368dacce3383bbc359ca3
function experiment(names,cn){
const rad=Math.PI/180,c=Math.cos(23.5*rad),mod=x=>((x%360)+360)%360,dist=(a,b)=>Math.min(mod(b-a),mod(a-b)),f=l=>mod(Math.atan2(c*Math.sin(l*rad),Math.cos(l*rad))/rad),inv=a=>mod(Math.atan2(Math.sin(a*rad),c*Math.cos(a*rad))/rad);
const checks=[],ok=(n,v)=>{if(!v)throw Error(n);checks.push(n);};
const roundTripMax=Math.max(...Array.from({length:360},(_,i)=>dist(i+.25,inv(f(i+.25)))));
const tests=[{name:"洞元固定15",t:15},{name:"木气固定30",t:30}];
for(let i=0;i<names.length;i++)for(let j=i+1;j<names.length;j++)tests.push({name:names[i]+names[j]+"半径和候选",t:cn[i]+cn[j]});
function sample(offsets){return tests.map(({name,t})=>{let n=0,err=0,fp=0,fn=0,corrected=0,unitErr=0,examples=[];for(let k=0;k<360;k++){const a=k+.25;for(const offset of offsets){const b=mod(a+t+offset),d=dist(a,b),r=dist(f(a),f(b)),back=dist(inv(f(a)),inv(f(b))),truth=d<=t,wrong=r<=t;n++;err+=+(wrong!==truth);fp+=+(wrong&&!truth);fn+=+(!wrong&&truth);corrected+=+((back<=t)!==truth);unitErr+=+((d<=t*360/365.25)!==truth);if(wrong!==truth&&examples.length<3)examples.push({a,b,d,r,truth,wrong});}}return {name,t,n,err,fp,fn,corrected,unitErr,examples};});}
const original=sample([-1,-.5,-.25,.25,.5,1]);
const rows=sample([-1,-.5,-.25,-.1,.1,.25,.5,1]);
const counter=names.flatMap((a,i)=>names.slice(i+1).map((b,j)=>{let r=cn[i],s=cn[i+j+1];return {pair:a+b,min:Math.min(r,s),mean:(r+s)/2,max:Math.max(r,s),sum:r+s,fixed30:30,probe:(Math.max(r,s)+r+s)/2};}));
ok("roundtrip beta0",roundTripMax<1e-10);
ok("23 thresholds each 2880 samples",rows.length===23&&rows.every(r=>r.n===2880));
ok("correct transport invariant",rows.every(r=>r.corrected===0));
ok("wrong metric creates both errors",rows.every(r=>r.err>0&&r.fp>0&&r.fn>0));
ok("original grid did not resolve all degree-scale differences",original.some(r=>r.unitErr===0));
ok("refined grid resolves scale difference",rows.every(r=>r.unitErr>0));
ok("max versus sum distinguishable",counter.every(x=>x.probe>x.max&&x.probe<x.sum));
ok("fixed30 distinct from all distinct seven-planet radius sums",counter.every(x=>x.sum<30));
ok("frozen GZ1018 vector",names.length===7&&cn.join(",")==="15,12,9,9,9,7,7");
return {scope:"Synthetic beta=0 modern 23.5° obliquity; conditional near-boundary sample not population frequencies. 365.25-to-360 scale illustrative, not historically assigned to Dongyuan/Qianyuan. Sum assumes light values are radii, not historically proven. No ephemeris or historical artifact.",names,cn,roundTripMax,originalGrid:original,rows,counter,checks};
}
console.log(JSON.stringify(experiment(["日","月","木","火","土","金","水"],[15,12,9,9,9,7,7]),null,2));
