// GZ598 direct research, run at repo root
import {readFileSync} from 'node:fs';
function research(old,spatial,temporal){
const branch=[..."子丑寅卯辰巳午未申酉戌亥"],mod=(x,n)=>(x%n+n)%n;
const desc=(name,hi,lo)=>Array.from({length:hi-lo+1},(_,i)=>name+(hi-i));
const tableText=old.match(/rows=(\{子:.*?\}),anchors=/)?.[1];
if(!tableText)throw Error("stored table not found");
// Extract only the original four row literals. No rerun of old geometry or fitting.
const rows={};for(const match of tableText.matchAll(/([子丑巳午]):\[(.*?)\]/g)){
 const row=[];for(const x of match[2].matchAll(/desc\("([^"]+)",(\d+),(\d+)\)/g))row.push(...desc(x[1],+x[2],+x[3]));
 rows[match[1]]=row;
}
if(Object.keys(rows).length!==4||Object.values(rows).some(r=>r.length!==30))throw Error("old table shape");
const d=spatial.rows.find(x=>x.name.startsWith("丑斗")),w=spatial.rows.find(x=>x.name.startsWith("巳翼"));
if(!d||!w||d.b.length!==19||w.b.length!==19||temporal.day.length!==360||temporal.runs.A.length!==16)throw Error("prior input");
const D=new Map(d.b.map(x=>["斗"+x.d,x.v])),W=new Map(w.b.map(x=>["翼"+x.d,x.v]));
const J=5,conditions="formal autumn, non-甲乙 year stem; no specific historical birth instant asserted",targets=[{M:"巳",h:3},{M:"丑",h:7}];
for(const t of targets)if(branch[mod(J+3-t.h,12)]!==t.M)throw Error("rotation");
const pairs=rows.巳.flatMap((address,k)=>{
 const a=rows.丑[k];if(!W.has(address)||!D.has(a))return [];
 return [{column:k+1,source:{palace:"巳",address},cases:[{...targets[0],localHourCenter:6,address,output:W.get(address)},{...targets[1],localHourCenter:14,address:a,output:D.get(a)}],separationInLocalHour:8,minimumErrorForSingleTimeOnlyOutput:Number(W.get(address)!==D.get(a))}];
});
const map=new Map;for(const a of pairs)for(const c of a.cases)map.set(c.output,(map.get(c.output)||0)+1);
const counts=Object.fromEntries(map),matching= pairs.reduce((n,r)=>n+Number(r.cases[0].output===r.cases[1].output),0);
const allInputs=new Set(Object.values(rows).flat()),columnFibers=Array.from({length:30},(_,i)=>Object.entries(rows).map(([palace,a])=>({palace,address:a[i]})));
const exactPairs=pairs.filter(x=>x.minimumErrorForSingleTimeOnlyOutput===1).length;
const genericUpper=2*pairs.length-exactPairs;
// No solar-phase/day map assigned. Test only invariance to local-hour change for every stored 360-day input.
const temporalInvariant=temporal.day.every(x=>typeof x.stem==="string"&&typeof x.element==="string");
if(pairs.length!==18||matching!==0||counts.水!==18||counts.木!==9||counts.土!==9||!temporalInvariant||allInputs.size!==120)throw Error(JSON.stringify({counts,matching,pairs:pairs.length,addresses:allInputs.size}));
return {scope:"E1 formal composition of P374 secondary partial ruler, GZ597 C intervals and Liuren/solar fate rotation. E2 source rules. No global ruler or actual same-instant observation established.",conditions,columns:columnFibers,distinctStoredAddresses:allInputs.size,targets,pairs,summary:{pairs:pairs.length,pairedRows:2*pairs.length,sameOutput:matching,counts,maximumTimeOnlyCorrect:genericUpper,minimumTimeOnlyWrong:exactPairs,localHourDifference:8,longitudeDifferenceDegreesAtFixedInstant:120},temporalContract:{domain:360,rule:"time-only GZ596 day coordinate; no hour or longitude field",crosswalk:"unknown, intentionally not assigned a solar ruler column to a day",invariance:"for any fixed day index, changing only h cannot change A(d) or B(d); even arbitrary single-output mapping of the unchanged solar phase cannot reproduce both distinct paired outputs."}};
}
const paths=["实验/历推P374_量天尺留出与三盘反射_chatgpt.js","原始证据/GZ597_宫宿分段局部变换实际输出_chatgpt.json","原始证据/GZ596_司令分段与坐标变换实际输出_chatgpt.json"];
console.log(JSON.stringify(research(readFileSync(paths[0],'utf8'),JSON.parse(readFileSync(paths[1],'utf8')),JSON.parse(readFileSync(paths[2],'utf8'))),null,2));
