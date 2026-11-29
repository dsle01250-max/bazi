const calc=()=>{
const mod=(x,n)=>(x%n+n)%n;
const a=[..."虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸角亢氐房心尾箕斗女"],p=[..."翼角氐心箕女室娄昴觜鬼星"],q=[..."室奎胃毕参鬼张角氐心斗虚"];
const byFull=(m,d)=>a[mod(a.indexOf(p[m-1])+d-15,27)],byNew=(m,d)=>a[mod(a.indexOf(q[m-1])+d-1,27)];
const grid=Array.from({length:12},(_,i)=>({m:i+1,full:p[i],newFromFull:byFull(i+1,1),newNAOJ:q[i],day30:byFull(i+1,30),matches:Array.from({length:30},(_,j)=>byFull(i+1,j+1)===byNew(i+1,j+1)).filter(Boolean).length}));
const boundaries=grid.flatMap(({m})=>[29,30].map(L=>({m,L,from:byFull(m,L),to:byFull(m%12+1,1),jump:mod(a.indexOf(byFull(m%12+1,1))-a.indexOf(byFull(m,L)),27)})));
const yuan=Array.from({length:12},(_,b)=>[0,1].map(f=>{const sign=b%2===f?1:-1;return {b,sex:f,sign,JP:mod(b+sign+6,12),CN:mod(b+6+sign,12)}})).flat();
const J=2127595,e16=1962169,e18=1962171;
return {grid,totalMatch:grid.reduce((n,v)=>n+v.matches,0),boundaryJumpCounts:Object.fromEntries([...new Set(boundaries.map(v=>v.jump))].map(k=>[k,boundaries.filter(v=>v.jump===k).length])),boundaries,examples:{P4071:byFull(9,9),Japan:byFull(12,25),JapanAdjacent:byFull(12,24),JapanDay30:byFull(12,30)},japan:{J,delta16:J-e16,delta18:J-e18,inclusive16:J-e16+1,inclusive18:J-e18+1,residualOrdinary:165428-(J-e16),residualInclusive:165428-(J-e16+1)},yuan,formalMatches:yuan.filter(v=>v.JP===v.CN).length};
};
console.log(JSON.stringify(calc(),null,2));
