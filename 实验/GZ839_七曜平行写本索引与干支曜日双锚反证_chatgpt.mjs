import fs from 'node:fs';
function run(old){
const mod=(x,n)=>((x%n)+n)%n,S="甲乙丙丁戊己庚辛壬癸",B="子丑寅卯辰巳午未申酉戌亥",W="日月火水木金土";
const jd=(y,m,d)=>{let a=Math.floor((14-m)/12),Y=y+4800-a,M=m+12*a-3;return d+Math.floor((153*M+2)/5)+365*Y+Math.floor(Y/4)-32083};
const civil=n=>{let y=800;while(jd(y+1,1,1)<=n)y++;let m=1;while(m<12&&jd(y,m+1,1)<=n)m++;return [y,m,n-jd(y,m,1)+1]};
const gz=n=>S[mod(n+49,10)]+B[mod(n+49,12)],weekday=n=>mod(n+1,7);
const src=[{id:"P2729v",date:"829 lunar month 12 day 1",gz:"丙午",w:4,lo:jd(829,11,1),hi:jd(830,3,1)},{id:"P2765",date:"834 lunar month 1 day 1",gz:"壬子",w:3,lo:jd(834,1,1),hi:jd(834,4,1)},{id:"P3403",date:"986 lunar month 1 day 1",gz:"庚午",w:5,lo:jd(986,1,1),hi:jd(986,4,1)}];
const cases=src.map(s=>{let dates=[];for(let n=s.lo;n<s.hi;n++)if(gz(n)===s.gz)dates.push({jdn:n,julian:civil(n),weekday:W[weekday(n)],phaseCorrection:mod(s.w-weekday(n),7),match:weekday(n)===s.w});return {...s,dates,matched:dates.filter(x=>x.match).length,phaseOptions:[...new Set(dates.map(x=>x.phaseCorrection))]}});
const first=cases[0],second=cases[1],third=cases[2],pair=first.dates.flatMap(x=>second.dates.map(y=>({a:x.jdn,b:y.jdn,days:y.jdn-x.jdn,gzDelta:mod(y.jdn-x.jdn,60),weekDelta:mod(y.jdn-x.jdn,7),expectedWeekDelta:mod(second.w-first.w,7),consistent:mod(y.jdn-x.jdn,7)===mod(second.w-first.w,7)})));
const crt=Array.from({length:420},(_,d)=>d).filter(d=>mod(d,60)===6&&mod(d,7)===6);
const official=jd(834,2,13),near=Array.from({length:5},(_,i)=>official+i-2).map(n=>({jdn:n,julian:civil(n),gz:gz(n),weekday:W[weekday(n)]}));
const shifts=Array.from({length:7},(_,k)=>({k,matchedCases:cases.filter(x=>x.phaseOptions.includes(k)).map(x=>x.id)}));
const checks=[old.checks.every(Boolean),cases[0].matched===0,cases[1].matched===0,cases[2].matched===1,crt.join()==="6",pair.every(x=>!x.consistent),near[2].gz==="癸丑",near[1].gz==="壬子"&&near[1].weekday==="木",shifts.every(x=>x.matchedCases.length<3)];
if(!checks.every(Boolean))throw Error(JSON.stringify({checks,cases,pair,near,shifts}));
return {scope:"Conditional consistency test of secondary transcribed sexagenary day and weekday, not physical manuscript reading. Fixed modern continuous Julian JDN convention JDN+49 mod60 and JDN+1 mod7; deliberately broad date windows, not historical lunation reconstruction. P2729v, P2765 annotations may have different scope, transcription, day-boundary or phase. P3403 is positive control. Official 834 Feb13 is calendar-table candidate not independent observation. No hour-stem evidence. No claims about entire traditions.",cases,pair,crt,near,shifts,checks};}
console.log(JSON.stringify(run(JSON.parse(fs.readFileSync(new URL('../原始证据/GZ838_七曜十二时写本与五日时干的七日差分判别实际输出_chatgpt.json',import.meta.url),'utf8'))),null,2));
