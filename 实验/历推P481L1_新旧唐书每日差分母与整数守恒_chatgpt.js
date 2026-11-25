// P481L1: old/new daily difference textual algebra and integer-stage conservation.
function audit(source){
const c=source.replace(/console\.log\(JSON\.stringify\(run\(\),null,2\)\);\s*$/,"return run();").replace("return {fields,keys,counts:","return {seq,cases,baseRows:base,allRows,branches,newCommon,pairs,counts:").replace("day=daily(mu,e.k,D,Math.round(e.t*760))","day=false").replace("relaxed=dailyRelax(mu,e.k,D,Math.round(e.t*760))","relaxed=false").replace("||baseStat.day!==1228||baseStat.relaxed!==1228","");
const z=new Function(c)(),{seq,cases,baseRows,allRows,branches}=z;
if(z.counts.truth!==186||z.counts.newPairs!==744||z.newCommon.filter(Boolean).length!==1492)throw Error("frozen");
const sum=a=>a.reduce((p,q)=>p+q,0),U=760,tol=1e-9,mod=(x,y)=>((x%y)+y)%y;
const names=["old","newMixed","newConsistent","literalNewHalfUnscaled"],grids=["phase","civil"];
function init(){return {n:0,zero:0,mae:0,max:0,negative:0,overCap:0,endMismatch:0,endMAE:0,endMax:0};}
function record(s,res,first,last,expected,sign){s.n++;s.zero+=+(Math.abs(res)<1e-8);s.mae+=Math.abs(res)/U;s.max=Math.max(s.max,Math.abs(res)/U);s.negative+=+(sign*first< -tol||sign*last< -tol);s.overCap+=+(Math.max(Math.abs(first),Math.abs(last))>2.5*U+tol);let e=Math.abs(last-expected)/U;s.endMismatch+=+(e>1e-8);s.endMAE+=e;s.endMax=Math.max(s.endMax,e);}
function done(s){for(let k of ["mae","endMAE"])s[k]=s.n?s[k]/s.n:null;return s;}
function variants(D,V,q,h=1){let M=V/D*U,old=q/h,news=old*(D-1)/D;return [[old,old],[news,old],[news,news],[news,q]] .map(([s,b])=>({s,first:M-b*(D-1)/2,expected:M+b*(D-1)/2}));}
// For integer D, exact BigInt residual for mixed formula = -q*(D-1)/(2*h) ticks.
// Verify nominal and all integer moving stages using rational algebra, no rounding.
function exact(D,V,q,h=1){let n=BigInt(D),w=BigInt(V),s=BigInt(q),k=BigInt(h);let den=2n*k*n,mean=2n*k*w,old=mean-s*n*(n-1n),scaled=mean-s*(n-1n)*(n-1n);let oldSum=n*old+s*n*n*(n-1n),mixedSum=n*old+s*n*(n-1n)*(n-1n),scaledSum=n*scaled+s*n*(n-1n)*(n-1n);if(oldSum!==w*den||scaledSum!==w*den||mixedSum-w*den!==-s*n*(n-1n))throw Error("exact identity");}
const nominal=[];
for(let [D,V,q,h] of [[12,17*U,-50,1],[6,4*U,-76,1],[11,-6*U,-31,1],[16+715/U,33*U+715,22,1],[214,136*U,-4,9],[60,25*U,-4,1],[43,-(5*U+369),-11,6]]){
 if(Number.isInteger(D))exact(D,V,q,h);
 let a=variants(D,V,q,h).map(o=>({daily:o.s,first:o.first,last:o.first+(D-1)*o.s,declaredLast:o.expected,formalResidual:(D*(o.first+(D-1)*o.s/2)-V)/U}));nominal.push({D,V:V/U,q,h,variants:Object.fromEntries(names.map((k,i)=>[k,a[i]]))});
}
let stats=[],exactN=0,fracN=0;
for(let rows of [baseRows,...allRows]){
 let s={integer:Object.fromEntries(names.map(k=>[k,init()])),phase:Object.fromEntries(names.map(k=>[k,init()])),civil:Object.fromEntries(names.map(k=>[k,init()])),integerHalf:Object.fromEntries(names.map(k=>[k,{n:0,allConserve:0,allDirection:0,allCap:0}])),sample:null,frac:0};
 for(let i=0;i<cases.length;i++){
  let r=rows[i],e=seq[cases[i].i],start=Math.round(e.t*U),integerAll=true,pass=names.map(()=>({conserve:true,dir:true,cap:true}));
  for(let j=0;j<6;j++){
   let d=r.D[j],v=r.V[j],q=e.k[j],D=d/U,sg=Math.sign(v)||1;
   if(d===0||v===0||q===0){start+=d;continue;}
   let a=variants(D,v,q);
   if(d%U===0){
    exact(D,v,q);exactN++;
    for(let [k,o] of a.entries()){let last=o.first+(D-1)*o.s,res=D*(o.first+last)/2-v;record(s.integer[names[k]],res,o.first,last,o.expected,sg);pass[k].conserve&&=Math.abs(res)<1e-8;pass[k].dir&&=sg*o.first>=-tol&&sg*last>=-tol;pass[k].cap&&=Math.max(Math.abs(o.first),Math.abs(last))<=2.5*U+tol;}
   }else{integerAll=false;fracN++;s.frac++;}
   // Full ancient fractional-day processing not established. Keep explicit weighted-day diagnostic.
   for(let kind of grids){let rem=d,phase=kind==="phase"?0:mod(start,U),S=0,n=0;while(rem>0){let w=Math.min(rem,U-phase);S+=n*w;rem-=w;phase=0;n++;}
    for(let [k,o] of a.entries()){let last=o.first+(n-1)*o.s,res=(o.first*d+o.s*S)/U-v;record(s[kind][names[k]],res,o.first,last,o.expected,sg);}
   }
   start+=d;
  }
  if(integerAll)for(let [k,p] of pass.entries()){let g=s.integerHalf[names[k]];g.n++;g.allConserve+=+p.conserve;g.allDirection+=+p.dir;g.allCap+=+p.cap;}
 }
 for(let k of ["integer","phase","civil"])for(let n of names)done(s[k][n]);stats.push(s);
}
let range={};for(let grid of ["integer","phase","civil","integerHalf"]){range[grid]={};for(let n of names){range[grid][n]={};for(let k of Object.keys(stats[0][grid][n])){let a=stats.slice(1).map(s=>s[grid][n][k]).filter(Number.isFinite);range[grid][n][k]=a.length?[Math.min(...a),Math.max(...a)]:null;}}}
return {counts:z.counts,names,nominal,exactN,fracN,base:stats[0],range,stats,labels:branches.map(x=>x.label)};
}

console.log(JSON.stringify(audit(require('fs').readFileSync(process.argv[2],'utf8')),null,2));
