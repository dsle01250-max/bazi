// IR067: exact mean lunar lattice and independent solar anchor. No fitted phase.
const D=8400,Y=3068055,M=248057,V=30*D-M,N=y=>7070138+y-822,F=Math.floor,mod=(a,b)=>(a%b+b)%b;
const data=[{y:998,m:7,l:[30,30,29,30,30,29],anchor:[11,26],sy:999,k:0,obs:[[7,3],[9,6],[11,10]]},{y:999,m:7,l:[30,29,30,30,30,29],anchor:[11,7],sy:1000,k:0,obs:[[9,1],[11,4]]},{y:1000,m:1,l:[30,29,30,29,29,30],anchor:[2,9],sy:1000,k:6,obs:[[1,8],[3,12],[5,16]]},{y:1004,m:1,l:[29,30,29,30,30,29],anchor:[2,24],sy:1004,k:6,obs:[[1,8],[3,12],[5,16]]},{y:1005,m:1,l:[29,30,29,30,29,30],anchor:[2,5],sy:1005,k:6,obs:[[3,5],[5,9]],paperMissing:[[1,1]]}];
function duplicate(t){const f=mod(t,D);return f<V?F(t/D)+F(30*f/V):null}
function grid(t){const ds=Array.from({length:31},(_,k)=>F((30*t+k*M)/(30*D)));return ds.slice(1).filter((d,i)=>d===ds[i])}
function evaluate(r){
 const offset=([m,d])=>r.l.slice(0,m-r.m).reduce((a,b)=>a+b,0)+d-1,W=F((24*N(r.sy)*Y+r.k*Y)/(24*D)),lo=W-offset(r.anchor),hi=lo+r.l.reduce((a,b)=>a+b,0),dates=r.obs.map(offset);
 const label=x=>{let i=0;while(i<r.l.length&&x>=r.l[i]){x-=r.l[i];i++}return [r.m+i,x+1]};
 const abs=[],copy=[],months=[];
 for(let j=F(lo*D/M)-1;j<=F(hi*D/M)+1;j++){const d=duplicate(j*M);if(d!==null&&d>=lo&&d<hi)abs.push(d-lo)}
 for(let i=0;i<r.l.length;i++){const d=lo+offset([r.m+i,1]),j=Math.round(d*D/M),t=j*M,f=mod(t,D),s=F(t/D),v=f<V?F(30*f/V):null;if(v!==null&&d+v<hi)copy.push(d+v-lo);months.push({m:r.m+i,f,mean:s-lo,civil:d-lo,shift:d-s,v,abs:v===null?null:s+v-lo,copy:v===null?null:d+v-lo})}
 const score=p=>({matches:dates.filter(x=>p.includes(x)).length,extra:p.filter(x=>!dates.includes(x)).map(label),missing:dates.filter(x=>!p.includes(x)).map(label),predicted:p.map(label)});
 return {year:r.y,anchor:r.anchor,observed:r.obs,months,absolute:score(abs),ordinalCopy:score(copy),paperMissing:r.paperMissing??[]};
}
let exact=0,events=0,boundary=0;
for(let f=0;f<D;f++){const d=duplicate(f),g=grid(f);exact+=+(d===null?g.length===0:g.length===1&&g[0]===d);events+=+(d!==null);boundary+=+(d===29)}
const obs=data.map(evaluate),sum=(k)=>({matches:obs.reduce((s,r)=>s+r[k].matches,0),extras:obs.reduce((s,r)=>s+r[k].extra.length,0),missing:obs.reduce((s,r)=>s+r[k].missing.length,0)});
const joint={},gap={},day0=F(N(862)*Y/D),day1=F(N(1685)*Y/D);
const solarMiss=new Set(),lunarDup=new Set();
for(let y=862;y<=1684;y++){const t=N(y)*Y,base=F(t/D),r=mod(t,D)*360,ds=Array.from({length:361},(_,k)=>base+F((r+k*Y)/(360*D)));for(let k=0;k<360;k++)if(ds[k+1]-ds[k]===2)solarMiss.add(ds[k]+1)}
let last=null;
for(let j=F(day0*D/M)-1;j<=F(day1*D/M)+1;j++){const d=duplicate(j*M);if(d!==null&&d>=day0&&d<day1){lunarDup.add(d);if(last!==null)gap[d-last]=(gap[d-last]??0)+1;last=d}}
for(let d=day0;d<day1;d++){const key=(solarMiss.has(d)?'0':'1')+','+(lunarDup.has(d)?'2':'1');joint[key]=(joint[key]??0)+1}
const checks={all8400Phases:exact===D,threshold3943:events===V,allCivilMonthAlignmentWithin1:obs.every(r=>r.months.every(x=>Math.abs(x.shift)<=1)),absoluteAllRecorded:sum('absolute').missing===0,copyAllRecorded:sum('ordinalCopy').missing===0,copyNoExtra:sum('ordinalCopy').extras===0,holdoutDiscriminates:obs.slice(2).some(r=>JSON.stringify(r.absolute)!==JSON.stringify(r.ordinalCopy)),lunarGap62or63:Object.keys(gap).every(k=>['62','63'].includes(k)),solarMissMatchesIR066:solarMiss.size===4316,jointHasAllFour:Object.keys(joint).length===4,solarAndLunarCancelEverywhere:Object.keys(joint).every(k=>['0,2','1,1'].includes(k))};
console.log(JSON.stringify({scope:'mean lunar rank from reconstructed epoch; historical solar date anchors and observed civil month lengths external; ordinal copy is post-hoc hypothesis on 998, not actual shuo correction; 1000/1004/1005 added comparison; no blind test',D,Y,M,V,exact,events,boundary,obs,summary:{absolute:sum('absolute'),ordinalCopy:sum('ordinalCopy'),civilDays:day1-day0,solarMiss:solarMiss.size,lunarDup:lunarDup.size,solarRanks:day1-day0-solarMiss.size,lunarRanks:day1-day0+lunarDup.size,joint,gap},checks},null,2));
