import {readFileSync} from "node:fs";
function experiment(a,b,c){
let checks=0;const ck=x=>{if(!x)throw Error("check "+checks);checks++},z="子丑寅卯辰巳午未申酉戌亥",t="甲乙丙丁戊己庚辛壬癸",mod=(x,n)=>(x%n+n)%n,p=n=>t[mod(n,10)]+z[mod(n,12)],hist=v=>v.reduce((h,n)=>(h[n]=(h[n]||0)+1,h),{});
const bases={乾:0,震:12,坎:19,艮:26,坤:30,巽:37,离:44,兑:51};
const groups=["乾震坎艮","坤巽离兑"];ck(bases.震===bases.乾+5+7);for(let g of groups)for(let i=1;i<4;i++)if(g[i]!=="震")ck(bases[g[i]]===bases[g[i-1]]+7);
const qi=["大雪","冬至","小寒","大寒","立春","雨水","惊蛰","春分","清明","谷雨","立夏","小满","芒种","夏至","小暑","大暑","立秋","处暑","白露","秋分","寒露","霜降","立冬","小雪"];
const offset=[0,1,2,3,4,5,10,9];
const rows=a.rows.map(r=>{let start=bases[r.palace]+offset[r.index]+(r.palace==="乾"&&r.index>0?5:0),end=start+5,first=r.index===0?1:r.position,raw=r.palace==="坎"&&r.index===0?14:start;let qiStart=2*mod(start,12)+mod(start,2),qiEnd=2*mod(end,12)+mod(end,2),distance=mod(qiEnd-qiStart,24),count=mod(start,2)===mod(bases[r.palace],2)?36:28;
ck(distance===(start%2===0?11:9));return {...r,start,end,startPillar:p(start),endPillar:p(end),accumStart:p(end),rawStartPillar:p(raw),buildLine:first,qiStart:qi[qiStart],qiEnd:qi[qiEnd],qiDistance:distance,inclusiveQi:distance+1,count,nominalDays:distance*15,candidateFiveDayCount:count*5,buildBranch:p(start)[1],buildEqualsWorld:p(start)[1]===r.world,buildEqualsInitial:p(start)[1]===r.initial};});
const named={乾:"甲子",姤:"庚午",遯:"辛未",观:"癸酉",晋:"己卯",大有:"戊寅",坤:"甲午",复:"乙未",临:"丙申",震:"丙子",大过:"丙戌",随:"乙酉",坎:"癸未",节:"甲申",丰:"戊子",明夷:"癸巳",师:"壬辰",艮:"庚寅",贲:"辛卯",大畜:"壬辰",巽:"辛丑",颐:"辛亥",蛊:"庚戌",离:"戊申",旅:"己酉",兑:"乙卯",萃:"丁巳",咸:"戊午"};
const anchors=Object.entries(named).map(([name,expected])=>({name,expected,actual:rows.find(x=>x.name===name).startPillar}));if(!anchors.every(x=>x.expected===x.actual))throw Error(JSON.stringify(anchors.filter(x=>x.expected!==x.actual)));ck(true);
const comparisons={world:rows.filter(x=>x.buildEqualsWorld).length,initial:rows.filter(x=>x.buildEqualsInitial).length,position:rows.filter(x=>x.position===x.buildLine).length};const qih=hist(rows.map(x=>x.inclusiveQi)),cross=hist(rows.map(x=>`${x.inclusiveQi}/${x.count}`)),counts=hist(rows.map(x=>x.count)),diff=hist(rows.map(x=>x.candidateFiveDayCount-x.nominalDays));
const soil="丑辰未戌",soilRows=rows.filter(x=>soil.includes(x.buildBranch)),soilOverlap=soilRows.filter(x=>soil.includes(x.world)).length;
ck(rows.length===64&&comparisons.position===56);ck(Object.values(counts).reduce((s,n)=>s+n,0)===64);
const rawK=rows.find(x=>x.name==="坎"),rawAnchor={raw:rawK.rawStartPillar,corrected:rawK.startPillar,rawEnd:p(14+5),correctedEnd:rawK.endPillar};ck(rawAnchor.raw==="戊寅"&&rawAnchor.corrected==="癸未");
return {scope:"Gao Ji Yi corrected table reconstruction, selected anchors not independent validation; not actual month/day calendar. Raw Kan variant preserved. Conditional pentad length comparisons.",checks,bases,offset,anchors,rows,comparisons,qih,cross,counts,diff,soil:{build:soilRows.length,world:a.soil.jing,overlap:soilOverlap},rawAnchor};
}
const load=p=>JSON.parse(readFileSync(new URL("../"+p,import.meta.url),"utf8"));
console.log(JSON.stringify(experiment(...["原始证据/GZ729_稽览图世辰与京氏八宫世爻三地址反证实际输出_chatgpt.json","原始证据/GZ710_纳甲四十八实爻十二虚位与九十筹加权反证实际输出_chatgpt.json","原始证据/GZ726_主岁卦岁序流转与卦气贞辰双地址反证实际输出_chatgpt.json"].map(load)),null,2));
