// Frozen P479B1 blob d4ae605b4f345152b7f598c1698abed303e5b8db. V8 core executed, standalone Node CLI NOT_RUN. Daily feasibility bypassed.
function audit(source){
let code=source.replace(/console\.log\(JSON\.stringify\(run\(\),null,2\)\);\s*$/,"return run();").replace("return {fields,keys,counts:","return {seq,cases,baseRows:base,allRows,branches,pairs,metrics,oldCommon,newCommon,fields,keys,counts:").replace("day=daily(mu,e.k,D,Math.round(e.t*760))","day=false").replace("day=daily(mu,e.k,D,Math.round(e.t*760)),relaxed=dailyRelax(mu,e.k,D,Math.round(e.t*760))","day=false,relaxed=false").replace("relaxed=dailyRelax(mu,e.k,D,Math.round(e.t*760))","relaxed=false").replace("||baseStat.day!==1228||baseStat.relaxed!==1228","");
const cfgs=[["localLive",0,0,0,false],["allB",1,1,1,false],["allSolar",2,2,2,false],["TB",0,1,0,false],["LB",0,0,1,false],["TSolar",0,2,0,false],["LSolar",0,0,2,false],["crossRLive",0,0,0,true],["crossRB",1,0,0,true],["crossRSolar",2,0,0,true]];
function get(cfg){
 const [name,rs,ts,ls,cross]=cfg;
 const replacement=`function stage(i,order,solar,rsgn,hard){
 const e=seq[i],n=ns[i],D=e.D.slice(),V=e.V.slice(),{f,s,l,ty}=e,r=ty?0:5;
 const sd=solar==="oldSparse"?n.od:n.sd,sv=solar==="oldSparse"?n.ov:n.sv;
 const pi=ty?i-1:i+1,paired=pi>=0&&pi<seq.length&&seq[pi].ty!==ty;
 const j=${cross}&&paired?pi:i,pe=seq[j],pn=ns[j],pr=pe.ty?0:5,psv=solar==="oldSparse"?pn.ov:pn.sv;
 let seenS=false,spill=0,maxTRes=0;
 const dR=()=>pe.V[pr]-pn.V[pr]+((${rs}===2||(${rs}===0&&seenS))?psv[pr]:0);
 const dT=()=>${ts}===0?V[f]-n.V[f]:e.V[f]-n.V[f]+(${ts}===2?sv[f]:0);
 const dL=()=>${ls}===0?D[s]-n.D[s]:e.D[s]-n.D[s]+(${ls}===2?sd[s]:0);
 for(const op of order){
 if(op==="S"){for(let j=0;j<6;j++){D[j]+=sd[j];V[j]+=sv[j];}seenS=true;}
 if(op==="R")V[f]+=rsgn*2*dR();
 if(op==="T"){let before=D[s]+D[l],delta=dT();D[s]+=delta;if(D[s]<0){spill=-D[s];D[s]=0;D[l]-=spill;}maxTRes=Math.max(maxTRes,Math.abs(D[s]+D[l]-before-delta));}
 if(op==="L")V[l]+=dL();
 }
 let fastBefore=D[f];if(hard)D[f]=n.D[f];return {D,V,spill,maxTRes,fastBefore};
 }\n`;
 return new Function(code.slice(0,code.indexOf("function stage("))+replacement+code.slice(code.indexOf("function evaluate(c")) )();
}
let ref=get(cfgs[0]), common=ref.newCommon.slice(), old=ref.oldCommon.slice(), results=[];
const cols=[1,2,3,4,5],groups=(z,ps)=>{let b=ref.metrics(ref.baseRows,ps), a=z.allRows.map(v=>ref.metrics(v,ps)), prev=ref.allRows.map(v=>ref.metrics(v,ps)); return {n:ps.length,base:b.slice(1,6),range:cols.map(k=>a.length&&ps.length?[Math.min(...a.map(v=>v[k])),Math.max(...a.map(v=>v[k]))]:null),wins:cols.map(k=>ps.length?a.filter(v=>v[k]<b[k]-1e-10).length:0),vsPrev:cols.map(k=>ps.length?a.filter((v,j)=>v[k]<prev[j][k]-1e-10).length:0),joint:ps.length?a.filter(v=>cols.every(k=>v[k]<b[k]-1e-10)).length:0};};
let runs=[];
for(let cfg of cfgs){let z=cfg[0]==="localLive"?ref:get(cfg);common=common.map((v,i)=>v&&z.newCommon[i]);old=old.map((v,i)=>v&&z.oldCommon[i]);let ps=z.pairs.filter(p=>p.new);let g=[];for(let lo of [724,820])for(let mode of ["raw","F","R","P"])g.push({lo,mode,...groups(z,ps.filter(p=>p.lo===lo&&p.mode===mode))});results.push({cfg,half:z.newCommon.filter(Boolean).length,oldHalf:z.oldCommon.filter(Boolean).length,pairs:ps.length,unique:new Set(ps.map(p=>p.lo+"/"+p.i)).size,groups:g});runs.push(z);}
let cp=ref.pairs.filter(p=>common[p.j]&&common[p.k]);let op=ref.pairs.filter(p=>old[p.j]&&old[p.k]);for(let k=0;k<runs.length;k++){results[k].globalGroups=[];for(let lo of [724,820])for(let mode of ["raw","F","R","P"])results[k].globalGroups.push({lo,mode,...groups(runs[k],cp.filter(p=>p.lo===lo&&p.mode===mode))});}
let matched=ref.pairs.filter(p=>p.new).filter(p=>ref.seq[p.i-1].ty===0&&ref.seq[p.i].ty===1).length;
return {metricOrder:["left","right","midSpan","strict","arc"],matched,common:{half:common.filter(Boolean).length,oldHalf:old.filter(Boolean).length,pairs:cp.length,oldPairs:op.length,unique:new Set(cp.map(p=>p.lo+"/"+p.i)).size},results};
}
console.log(JSON.stringify(audit(require('fs').readFileSync(process.argv[2],'utf8')),null,2));
