// GZ974 independent delta from frozen GZ354.
import fs from 'node:fs';
const calc = function(old){
const checks=[],check=(n,v)=>{if(!v)throw Error(n);checks.push(n)},gcd=(a,b)=>b?gcd(b,a%b):a,mod=(a,b)=>(a%b+b)%b,div=(a,b)=>(a-mod(a,b))/b;
const D=BigInt(old.D),Y=BigInt(old.Y),M=BigInt(old.M),day=120n*D,moon=120n*M,yr=120n*Y,season=30n*Y,span=6n*Y,ep=old.epoch.find(x=>x.n==="711760"),zero=BigInt(ep.n)*yr,first=zero+9n*Y,stepG=gcd(season,moon),period=moon/stepG,yearG=gcd(yr,moon),yearPeriod=moon/yearG,solarPeriod=day/gcd(yr,day),jointPeriod=yearPeriod*solarPeriod/gcd(yearPeriod,solarPeriod);
const countInterval=(lo,hi,res,g)=>{const a=lo+mod(res-lo,g);return a>=hi?0n:1n+(hi-1n-a)/g};
const lattices=Array.from({length:4},(_,s)=>{const t=first+BigInt(s)*season,res=mod(t,yearG),n=countInterval(moon-span,moon,res,yearG);return {s,residue:String(res),step:String(yearG),period:String(yearPeriod),cross:String(n),noCross:String(yearPeriod-n)}});
const read=t=>{const q=div(t,moon),phase=mod(t,moon),civil=div(t,day),q0=div(civil*day,moon),q1=q0+1n,cq=div(q1*moon,day)===civil?q1:q0;return {month:String(q),civilMonth:String(cq),phase:String(phase),phaseDays:Number(phase)/Number(day),day:String(civil),lunarDay:Number(civil-div(cq*moon,day)+1n)}};
const rows=Array.from({length:240},(_,i)=>{let t=first+BigInt(i)*season,e=t+span,a=read(t),b=read(e),f=read(e-18n*day),t2=t+solarPeriod*yr,phase2=mod(t2,moon),cross2=phase2+span>=moon;return {year:1064+Math.floor(i/4),s:i%4,start:a,end:b,fixed18Start:f,exactCross:a.month!==b.month,civilCross:a.civilMonth!==b.civilMonth,fixedCross:f.month!==b.month,dayBudget:Number(BigInt(b.day)-BigInt(a.day)),changedStart:a.civilMonth!==a.month,changedEnd:b.civilMonth!==b.month,paired:{year:1064+Math.floor(i/4)+Number(solarPeriod),phase:String(phase2),sameSolar:mod(t,day)===mod(t2,day),cross:cross2}};});
const cross=rows.filter(x=>x.exactCross).length,civilCross=rows.filter(x=>x.civilCross).length,samePattern=rows.filter(x=>x.exactCross===x.civilCross).length,fixedDiff=rows.filter(x=>x.exactCross!==x.fixedCross).length,changedPair=rows.filter(x=>x.exactCross!==x.paired.cross).length,countCross=countInterval(moon-span,moon,mod(first,stepG),stepG);
check("GZ354 epoch remainder reused",mod(zero,moon)===120n*BigInt(ep.R));
check("soil duration matches frozen fraction",span*BigInt(old.earth.d)===day*BigInt(old.earth.n));
check("window shorter than lunation",span<moon);
check("season phase period minimal",mod(period*season,moon)===0n&&gcd(season/stepG,period)===1n);
check("year phase period minimal",mod(yearPeriod*yr,moon)===0n&&gcd(yr/yearG,yearPeriod)===1n);
check("joint phase period closes",mod(jointPeriod*yr,moon)===0n&&mod(jointPeriod*yr,day)===0n);
check("civil lunar days positive",rows.every(x=>x.start.lunarDay>0&&x.end.lunarDay>0));
check("modular threshold exact",rows.every(x=>x.exactCross===(BigInt(x.start.phase)+span>=moon)));
check("paired identical solar fractions can differ in crossing",rows.every(x=>x.paired.sameSolar)&&changedPair>0);
check("fixed 18 differs",fixedDiff>0);
return {round:"GZ974",scope:"Mean qi and mean conjunction; 1064 source epoch, four seasons winter through autumn; civil floor convention, endpoint conjunction included; not actual promulgated calendar or month names. Full lattice count analytic, not enumerated.",checks,summary:{dayTicks:String(day),moonTicks:String(moon),spanTicks:String(span),seasonGcd:String(stepG),seasonPeriod:String(period),yearPeriod:String(yearPeriod),solarPhasePeriod:String(solarPeriod),jointPeriod:String(jointPeriod),fullSeasonCross:String(countCross),fullSeasonNoCross:String(period-countCross),cross,civilCross,samePattern,fixedDiff,changedStart:rows.filter(x=>x.changedStart).length,changedEnd:rows.filter(x=>x.changedEnd).length,distinctLunarDays:new Set(rows.map(x=>x.start.lunarDay)).size,changedPair},lattices,rows};};
console.log(JSON.stringify(calc(JSON.parse(fs.readFileSync('实验/历推GZ354_实际输出_chatgpt.json','utf8'))),null,2));
