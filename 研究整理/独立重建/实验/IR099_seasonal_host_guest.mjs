// IR099: discrete normalized source slots; not real day durations.
const months=[
[['土',5],['火',5],['木',20]],[['木',7],['木',23]],[['木',7],['水',5],['土',18]],
[['土',7],['金',5],['火',18]],[['火',7],['火',23]],[['火',7],['木',5],['土',18]],
[['土',5],['水',5],['金',20]],[['金',7],['金',23]],[['金',7],['火',5],['土',18]],
[['土',5],['木',5],['水',20]],[['水',7],['水',23]],[['水',7],['金',5],['土',18]]];
const seasonal='木火金水',rows=months.flatMap((v,m)=>v.flatMap(([guest,n])=>Array(n).fill(guest)).map((guest,i)=>{const p=(m%3)*30+i;return {m:m+1,i,p,guest,host:p<72?seasonal[Math.floor(m/3)]:'土',yang:p<36?'陽':p<72?'陰':'土'}}));
const quarters=Array.from(seasonal,(host,q)=>{const r=rows.slice(q*90,q*90+90);const counts=Object.fromEntries(Array.from('木火土金水',x=>[x,r.filter(z=>z.guest===x).length]));return {host,counts,matches:r.filter(z=>z.host===z.guest).length,overlapLast18:r.slice(72).every(z=>z.guest==='土'),host72:r.slice(0,72).filter(z=>z.guest===host).length}});
const mod=(x,n)=>(x%n+n)%n,stems='甲乙丙丁戊己庚辛壬癸',branches='寅卯辰巳午未申酉戌亥子丑';
const m=(longitude)=>Math.floor(mod(longitude-315,360)/30);
const pillar=(i)=>stems[(4+i)%10]+branches[i];
const case930={source:'庚寅 丙戌 己巳',civilMonthCandidate:pillar(8),solarLongitude:194.6875403437467,solarMonthCandidate:pillar(m(194.6875403437467)),distanceTo195:195-194.6875403437467,modernColdDewUTJulian:'930-10-03 16:31:00 approx',hoursAfter09UT:7.516573090106249,epoch:'modern apparent tropical Sun; not native calendar'};
const normalized={total:rows.length,hostGuestExact:rows.filter(z=>z.guest===z.host).length,quarters,primaryTransitions:[0,36,72,90],monthlyResets:[0,30,60,90],case930};
if(rows.length!==360||quarters.some(q=>!q.overlapLast18)||case930.solarMonthCandidate!=='乙酉'||case930.civilMonthCandidate!=='丙戌')throw Error('unexpected');
console.log(JSON.stringify(normalized,null,2));
