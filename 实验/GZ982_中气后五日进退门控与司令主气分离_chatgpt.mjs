import fs from 'node:fs';
function run(a,b,c){
const checks=[],check=(v,n)=>{if(!v)throw Error(n);checks.push(n)},at=(d)=>({day:d,stem:a.day[d].stem,element:a.day[d].element,macro:a.runs.B.find(x=>d>=x.start&&d<x.start+x.length).label,phase:a.runs.Y.find(x=>d>=x.start&&d<x.start+x.length).label});
const gates=Array.from({length:12},(_,m)=>({month:a.day[m*30].month,before:at(m*30+19),after:at(m*30+20)}));
const D=120n*BigInt(c.D),Q=10n*BigInt(c.Y),qhalf=Q/2n;
const cal=b.modes[0].rows.filter(x=>x.term==="立春").map(x=>{let spring=BigInt(x.exactTick),start=spring-Q,mid=spring-qhalf,full=mid+5n*D,inclusive=mid+4n*D,fixed=start+20n*D;const ticks3={full:3n*full,inclusive:3n*inclusive,fixed:3n*fixed,scaled:3n*start+2n*Q};const day=v=>v/(3n*D);return {year:x.year,day:Object.fromEntries(Object.entries(ticks3).map(([k,v])=>[k,String(day(v))])),tick3:Object.fromEntries(Object.entries(ticks3).map(([k,v])=>[k,String(v)])),sameDay:Object.fromEntries(["inclusive","fixed","scaled"].map(k=>[k,day(ticks3.full)===day(ticks3[k])]))};});
const stats=Object.fromEntries(["inclusive","fixed","scaled"].map(k=>[k,cal.filter(x=>!x.sameDay[k]).length]));
const normal=b.modes.map(m=>({mode:m.mode,terms:["立春","清明"].map(term=>{const r=m.rows.filter(x=>x.term===term&&x.hit&&!x.label.leap);return {term,n:r.length,min:Math.min(...r.map(x=>x.window)),max:Math.max(...r.map(x=>x.window)),minYear:r.reduce((a,b)=>a.window<b.window?a:b).year,maxYear:r.reduce((a,b)=>a.window>b.window?a:b).year};})}));
check(a.day.length===360&&a.runs.B.length===8,"reuse GZ596 frozen 360 and macro");
check(gates.every(x=>x.before.stem===x.after.stem&&x.before.element===x.after.element),"12 diagnostic thresholds invisible to stem");
check(gates.every(x=>x.before.macro===x.after.macro&&x.before.phase===x.after.phase),"12 thresholds invisible to macro polarity");
check(gates[11].before.stem==="己"&&gates[11].after.macro==="土","native December example has same current labels");
check(Q%2n===0n&&cal.every(x=>BigInt(x.tick3.scaled)-BigInt(x.tick3.fixed)===2n*Q-60n*D),"exact threefold integer scale");
check(cal.length===60,"reuse sixty Lichun ticks");
check(cal.every(x=>!x.sameDay.inclusive),"full five versus fourth elapsed day differs all sixty");
check(stats.fixed>0&&stats.fixed<60,"fixed month-day gate differs on subset");
check(normal.every(x=>x.terms[0].min<x.terms[1].max&&x.terms[1].min<x.terms[0].max),"overlap survives excluding leap labels");
return {round:"GZ982",scope:"12 ideal middle+5 diagnostics: elapsed days 19/20, only twelfth-month example directly named; other gates are structural generalization not independently attested. 60 frozen Lichun ticks; earlier Dahan=Q/2 earlier, Xiaohan=Q earlier; alternatives +4 inclusive candidate, +5 elapsed, 20 fixed days, 20/30 scaled. Not historical almanac or numerical qi. normal-only W statistics reused.",checks,gates,cal,stats,offsetDays:{midAfterStart:Number(qhalf)/Number(D),fullAfterStart:Number(qhalf+5n*D)/Number(D),daysToSpring:Number(qhalf-5n*D)/Number(D),scaledAfterStart:2*Number(Q)/(3*Number(D))},normal};}
const read=p=>JSON.parse(fs.readFileSync(p,'utf8'));
console.log(JSON.stringify(run(read("原始证据/GZ596_司令分段与坐标变换实际输出_chatgpt.json"),read("原始证据/GZ981_生时八刻与双年气候错位窗口及剩余气量反证实际输出_chatgpt.json"),read("实验/历推GZ354_实际输出_chatgpt.json")),null,2));
