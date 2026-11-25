// P481L3, frozen P479B1: algebraic diagnostic, not ancient reconstructed fractional-day rule.
function audit(source){
const c=source.replace(/console\.log\(JSON\.stringify\(run\(\),null,2\)\);\s*$/,"return run();").replace("return {fields,keys,counts:","return {seq,cases,baseRows:base,allRows,branches,newCommon,pairs,counts:").replace("day=daily(mu,e.k,D,Math.round(e.t*760))","day=false").replace("relaxed=dailyRelax(mu,e.k,D,Math.round(e.t*760))","relaxed=false").replace("||baseStat.day!==1228||baseStat.relaxed!==1228","");
const z=new Function(c)(),{seq,cases,baseRows,allRows,branches}=z;
if(z.counts.truth!==186||z.counts.newPairs!==744||z.newCommon.filter(Boolean).length!==1492||branches.length!==192)throw Error("frozen counts");
const U=760,mod=(x,y)=>((x%y)+y)%y;
const init=()=>({n:0,abs:0,max:0,bias:0,zero:0});
function add(a,v){a.n++;a.abs+=Math.abs(v);a.max=Math.max(a.max,Math.abs(v));a.bias+=v;a.zero+=+(Math.abs(v)<1e-10);}
function finish(a){return {n:a.n,mae:a.n?a.abs/a.n:null,max:a.max,bias:a.n?a.bias/a.n:null,zero:a.zero};}
const keys=["initialBoundary","phaseFullDayMean","civilFullDayMean","oldFirstVsOldIntegral","civilTotal","phaseTotal","halfCivilTotal"];
let exact=0,integerCivil=0,oneCell=0,short=0,maxCheck=0;
function evaluate(d,q,p){
 const D=d/U,s=q*(D-1)/D/U,old=q/U,r=Math.min(d,U-p)/U,L=d/U,phase=p/U;
 // Errors in ancient degrees: literal initial rate vs integral, phase-day average vs integral,
 // full civil-day mean (extended outside the stage), old daily-average first vs its own linear interpolation.
 const e0=-s*r*r/2,e1=s*r*(1-r)/2,e2=s*r*(1-2*phase-r)/2,eOld=old*r*(1-r)/2;
 // independent exact rational identity for first partial (all integer ticks)
 const n=BigInt(d),b=BigInt(q),w=BigInt(Math.min(d,U-p)),u=760n,P=BigInt(p);
 const den=2n*n*u*u*u;
 const k=b*(n-u);
 const integralSlope=k*w*(w-n),initialSlope=-k*w*n;
 const phaseMidSlope=k*w*(u-n),civilMidSlope=k*w*(u-2n*P-n);
 if(initialSlope-integralSlope!==-k*w*w||phaseMidSlope-integralSlope!==k*w*(u-w)||civilMidSlope-integralSlope!==k*w*(u-2n*P-w))throw Error("rational");
 const check=Number(initialSlope-integralSlope)/Number(den);
 maxCheck=Math.max(maxCheck,Math.abs(e0-check));exact++;
 const last=mod(p+d,U)/U;
 let civil;
 if(d<=U-p){civil=e2;oneCell++;}
 else civil=s*(last*(1-last)-phase*(1-phase))/2;
 const z=mod(d,U)/U,phaseTotal=s*z*(1-z)/2;
 if(d%U===0){if(Math.abs(civil)>1e-10)throw Error("integer civil cancellation");integerCivil++;}
 if(d<U)short++;
 return [e0,e1,e2,eOld,civil,phaseTotal];
}
const stats=[];
for(const rows of [baseRows,...allRows]){
 const g=Object.fromEntries(["allStages","firstStage","rawFirst724","rawFirst820"].map(k=>[k,Object.fromEntries(keys.map(x=>[x,init()]))]));
 for(let i=0;i<cases.length;i++){
 const r=rows[i],e=seq[cases[i].i],cc=cases[i];
 let start=Math.round(e.t*U),half=0;
 for(let j=0;j<6;j++){
  const d=r.D[j],v=r.V[j],q=e.k[j],p=mod(start,U);
  if(!Number.isInteger(d)||!Number.isInteger(v)||!Number.isInteger(q))throw Error("tick");
  if(d>0&&v!==0&&q!==0){
   const values=evaluate(d,q,p);half+=values[4];
   const groups=["allStages"];if(j===0){groups.push("firstStage");if(cc.mode==="raw")groups.push("rawFirst"+cc.lo);}
   for(const x of groups)for(let k=0;k<6;k++)add(g[x][keys[k]],values[k]);
  }
  start+=d;
 }
 add(g.allStages.halfCivilTotal,half);
 }
 stats.push(Object.fromEntries(Object.entries(g).map(([k,v])=>[k,Object.fromEntries(Object.entries(v).map(([a,b])=>[a,finish(b)]))])));
}
const range={};for(const group of Object.keys(stats[0])){range[group]={};for(const k of keys){range[group][k]={};for(const field of ["n","mae","max","bias","zero"]){const ar=stats.slice(1).map(x=>x[group][k][field]).filter(Number.isFinite);range[group][k][field]=ar.length?[Math.min(...ar),Math.max(...ar)]:null;}}}
return {counts:z.counts,exact,integerCivil,oneCell,short,maxCheck,base:stats[0],range,labels:branches.map(x=>x.label),stats};
}

console.log(JSON.stringify(audit(require('fs').readFileSync(process.argv[2],'utf8')),null,2));
