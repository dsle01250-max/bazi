// GZ69: independent Jin period identities and Tang table rate diagnostics.
// Original Jin shu 21-22 and T1308 middle volume, electronic readings.
const F=5230,Y=1910224/F,P=154445/F,C=365.2568,M=13.36875,Td=142319.9368/F,Ta=144110.6066/F,Ds=363.7936;
const n=360*(M/C-1/Td),a=360*(M/C-1/Ta),n2=(Ds-C)/Td*360/C;
const rates={Jin:{year:Y,month:P,draconic:Td,anomalistic:Ta,sidereal:C/M,node:n,apogee:a,nodePeriodYears:360/-n/Y,apogeePeriodYears:360/a/Y,nodeByPrintedArc:n2,arcResidual:M*Td-Ds,apogeeArc:M*Ta,node93Closure:93*Y*n+1800,apogee62Closure:62*Y*a-2520},Song:{node:-0.052988447186057,apogee:0.11138525801228558},Ming:{node:-360/6793.4432,apogee:360/3231.9684}};
const tang={node:{annual:-(19+1/3),month:-1.6,day:-1/19,years:93,cycles:5},ketu:{annual:40.7,month:3.4,day:1/9,years:62,cycles:7}};
const closure=Object.fromEntries(Object.entries(tang).map(([k,x])=>[k,{annual:x.annual,monthAnnual:x.month*12,dayAnnual:x.day*Y,residual360:x.years*x.annual-Math.sign(x.annual)*360*x.cycles,residualJin:x.years*x.annual-Math.sign(x.annual)*C*x.cycles,monthMinusYear:x.month*12-x.annual}]));
// Same lodge, first month in segment used only as local origin; avoids assuming Tang lodge widths.
const segments=[{star:"node",lodge:"轸",m:1,v:[10,9,7,5,4,2]},{star:"node",lodge:"翼",m:8,v:[18,16,15,13,12]},{star:"ketu",lodge:"女",m:3,v:[4,8,11]},{star:"ketu",lodge:"虚",m:6,v:[3,7,10]},{star:"ketu",lodge:"危",m:9,v:[4,7,10,14]}];
const segmentChecks=segments.map(s=>({...s,delta:s.v.slice(1).map((v,i)=>v-s.v[i]),residual:s.v.slice(1).map((v,i)=>v-s.v[0]-(i+1)*tang[s.star].month)}));
const increments=Object.fromEntries(Object.keys(tang).map(k=>{let q=segmentChecks.filter(s=>s.star===k),delta=q.flatMap(s=>s.delta),r=q.flatMap(s=>s.residual);return [k,{n:delta.length,mean:delta.reduce((a,b)=>a+b,0)/delta.length,maxAbsCumulative:Math.max(...r.map(Math.abs)),allSameDirection:delta.every(d=>Math.sign(d)===Math.sign(tang[k].month))}]}));
const out={rates,tang,closure,segmentChecks,increments,nineYearKetu:9*40.7-360,eighteenYearNode:360-18*(19+1/3),nineZhiCycleDays:6794,mingNodeDays:6793.4432};
if(Math.abs(rates.Jin.arcResidual)>.001||Math.abs(closure.ketu.residual360-3.4)>1e-8||!Object.values(increments).every(x=>x.allSameDirection))throw Error("GZ69 regression");
console.log(JSON.stringify(out,null,2));