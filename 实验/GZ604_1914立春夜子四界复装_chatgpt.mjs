import {readFileSync} from 'node:fs';
const load=p=>JSON.parse(readFileSync(new URL('../'+p,import.meta.url),'utf8'));
function run(old,dh){
const g="甲乙丙丁戊己庚辛壬癸",z="子丑寅卯辰巳午未申酉戌亥",mod=(n,m)=>(n%m+m)%m,pillar=n=>g[mod(n,10)]+z[mod(n,12)];
const jd0=Date.UTC(1914,1,4)/86400000+2440588, day=mod(jd0+49,60);
const eq=dh.stages.at(-1).survivors[0],H=(d,h)=>mod(eq.a*d+eq.b*h+eq.c,10);
const term=1730, cut=old.models.find(m=>m.N===96&&m.fen===10&&m.late===4).cutStartMinute*60;
function get(s){const civil=day+Math.floor((s+82800)/86400), h=mod(Math.floor(s/7200),12),anchor=day+Math.floor(s/86400)+1; // from Feb4 23:00; prior Hai belongs day 57; late/early Zi anchor 58; subsequent hours same anchor.
const newyear=s>=term, Y=newyear?50:49, month=newyear?0:11;
return {s,day:pillar(civil),hour:g[H(anchor,h)]+z[h],year:pillar(Y),month:g[mod(2*(Y%10)+2+month,10)]+z[(month+2)%12],human:s>=0&&s<7200?(s<cut?"壬":"癸"):null,anchor:pillar(anchor)}}
const edges=[-7200,0,term,cut,3600,7200],segments=edges.slice(0,-1).map((s,i)=>({...get(s),end:edges[i+1],duration:edges[i+1]-s}));
const oldcases=[{s:-3600,expected:["癸丑","乙丑","辛酉","己亥"]},{s:2700,expected:["甲寅","丙寅","辛酉","庚子"]},{s:5400,expected:["甲寅","丙寅","壬戌","庚子"]}].map(x=>{let v=get(x.s),actual=[v.year,v.month,v.day,v.hour];return {...x,actual,match:actual.every((p,i)=>p===x.expected[i])}});
const cross=old.models.filter(m=>m.N===96&&m.fen===10||m.N===100&&m.fen===10).map(m=>({N:m.N,late:m.late,firstEnd_s:m.cutStartMinute*60,lastStart_s:m.cutEndMinute*60,termBeforeFirstEnd_s:m.cutStartMinute*60-term}));
const alternatives=[{name:"civil-day gate midnight after event",cut:3600},{name:"whole zi gate at 23:00",cut:0},{name:"whole civil-day gate at Feb4 midnight",cut:-82800}].map(m=>({...m,mismatchSeconds:Math.abs(m.cut-term)}));
const assertions={day57:day===57,allSourceRows:oldcases.every(x=>x.match),distinctFourEdges:0<term&&term<cut&&cut<3600,ziBeforeTermOldYear:get(900).year==="癸丑"&&get(900).hour==="庚子",sameZiHour:get(0).hour===get(7199).hour};
if(Object.values(assertions).some(x=>!x))throw Error(JSON.stringify({day,oldcases,assertions}));
return {scope:"1914 retrospective UTC+8 event estimate from independent researcher; not historical clock conversion; text examples illustrative, time probes chosen not actual birth times; GZ603 eight-ke selector conditional",jd0,day,term_s:term,humanCut_s:cut,lateZiPreTerm:term,lateZiPostTerm:3600-term,betweenTermAndHuman:cut-term,betweenHumanAndMidnight:3600-cut,segments,oldcases,cross,alternatives,assertions};
}
console.log(JSON.stringify(run(load('原始证据/GZ603_时内司令刻分与日界实际输出_chatgpt.json'),load('原始证据/GZ593_早期时干与禄命反演实际输出_chatgpt.json')),null,2));
