// Derived from frozen P479B1 blob d4ae605b4f345152b7f598c1698abed303e5b8db. V8 core run; standalone Node CLI NOT_RUN.
function audit(source){
let code=source.replace(/console\.log\(JSON\.stringify\(run\(\),null,2\)\);\s*$/,"return run();").replace("return {fields,keys,counts:","return {seq,cases,allRows,branches,baseRows:base,oldCommon,newCommon,pairs,metrics,fields,keys,counts:");
const needle="ns[i].ov[0]+=f;ns[j].od[5]+=f;";
if(!code.includes(needle))throw Error("frozen source changed");
let variants=[["fCorrected","f"],["nextCorrected","sg*(sol(e.t)-sol(e.t+e.D[0]))"],["fNominal","sg*(sol(e.t)-sol(e.t+sum(ns[i].D.slice(0,e.f))))"],["nextNominal","sg*(sol(e.t)-sol(e.t+ns[i].D[0]))"]];
let runs=variants.map(([name,expr])=>({name,z:new Function(code.replace(needle,`let fo=${expr};ns[i].ov[0]+=fo;ns[j].od[5]+=fo;`))()}));
let ref=runs[0].z,base=ref.baseRows,mask=ref.cases.map((_,i)=>runs.every(({z})=>z.newCommon[i]&&z.baseRows[i].valid)),oldmask=ref.cases.map((_,i)=>runs.every(({z})=>z.oldCommon[i]));
let ps=ref.pairs.filter(t=>mask[t.j]&&mask[t.k]),ops=ref.pairs.filter(t=>oldmask[t.j]&&oldmask[t.k]);
let out={counts:runs.map(({name,z})=>[name,z.counts,z.newCommon.filter(Boolean).length,z.oldCommon.filter(Boolean).length]),intersection:[mask.filter(Boolean).length,oldmask.filter(Boolean).length,ps.length,ops.length],uniqueEvents:new Set(ps.map(t=>t.lo+"/"+t.i)).size,groups:[]};
if(out.intersection.join("/")!=="1487/591/739/5")throw Error("mask");
for(let lo of [724,820])for(let mode of ["raw","F","R","P"]){let g=ps.filter(t=>t.lo===lo&&t.mode===mode);let bm=ref.metrics(base,g), orig=ref.allRows.map(a=>ref.metrics(a,g));let o={lo,mode,n:g.length,base:bm.slice(1,6),variants:[]};
for(let {name,z} of runs){let a=z.allRows.slice(0,96).map(a=>ref.metrics(a,g));let orig96=orig.slice(0,96);let minmax=[1,2,3,4,5].map(k=>[Math.min(...a.map(v=>v[k])),Math.max(...a.map(v=>v[k]))]);let beatsL=[1,2,3,4,5].map(k=>a.filter(v=>v[k]<bm[k]-1e-10).length);let beatsOld=[1,2,3,4,5].map(k=>a.filter((v,i)=>v[k]<orig96[i][k]-1e-10).length);let both=a.filter((v,i)=>v[2]<orig96[i][2]-1e-10&&v[3]<orig96[i][3]-1e-10).length;o.variants.push({name,minmax,beatsL,beatsOld,both});}
out.groups.push(o)}
const phases=[["夕疾",12,17,-50],["夕迟",6,4,-76],["夕合前伏",11,-6,-31],["夕合后伏",11,-6,31],["晨迟",6,4,76],["晨疾",12,17,50]];
out.daily=phases.map(([name,n,v,q])=>{let m=v/n,step=q/760,first=m-(n-1)*step/2,last=m+(n-1)*step/2;let a=Array.from({length:n},(_,i)=>first+i*step),b=Array.from({length:n},(_,i)=>first+i*step*(n-1)/n);return {name,n,v,q,first,last,edge0:first-step/2,edge1:last+step/2,oldSum:a.reduce((x,y)=>x+y,0),newLiteralError:b.reduce((x,y)=>x+y,0)-v,exactLiteralResidual:[-(n-1)*q,1520]}});
return out;
}
console.log(JSON.stringify(audit(require('fs').readFileSync(process.argv[2],'utf8')),null,2));
