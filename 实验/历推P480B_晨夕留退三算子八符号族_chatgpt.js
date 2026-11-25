// P480B V8 core executed on frozen P479B1; standalone CLI NOT_RUN.
// Validity and event scores only; daily/dayRelax feasibility intentionally bypassed, do not use their flags.
function audit(source){
let c=source.replace(/console\.log\(JSON\.stringify\(run\(\),null,2\)\);\s*$/,"return run();").replace("return {fields,keys,counts:","return {seq,cases,baseRows:base,allRows,branches,pairs,metrics,oldCommon,newCommon,fields,keys,counts:").replace("day=daily(mu,e.k,D,Math.round(e.t*760))","day=false").replace("day=daily(mu,e.k,D,Math.round(e.t*760)),relaxed=dailyRelax(mu,e.k,D,Math.round(e.t*760))","day=false,relaxed=false").replace("relaxed=dailyRelax(mu,e.k,D,Math.round(e.t*760))","relaxed=false").replace("||baseStat.day!==1228||baseStat.relaxed!==1228","");
const get=mask=>new Function(c.replace("rsgn*2*(V[r]-n.V[r])",`rsgn*2*(V[r]-n.V[r])*(ty===1&&${!!(mask&1)}?-1:1)`).replace("delta=V[f]-n.V[f];D[s]+=delta",`delta=(V[f]-n.V[f])*(ty===1&&${!!(mask&2)}?-1:1);D[s]+=delta`).replace("V[l]+=D[s]-n.D[s]",`V[l]+=(D[s]-n.D[s])*(ty===1&&${!!(mask&4)}?-1:1)`))();
let ref=get(0), inter=ref.newCommon.slice(), old=ref.oldCommon.slice(), output=[];
for(let mask=0;mask<8;mask++){
let z=mask===0?ref:get(mask); inter=inter.map((v,i)=>v&&z.newCommon[i]);old=old.map((v,i)=>v&&z.oldCommon[i]);let groups=[];
for(let lo of [724,820])for(let mode of ["raw","F","R","P"]){
 let ps=z.pairs.filter(p=>p.lo===lo&&p.mode===mode&&p.new);let b=z.metrics(ref.baseRows,ps),a=z.allRows.map(v=>z.metrics(v,ps)),prev=ref.allRows.map(v=>z.metrics(v,ps));let cols=[1,2,3,4,5];groups.push({lo,mode,n:ps.length,base:b.slice(1,6),range:cols.map(k=>[Math.min(...a.map(v=>v[k])),Math.max(...a.map(v=>v[k]))]),wins:cols.map(k=>a.filter(v=>v[k]<b[k]-1e-10).length),vsPrev:cols.map(k=>a.filter((v,j)=>v[k]<prev[j][k]-1e-10).length),joint:a.filter(v=>cols.every(k=>v[k]<b[k]-1e-10)).length});
}
output.push({mask,half:z.newCommon.filter(Boolean).length,oldHalf:z.oldCommon.filter(Boolean).length,events:z.counts.newPairs,unique:new Set(z.pairs.filter(p=>p.new).map(p=>p.lo+"/"+p.i)).size,groups});
}
return {metricOrder:["left","right","midSpan","strict","arc"],output,common:{half:inter.filter(Boolean).length,oldHalf:old.filter(Boolean).length,pairs:ref.pairs.filter(p=>inter[p.j]&&inter[p.k]).length,oldPairs:ref.pairs.filter(p=>old[p.j]&&old[p.k]).length,types:[0,1].map(ty=>ref.cases.filter((v,i)=>inter[i]&&ref.seq[v.i].ty===ty).length)}};
}
console.log(JSON.stringify(audit(require('fs').readFileSync(process.argv[2],'utf8')),null,2));
