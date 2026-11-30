function run(){
const names=["黄钟","林钟","太蔟","南吕","姑洗","应钟","蕤宾","大吕","夷则","夹钟","无射","中吕","黄钟"];
const old36=[177147,118098,157464,104976,139968,93312,124416,165888,110592,147456,98304,131072].map(x=>36*x).concat(524288*12);
const nn=[177147,118296,157861,105572,140762,94305,125608,167278,112181,149244,100290,133257,177147],frac=[0,25,14,3,28,17,6,31,20,9,34,25,0];
const rows=names.map((name,i)=>{let rank=7*i%12,et=177147*2**(-rank/12),observed36=nn[i]*36+frac[i],pred36=old36[i]+7153*i,variant36=observed36-(i===11?2:0);return {name,i,rank,old36:old36[i],observed36,pred36,variant36,residual36:observed36-pred36,variantResidual36:variant36-pred36,oldCents:1200*Math.log2(et/(old36[i]/36)),newCents:1200*Math.log2(et/(observed36/36)),liuLength:(63-3*rank)/7,liuCents:1200*Math.log2(et/(177147*(63-3*rank)/63))}});
const close=[12,53,60,359,360].map(n=>({n,octaves:Math.round(n*Math.log2(1.5)),residualCents:1200*(n*Math.log2(1.5)-Math.round(n*Math.log2(1.5)))}));
const gcd=(a,b)=>b?gcd(b,a%b):a,lcm=(a,b)=>a*b/gcd(a,b);
const calendars=[[1461,4],[111035,304]].map(([p,q])=>{const g=gcd(p,6*q),stepN=p/g,stepD=6*q/g,yearStemPhase=lcm(60,q),days=yearStemPhase*p/q,full=yearStemPhase*60/gcd(days,60);return {p,q,stepN,stepD,stepPhasePeriod:stepD,yearStemPhase,days,dayMod60:days%60,fullYears:full,fullDays:full*p/q,phase24Steps:24*p/(6*q),phases24Numerators:Array.from({length:24},(_,i)=>((i+1)*stepN)%stepD)}});
const rates=Array.from({length:16},(_,k)=>({k,num:26*k+9,den:49*k+17}));
const C=[34,27,34,27,34,27,27,34,27,34,27,28],L=C.reduce(lcm,1)*12,S=C.flatMap((c,j)=>Array.from({length:c},(_,k)=>j*L/12+k*L/(12*c)));
const priorCheck=[5,6,12,24,60,72,360].map(n=>{let m=new Map();for(let x of S){let k=n*x%L;m.set(k,(m.get(k)||0)+1)}return {n,zero:m.get(0),max:Math.max(...m.values()),distinct:m.size}});
return {rows,match:rows.filter(r=>r.residual36===0).length,variantMatch:rows.filter(r=>r.variantResidual36===0).length,close,calendars,rates,mediantDeterminant:26*17-9*49,moon:22207/752,year:111035/304,yearDeltaSeconds:86400/304,maxOldUnique:Math.max(...rows.slice(0,12).map(r=>Math.abs(r.oldCents))),maxNewUnique:Math.max(...rows.slice(0,12).map(r=>Math.abs(r.newCents))),maxLiuUnique:Math.max(...rows.slice(0,12).map(r=>Math.abs(r.liuCents))),priorCheck};
}
console.log(JSON.stringify(run(),null,2));
