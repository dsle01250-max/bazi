// Frozen P479B1 blob d4ae605b4f345152b7f598c1698abed303e5b8db. V8 core executed; standalone CLI NOT_RUN. Daily feasibility bypassed.
function audit(source){
let code=source.replace(/console\.log\(JSON\.stringify\(run\(\),null,2\)\);\s*$/,"return run();").replace("return {fields,keys,counts:","return {seq,cases,baseRows:base,allRows,branches,pairs,metrics,oldCommon,newCommon,fields,keys,counts:").replace("day=daily(mu,e.k,D,Math.round(e.t*760))","day=false").replace("day=daily(mu,e.k,D,Math.round(e.t*760)),relaxed=dailyRelax(mu,e.k,D,Math.round(e.t*760))","day=false,relaxed=false").replace("relaxed=dailyRelax(mu,e.k,D,Math.round(e.t*760))","relaxed=false").replace("||baseStat.day!==1228||baseStat.relaxed!==1228","");
const needle="ns[i].ov[0]+=f;ns[j].od[5]+=f;";
const configs=[["original",0,0,false],["retF",1,0,false],["retG",0,1,false],["retFG",1,1,false],["stayFG",2,2,false],["retFGFull",1,1,true],["stayFGFull",2,2,true]];
function get(cfg){
const [name,cf,cg,full]=cfg;
const ext=`\nif(e.ty===1&&prev.ty===0){
const postR=e.t+sum(e.D.slice(0,e.s)),postS=e.t+sum(e.D.slice(0,e.s+1));
const preS=prev.t+sum(prev.D.slice(0,prev.s)),preR=prev.t+sum(prev.D.slice(0,5));
const ff=${cf}===0?f:sg*(sol(e.t)-sol(${cf}===1?postR:postS));
const gg=${cg}===0?g:${cg}===1?sg*(sol(preR)-sol(e.t)):sg*(sol(preS)-sol(preR));
const df=ff-f,dg=gg-g;
ns[i].sv[0]+=df;ns[j].sd[5]+=df;ns[j].sv[5]-=dg;
ns[i].ov[0]+=df;ns[j].od[5]+=df;
if(${full}){ns[i].sd[e.f]+=df;ns[j].sd[prev.f]-=dg;ns[i].sv[e.f]-=dg;}
}\n`;
if(!code.includes(needle))throw Error("source");
return new Function(code.replace(needle,needle+ext))();
}
let ref=get(configs[0]),common=ref.newCommon.slice(),old=ref.oldCommon.slice(),runs=[],results=[];
const cols=[1,2,3,4,5];
function groups(z,ps){
let b=ref.metrics(ref.baseRows,ps), own=z.metrics(z.baseRows,ps), a=z.allRows.map(v=>ref.metrics(v,ps)), prev=ref.allRows.map(v=>ref.metrics(v,ps));
let range=cols.map(k=>ps.length?[Math.min(...a.map(v=>v[k])),Math.max(...a.map(v=>v[k]))]:null);
return {n:ps.length,base:b.slice(1,6),ownBase:own.slice(1,6),range,wins:cols.map(k=>ps.length?a.filter(v=>v[k]<b[k]-1e-10).length:0),vsPrev:cols.map(k=>ps.length?a.filter((v,j)=>v[k]<prev[j][k]-1e-10).length:0),joint:ps.length?a.filter(v=>cols.every(k=>v[k]<b[k]-1e-10)).length:0,matchedOldNewJoint:ps.length?a.filter((v,j)=>cols.every(k=>v[k]<prev[j][k]-1e-10)).length:0};
}
for(let cfg of configs){let z=cfg[0]==="original"?ref:get(cfg);common=common.map((v,i)=>v&&z.newCommon[i]);old=old.map((v,i)=>v&&z.oldCommon[i]);let ps=z.pairs.filter(p=>p.new);let gs=[];for(let lo of [724,820])for(let mode of ["raw","F","R","P"])gs.push({lo,mode,...groups(z,ps.filter(p=>p.lo===lo&&p.mode===mode))});results.push({cfg,half:z.newCommon.filter(Boolean).length,oldHalf:z.oldCommon.filter(Boolean).length,pairs:ps.length,unique:new Set(ps.map(p=>p.lo+"/"+p.i)).size,groups:gs});runs.push(z);}
let cp=ref.pairs.filter(p=>common[p.j]&&common[p.k]),op=ref.pairs.filter(p=>old[p.j]&&old[p.k]);
for(let k=0;k<runs.length;k++){results[k].globalGroups=[];for(let lo of [724,820])for(let mode of ["raw","F","R","P"])results[k].globalGroups.push({lo,mode,...groups(runs[k],cp.filter(p=>p.lo===lo&&p.mode===mode))});}
return {metricOrder:["left","right","midSpan","strict","arc"],common:{half:common.filter(Boolean).length,oldHalf:old.filter(Boolean).length,pairs:cp.length,oldPairs:op.length,unique:new Set(cp.map(p=>p.lo+"/"+p.i)).size},results};
}
console.log(JSON.stringify(audit(require('fs').readFileSync(process.argv[2],'utf8')),null,2));
