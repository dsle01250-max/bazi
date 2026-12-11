// IR042. Hayanaratna 7.1, 7.2, 7.8. Angles in integer arcseconds, time in pala.
const A=(s,d,m=0,v=0)=>(s*30+d)*3600+m*60+v,D=(d,m=0,s=0)=>d*3600+m*60+s;
const C=360*3600,P=30*3600,sum=a=>a.reduce((x,y)=>x+y,0),mod=(x,n)=>(x%n+n)%n;
const src=[['Moon',1,15,14,10],['Asc',2,25,40,50],['Sun',3,10,25,40],['Mercury',4,2,48,20],['Venus',4,18,30,30],['Jupiter',6,8,25,45],['Saturn',8,25,50,55],['Mars',10,0,0,0]].map(([id,...x])=>({id,a:A(...x)}));
const printA=[D(54,17),D(48,32),D(17,41,48),D(26,51,12),D(18,50,36),D(59,54,18),D(92,54,12),D(40,58,54)];
const printY=[D(13,7,42),D(19,55,17),D(13,58,44),D(44,26,27),D(68,55,16),D(30,24,9),D(93,41,4),D(75,22,9)];
function schedule(xs,mode){
 const anchor=mode==='asc'?xs.find(x=>x.id==='Asc').a:0;
 const q=xs.map(({id,a})=>({id,x:mod(a-anchor,mode==='local'?P:C)})).sort((a,b)=>a.x-b.x);
 return q.map(({id,x},i)=>({id,weight:mode==='asc'?(i+1<q.length?q[i+1].x-x:C-x):x-(i?q[i-1].x:0)}));
}
function alloc(rows,T=C){let total=sum(rows.map(x=>x.weight));return rows.map(x=>({...x,days:T*x.weight/total/3600,pala:T*x.weight/total}));}
const abs=alloc(schedule(src,'absolute')),cyc=alloc(schedule(src,'asc')),local=alloc(schedule(src,'local'));
const wrongLast=A(2,24,39,45),statedTotal=A(13,14,23,25),statedK=53/60+24/3600+50/216000;
const yWeights=cyc.map(x=>x.id==='Moon'?{id:x.id,weight:wrongLast}:{id:x.id,weight:x.weight});
const ySum=sum(yWeights.map(x=>x.weight));
const yRows=yWeights.map((x,i)=>({id:x.id,weight:x.weight,actualCyclicWeight:cyc[i].weight,printedPala:printY[i],predPalaFromPrintedK:x.weight*statedK,deltaPala:x.weight*statedK-printY[i],normalizedActualPala:alloc(yWeights)[i].pala}));
const source71=[['Mercury',2,18,24,29,22,6],['Asc',8,53,2,83,44,27],['Sun',9,36,59,9,19,34],['Venus',16,36,26,89,0,25],['Jupiter',19,23,37,35,28,34],['Mars',19,57,8,7,6,44],['Saturn',21,57,3,25,26,46],['Moon',28,16,31,80,31,22]];
const ex71=source71.map(([id,d,m,s,pd,pm,ps])=>({id,a:D(d,m,s),print:D(pd,pm,ps)}));
const rows71=alloc(schedule(ex71,'local')).map((x,i)=>({...x,printedPala:ex71[i].print,exactMinusPrintedPala:x.pala-ex71[i].print,tableConstantMinusPrintedPala:x.weight*(12+43/60+55/3600)-ex71[i].print}));
function sub(rows,parent){const i=rows.findIndex(x=>x.id===parent),order=[...rows.slice(i),...rows.slice(0,i)];return alloc(order,rows[i].pala);}
const v=sub(rows71,'Venus'),vv=sub(v,'Venus'),vm=sub(v,'Moon');
const civil=365+15/60+31/3600+30/216000;
const printedParent=D(90,42,17)/3600,printedWeight=D(7,7,27),printedChild=22+51/60+13/3600+26/216000;
const rotated=src.map(x=>({...x,a:mod(x.a+P,C)})),single=src.map(x=>({...x,a:x.id==='Mercury'?mod(x.a+P,C):x.a}));
const mapweights=rs=>Object.fromEntries(rs.map(x=>[x.id,x.weight])),same=(a,b)=>Object.keys(a).every(k=>a[k]===b[k]);
const check={absolute8:abs.every((x,i)=>Math.abs(x.pala-printA[i])<1e-7),correctCyclic360:sum(cyc.map(x=>x.weight))===C,wrongLastMismatch:wrongLast!==cyc.at(-1).weight,printedTotalMismatch:ySum!==statedTotal,printedYLocalReproduces:yRows.every(x=>Math.abs(x.deltaPala)<=1),printedYYearFails:sum(printY)!==C,localInvariantGlobal30:same(mapweights(local),mapweights(schedule(rotated,'local'))),localInvariantSingle30:same(mapweights(local),mapweights(schedule(single,'local'))),cyclicInvariantGlobal30:same(mapweights(cyc),mapweights(schedule(rotated,'asc'))),cyclicSensitiveSingle30:!same(mapweights(cyc),mapweights(schedule(single,'asc'))),subCloses:Math.abs(sum(v.map(x=>x.pala))-rows71.find(x=>x.id==='Venus').pala)<1e-7,thirdCloses:Math.abs(sum(vm.map(x=>x.pala))-v.find(x=>x.id==='Moon').pala)<1e-7,subOrder:v[0].id==='Venus'&&vm[0].id==='Moon',weightProductSymmetry:Math.abs(v.find(x=>x.id==='Moon').pala-sub(rows71,'Moon').find(x=>x.id==='Venus').pala)<1e-7};
if(!Object.values(check).every(Boolean))throw Error(JSON.stringify(check));
console.log(JSON.stringify({src,abs,cyc,local,yRows,statedTotal,ySum,wrongLast,correctLast:cyc.at(-1).weight,printedYTotalPala:sum(printY),statedK,correctK:1,rows71,printed71TotalPala:sum(ex71.map(x=>x.print)),v,vv,vm,civil,venusSolar:v[0].days,venusCivil:v[0].days*civil/360,printedParent,printedWeight,printedChild,printedChildFromPrintedInputs:printedParent*printedWeight/sum(rows71.map(x=>x.weight)),check},null,2));
