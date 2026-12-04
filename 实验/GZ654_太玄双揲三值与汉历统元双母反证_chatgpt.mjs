// Exact conditional split tree and calendar arithmetic.
function run(prior){
const rem=n=>(n-1)%3+1,steps=(n,hang)=>Array.from({length:n-hang-1},(_,i)=>{let a=i+1,b=n-hang-a,removed=hang+rem(a)+rem(b);return {a,b,ra:rem(a),rb:rem(b),removed,left:n-removed}});
const first=steps(33,1),second={27:steps(27,0),30:steps(30,0)},den=31*29*26;
const routes=first.flatMap((a,i)=>second[a.left].map((b,j)=>({i,j,first:a,second:b,code:b.left/3-6,weight:den/(31*second[a.left].length)})));
const counts=[1,2,3].map(code=>({code,remaining:3*(code+6),paths:routes.filter(x=>x.code===code).length,weight:routes.filter(x=>x.code===code).reduce((a,b)=>a+b.weight,0)}));
const firstOnly=[...new Set(first.map(x=>x.left))].sort((a,b)=>a-b),finalOnly=[...new Set(routes.map(x=>x.second.left))].sort((a,b)=>a-b);
const heads=Array.from({length:81},(_,i)=>{let code=Array.from({length:4},(_,j)=>Math.floor(i/3**j)%3+1);return {i,code,remaining:code.map(c=>3*(c+6)),weight:code.reduce((a,c)=>a*BigInt(counts[c-1].weight),1n)}});
const units=324,hanMonth=2392*4,quad=1461*81;
const pillars=n=>"甲乙丙丁戊己庚辛壬癸"[n%10]+"子丑寅卯辰巳午未申酉戌亥"[n%12];
const cycles=[19,513,1539,3078,4617,18468,92340].map(n=>{let months=n/19*235,han=months*hanMonth,taix=n*quad;return {years:n,months,hanTicks:han,taixTicks:taix,hanDays:han/units,taixDays:taix/units,differenceDays:(han-taix)/units,hanFraction:han%units,taixFraction:taix%units,hanDayPillar:pillars(Math.floor(han/units)%60),taixDayPillar:pillars(Math.floor(taix/units)%60),yearMod60:n%60,eclipseMonthsRemainder:months%135}});
const hsum=heads.reduce((a,x)=>a+x.weight,0n),hden=BigInt(den)**4n;
const checks=[first.length===31,firstOnly.join(",")==="27,30",finalOnly.join(",")==="21,24,27",routes.length===839,counts.map(x=>x.weight).join(",")==="4640,13014,5720",counts.reduce((a,x)=>a+x.weight,0)===den,hsum===hden,heads.length===81,new Set(heads.map(x=>x.code.join(""))).size===81,prior.constants.Y/prior.constants.D===365.25,cycles[0].hanTicks-cycles[0].taixTicks===1,cycles[1].eclipseMonthsRemainder===0,cycles[2].hanFraction===0,cycles[2].hanDayPillar==="甲辰",cycles[3].hanDayPillar==="甲申",cycles[4].hanDayPillar==="甲子",cycles[4].differenceDays===0.75,cycles[4].taixFraction===81,cycles[6].yearMod60===0,heads.every(x=>x.remaining.reduce((a,b)=>a+b,0)>=84&&x.remaining.reduce((a,b)=>a+b,0)<=108)];
if(!checks.every(Boolean))throw Error(JSON.stringify({checks,counts,cycles}));
return {scope:"Huang Zongxi two-split reconstruction; uniform cut choice is a modern diagnostic, not historical probabilities; reset 33 each position. Han and Taixuan separate time mothers; no historical eclipse prediction.",checks:checks.length,first,second,routes,den,counts,firstOnly,finalOnly,heads:heads.map(x=>({...x,weight:String(x.weight)})),headDen:String(hden),cycles,meanRemaining:counts.reduce((a,x)=>a+x.remaining*x.weight,0)/den};
}
const prior={"constants":{"D":2592,"Q":39447,"H":11664,"P":1296,"Y":946728}};
console.log(JSON.stringify(run(prior),null,2));
