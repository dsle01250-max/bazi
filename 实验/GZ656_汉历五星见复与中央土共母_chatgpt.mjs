// Exact received Han time mother and independent phase grid.
function run(old){
const D=1539,Y=562120,M=140530,W=73*D+77,T=18*D+404,F=27*D+606,variant=73*D+74;
const counts={木:1583,金:2161,土:4175,火:6469,水:29041},observed={木:[398,5163102],金:[584,1295352],土:[377,18032625],火:[780,15689700],水:[115,122029605]};
const printed={木:[13,157,13,15079,30077,7308711,2436237],金:[19,413,19,32039,41059,9977337,3325779],土:[12,1740,12,63300,79325,19275975,6425325],火:[25,4163,26,52954,122911,29863773,9955791],水:[3,23469,3,510423,551779,134082297,44694099]};
const planet=old.planet.map(p=>{let N=counts[p.name],A=p.period,Q=12*A,C=Math.floor(Q/N),R=Q%N,monthLaw=19*N,L=19*R+7*A,month=C+Math.floor(L/monthLaw),monthRem=L%monthLaw,dayLaw=4617*N,dayNum=3*A*Y,whole=Math.floor(dayNum/dayLaw),rem=dayNum%dayLaw,calc=[C,R,month,monthRem,monthLaw,dayLaw,1539*N],delta=observed[p.name][0]*dayLaw+observed[p.name][1]-dayNum;return {...p,N,rate:A-N,seenMiddle:Q,seenLeap:7*A,calc,printed:printed[p.name],fieldMatches:calc.filter((v,i)=>v===printed[p.name][i]).length,days:dayNum/dayLaw,whole,rem,dayLaw,printedPeriod:observed[p.name],periodResidualTicks:delta,periodResidualSeconds:delta/dayLaw*86400,split:["金","水"].includes(p.name)?{morning:9*dayNum/(16*dayLaw),evening:7*dayNum/(16*dayLaw)}:null}});
const soil=Array.from({length:4},(_,i)=>{let start=F+i*M,end=start+T,mid2=2*start+T;return {i,start,end,mid2,startDays:start/D,endDays:end/D,midDays:mid2/(2*D),normalizedStart:360*start/Y,normalizedEnd:360*end/Y}});
const phases=Array.from({length:D},(_,p)=>({p,days:soil.map(s=>Math.floor((p+s.end)/D)-Math.floor((p+s.start)/D))}));
const lengths=Object.fromEntries([18,19].map(n=>[n,phases.flatMap(p=>p.days).filter(x=>x===n).length]));
const phaseHist=Object.fromEntries(Array.from({length:5},(_,i)=>[i,phases.filter(p=>p.days.filter(x=>x===19).length===i).length]));
const gcd=(a,b)=>b?gcd(b,a%b):a,lcm=(a,b)=>a/gcd(a,b)*b;
const unique=planet.map(p=>({name:p.name,gcd:gcd(p.period,p.N),reducedYears:p.period/gcd(p.period,p.N),reducedSeen:p.N/gcd(p.period,p.N)}));
const reducedCommon=unique.reduce((a,x)=>lcm(a,x.reducedYears),1);
const checks=[W*5===Y,T*20===Y,F*40===3*Y,W+T===M,4*(W+T)===Y,4*(variant+T)-Y===-12,soil.every(s=>s.normalizedStart===27+90*s.i&&s.normalizedEnd===45+90*s.i),planet.reduce((s,p)=>s+p.fieldMatches,0)===34,planet.every(p=>p.periodResidualTicks===0),Object.values(lengths).reduce((a,b)=>a+b,0)===4*D,lengths[19]===4*(T%D),old.all===138240,unique.find(p=>p.name==="土").gcd===5,unique.filter(p=>p.name!=="土").every(p=>p.gcd===1),planet.find(p=>p.name==="火").period+planet.find(p=>p.name==="水").period===23040,reducedCommon===27648,planet.find(p=>p.name==="火").calc[5]-printed.火[5]===3600];
if(!checks.every(Boolean))throw Error(JSON.stringify({checks,reducedCommon}));
return {scope:"Exact received Han mean calendar. Printed variants separately listed; coherent readings from explicit formulas. Civil day counts use all 1539 phase residues, not specific historical calendar. Reduced ratios imply only algebraic mean recurrence, not full visibility and calendar return.",checks:checks.length,D,Y,M,W,T,F,variant,soil,phases,lengths,phaseHist,planet,unique,common:old.all,reducedCommon};
}
const old={"planet":[{"name":"木","minor":12,"m":2,"period":1728},{"name":"金","minor":16,"m":3,"period":3456},{"name":"土","minor":30,"m":2,"period":4320},{"name":"火","minor":64,"m":3,"period":13824},{"name":"水","minor":64,"m":2,"period":9216}],"all":138240};
console.log(JSON.stringify(run(old),null,2));
