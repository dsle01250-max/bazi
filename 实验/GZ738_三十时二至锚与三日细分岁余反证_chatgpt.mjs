function experiment(){
 const mod=(x,m)=>((x%m)+m)%m, targets=[42,114,186,258,330], checks=[];
 function ok(name,v){if(!v)throw Error(name);checks.push(name)}
 function half(w,ts){
  let n=180/w,q=n/2,soilCells=new Set(Array.from({length:n},(_,i)=>i).filter(i=>i%q>=q-18/w)), counts={},extraHist=[0,0,0,0],joint=0,best=-1,witness=null,total=0,exact=0;
  for(let a=0;a<n;a++)for(let b=a;b<n;b++)for(let c=b;c<n;c++){
   let extra=Array(n).fill(0);for(let i of [a,b,c])extra[i]++;
   let t=0,edges=[0];for(let x of extra){t+=w+x;edges.push(t)}
   let bits=ts.map(x=>Number(edges.includes(x))).join(""), hits=bits.split("").reduce((s,x)=>s+Number(x),0);
   counts[bits]=(counts[bits]||0)+1;let se=[a,b,c].filter(i=>soilCells.has(i)).length;extraHist[se]++;total++;
   if(hits===ts.length){exact++;if(se===0)joint++}
   if(hits>best){best=hits;witness={extraCells:[a,b,c],edges,bits}}
  }
  return {w,n,targets:ts,total,counts,extraHist,best,exact,joint,witness};
 }
 const grids=[6,3].map(w=>{
  const A=half(w,targets.slice(0,2)),B=half(w,targets.slice(2).map(x=>x-183));
  let hist=Array(7).fill(0);for(let i=0;i<4;i++)for(let j=0;j<4;j++)hist[i+j]+=A.extraHist[i]*B.extraHist[j];
  return {w,A,B,pairs:A.total*B.total,allFive:A.exact*B.exact,allFiveAndSoil72:A.joint*B.joint,maxHits:A.best+B.best,soilMappedDaysHistogram:Object.fromEntries(hist.map((v,i)=>[72+i,v]))}
 });
 const g6=grids[0],g3=grids[1];
 ok("six day count",g6.A.total===4960&&g6.B.total===4960);
 ok("three day count",g3.A.total===37820&&g3.B.total===37820);
 ok("six day all five impossible",g6.allFive===0&&g6.maxHits===4);
 ok("three day all five possible",g3.allFive===23350194&&g3.maxHits===5);
 for(let g of grids){ok("histogram sums "+g.w,Object.values(g.soilMappedDaysHistogram).reduce((a,b)=>a+b,0)===g.pairs)}
 const uniform=[6,3].map(w=>({w,stepNumerator:61*w,stepDenominator:60,targetHits:targets.filter(t=>t*60%(61*w)===0),soilDurationNumerator:72*61,soilDurationDenominator:60}));
 ok("uniform neither hits",uniform.every(x=>x.targetHits.length===0));
 const days=targets.map((t,i)=>({t,sexagenaryIndex:mod(18+t,60),expected:12*i}));
 ok("named five anchors",days.every(x=>x.sexagenaryIndex===x.expected));
 const ideal=[36,108,180,252,324], tail=ideal.map(t=>t<180?t:t+3), diffs=targets.map((t,i)=>t-tail[i]);
 ok("tail mismatch",diffs.join()==="6,6,3,3,3");
 const end=targets[4]+72;
 return {scope:"Conditional 366-day integer model. 3 extra days allocated as nonnegative integer cell extensions in each 183-day half, not asserted historical rule. Four nominal quarter-tail soil masks are solstice-origin geometry controls, not actual seasonal dates.",checks,targets,days,solstice:{winter:0,summer:183,nextWinter:366,branchOffsets:[0,3,6]},ideal,tail,diffs,uniform,grids,explicitEnd:{day:end,index:mod(18+end,60),textNextGengZiIndex:36,minimumForwardGap:mod(36-(18+end),60)},soilUniform:73.2};
}
console.log(JSON.stringify(experiment(),null,2));
