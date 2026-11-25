// P481D actual V8 core. P479B1 frozen d4ae605b4f345152b7f598c1698abed303e5b8db; standalone CLI NOT_RUN. Independent interval projection, daily flags bypassed.
function audit(source){
const c=source.replace(/console\.log\(JSON\.stringify\(run\(\),null,2\)\);\s*$/,"return run();").replace("return {fields,keys,counts:","return {seq,cases,baseRows:base,allRows,branches,newCommon,pairs,counts:").replace("day=daily(mu,e.k,D,Math.round(e.t*760))","day=false").replace("relaxed=dailyRelax(mu,e.k,D,Math.round(e.t*760))","relaxed=false").replace("||baseStat.day!==1228||baseStat.relaxed!==1228","");
const z=new Function(c)(),{seq,cases,baseRows,allRows,branches}=z;
if(z.counts.truth!==186||z.counts.newPairs!==744||z.newCommon.filter(Boolean).length!==1492)throw Error("frozen");
const sum=a=>a.reduce((p,q)=>p+q,0),mod=(x,y)=>((x%y)+y)%y,tol=1e-10;
const caps=[1.5,2,2.25,2.5,3,4,8,16],models=[baseRows,...allRows],keys=[];
for(let lo of [724,820])for(let mode of ["raw","F","R","P"])keys.push({lo,mode});
const ix=keys.map(({lo,mode})=>cases.map((c,i)=>c.lo===lo&&c.mode===mode&&z.newCommon[i]?i:-1).filter(i=>i>=0));
function prep(row,c,kind){
 let e=seq[c.i],start=Math.round(e.t*760),out=[];
 for(let j=0;j<6;j++){let d=row.D[j],v=row.V[j],m=d?v/d:0,k=e.k[j],r=d,phase=kind==="civil"?mod(start,760):0;
 let first=Math.min(r,760-phase);r-=first;
 let last=r>0?(r%760||760):first;let single=r===0;start+=d;
 out.push({m:Math.abs(m),sign:Math.sign(m)||1,dir:k*Math.sign(m),s:d?first/d:0,t:d?last/d:0,fixed:!d||!m||!k||single});
 }return out;
}
// Project the feasible input interval onto the output interval, in positive-magnitude coordinates.
function project(l,h,o,C,rev=false){
 let {m,sign,dir,s,t,fixed}=o;if(rev){[s,t]=[t,s];dir=-dir;}
 if(sign<0)[l,h]=[-h,-l];l=Math.max(l,0);h=Math.min(h,C);
 if(l>h+tol||m>C+tol)return null;
 if(fixed){if(m<l-tol||m>h+tol)return null;return [sign*m,sign*m];}
 let a,b;
 if(dir>0){h=Math.min(h,m);if(l>h+tol)return null;a=Math.max(m,(m-s*h)/(1-s));b=Math.min(C,(m-(1-t)*l)/t);}
 else{l=Math.max(l,m);if(l>h+tol)return null;a=Math.max(0,(m-(1-t)*h)/t);b=Math.min(m,(m-s*l)/(1-s));}
 if(a>b+tol)return null;if(a>b)a=b=(a+b)/2;
 return sign<0?[-b,-a]:[a,b];
}
function forward(st,C,rev=false){let l=-C,h=C,out=[[l,h]];for(let j=0;j<6;j++){let v=project(l,h,st[rev?5-j:j],C,rev);if(!v)return null;[l,h]=v;out.push(v);}return out;}
function feasible(st,C){let l=-C,h=C;for(let o of st){let v=project(l,h,o,C);if(!v)return false;[l,h]=v;}return true;}
function mincap(st){if(!feasible(st,16))return null;let l=0,h=16;for(let k=0;k<20;k++){let m=(l+h)/2;if(feasible(st,m))h=m;else l=m;}return h;}
function bounds(st,C){let a=forward(st,C),b=forward(st,C,true);if(!a||!b)return null;b.reverse();return a.map((v,i)=>[Math.max(v[0],b[i][0]),Math.min(v[1],b[i][1])]);}
const range=a=>[Math.min(...a),Math.max(...a)],quant=(a,p)=>{let s=a.slice().sort((a,b)=>a-b);return s[Math.floor(p*(s.length-1))]??null;};
let out={},sample;
for(let kind of ["phase","civil"]){
 let counts=[],minstats=[],common=caps.map(()=>z.newCommon.slice()),baseOK=null,pairTotals=[],maxEndWidths=[];
 for(let [mi,rows] of models.entries()){
 let per=keys.map(()=>caps.map(()=>0)),minima=[],oks=caps.map(()=>[]),masks=keys.map(()=>[]),endpoint={n:0,loose:0,forcedAbove225:0},rawMin=[];
 for(let [g,ids] of ix.entries())for(let i of ids){
 let st=prep(rows[i],cases[i],kind),mc=mincap(st);if(mc!==null){minima.push(mc);masks[g].push(mc);if(cases[i].mode==="raw")rawMin.push(mc);}
 for(let [j,C] of caps.entries()){let ok=feasible(st,C);oks[j][i]=ok;if(ok)per[g][j]++;else common[j][i]=false;}
 if(mi===0&&mc!==null){let b=bounds(st,16);if(!b||b.some(v=>v[0]>v[1]+1e-7))throw Error("global bounds");endpoint.n++;let ext=seq[cases[i].i].ty?b[0]:b[6];let minAbs=ext[0]<=0&&ext[1]>=0?0:Math.min(Math.abs(ext[0]),Math.abs(ext[1])),maxAbs=Math.max(...ext.map(Math.abs));if(maxAbs-minAbs>1e-8)endpoint.loose++;if(minAbs>2.25+tol)endpoint.forcedAbove225++;
 if(kind==="civil"&&cases[i].mode==="raw"&&cases[i].i===19)sample={case:cases[i],st,minCap:mc,at16:b,at225:bounds(st,2.25),atMin:bounds(st,mc)};
 }
 }
 counts.push(per);minstats.push({n:minima.length,q:[0,.25,.5,.75,.9,1].map(p=>quant(minima,p)),rawN:rawMin.length,rawQ:[0,.5,.9,1].map(p=>quant(rawMin,p)),group:masks.map(a=>({n:a.length,q:[0,.5,.9,1].map(p=>quant(a,p))})),endpoint:mi===0?endpoint:null});
 if(mi===0)baseOK=oks;
 pairTotals.push(caps.map((_,j)=>{let p=z.pairs.filter(p=>oks[j][p.j]&&oks[j][p.k]&&baseOK[j][p.j]&&baseOK[j][p.k]);return [p.length,new Set(p.map(v=>v.lo+"/"+v.i)).size];}));
 }
 let total=counts.map(a=>caps.map((_,j)=>sum(a.map(v=>v[j]))));
 let expected=kind==="phase"?1097:1228;if(total[0].at(-1)!==expected)throw Error("P481C regression "+kind+" "+total[0].at(-1));
 out[kind]={base:total[0],branchRanges:caps.map((_,j)=>range(total.slice(1).map(v=>v[j]))),common:caps.map((_,j)=>{let p=z.pairs.filter(p=>common[j][p.j]&&common[j][p.k]);return [common[j].filter(Boolean).length,p.length];}),basePairs:pairTotals[0],pairedRanges:caps.map((_,j)=>[range(pairTotals.slice(1).map(v=>v[j][0])),range(pairTotals.slice(1).map(v=>v[j][1]))]),baseMin:minstats[0],groups:keys.map((k,g)=>({...k,n:ix[g].length,base:counts[0][g],branchRanges:caps.map((_,j)=>range(counts.slice(1).map(v=>v[g][j])))})),branches:counts.slice(1).map((v,j)=>({counts:v,min:minstats[j+1],pairs:pairTotals[j+1]}))};
}
return {caps,capUnits:"ancient degree/day",minCapResolution:16/2**20,keys,labels:branches.map(b=>b.label),out,sample};
}
console.log(JSON.stringify(audit(require('fs').readFileSync(process.argv[2],'utf8')),null,2));
