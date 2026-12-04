import {readFileSync} from 'node:fs';
function run(sex){
 const mod=(x,n)=>((x%n)+n)%n, ix=new Map(sex.map(x=>[x.i,x])), names=new Map(sex.map(x=>[x.pillar,x.i])), p=i=>ix.get(mod(i,60)).pillar;
 const C=i=>mod(11*i+25,60), F=i=>mod(i-9,60);
 const rows=sex.map(x=>({i:x.i,pillar:x.pillar,combined:p(C(x.i)),combinedIndex:C(x.i),stemMatch:C(x.i)%10===(x.i+5)%10,branchMatch:C(x.i)%12===mod(1-x.i,12),involutive:C(C(x.i))===x.i,backDays:mod(x.i-C(x.i),60),nayin:x.element,combinedNayin:ix.get(C(x.i)).element,CF:p(C(F(x.i))),FC:p(F(C(x.i))),commutator:mod(C(F(x.i))-F(C(x.i)),60)}));
 const cases=[["胎月","丙寅","丁巳","F"],["入胎日","丁亥","壬寅","C"],["受气","己酉","甲辰","C"],["胎气","己亥","甲寅","C"],["晏相入胎日","丙戌","辛卯","C"]].map(([field,input,expected,op])=>({field,input,expected,op,actual:p((op==="F"?F:C)(names.get(input)))}));
 // Julian historical calendar, 13 means January of next civil year.
 const starts=[["闰二月",991,3,19,"辛未"],["三月",991,4,17,"庚子"],["四月",991,5,17,"庚午"],["五月",991,6,15,"己亥"],["六月",991,7,14,"戊辰"],["七月",991,8,13,"戊戌"],["八月",991,9,11,"丁卯"],["九月",991,10,11,"丁酉"],["十月",991,11,9,"丙寅"],["十一月",991,12,9,"丙申"],["十二月",992,1,8,"丙寅"],["翌年正月",992,2,7,"丙申"]];
 function jul(y,m,d){const a=Math.floor((14-m)/12),Y=y+4800-a,M=m+12*a-3;return d+Math.floor((153*M+2)/5)+365*Y+Math.floor(Y/4)-32083;}
 const days=starts.map(([label,y,m,d,source])=>({label,y,m,d,source,j:jul(y,m,d),computed:p(jul(y,m,d)+49)}));
 const lengths=days.slice(0,10).map((x,i)=>({label:x.label,length:days[i+1].j-x.j}));
 const entry=days[0].j+20,birth=days[10].j+20,elapsed=birth-entry,inclusive=elapsed+1;
 const year=names.get("辛卯"), day=names.get("丙戌"), month=p(12*(year%5)+2+11),hour=p(12*(day%5)+11);
 const candidateCounts=[246,256,266,276,286,296];
 const byPhase=Object.fromEntries([...new Set(rows.map(x=>x.backDays))].sort((a,b)=>a-b).map(k=>[k,rows.filter(x=>x.backDays===k).length]));
 const slotCounts=rows.map(x=>({pillar:x.pillar,backDays:x.backDays,matchingInclusive:candidateCounts.filter(d=>mod(d-1,60)===x.backDays),matchingElapsed:candidateCounts.filter(d=>mod(d,60)===x.backDays)}));
 const pairRows=Array.from({length:30},(_,k)=>({pair:k,inputs:[p(2*k),p(2*k+1)],outputs:[p(C(2*k)),p(C(2*k+1))],samePair:Math.floor(C(2*k)/2)===Math.floor(C(2*k+1)/2),sameElement:ix.get(C(2*k)).element===ix.get(C(2*k+1)).element}));
 const historical={days,lengths,entry:{j:entry,date:"991-04-08 Julian",day:p(entry+49)},birth:{j:birth,date:"992-01-28 Julian",day:p(birth+49)},elapsed,inclusive,small:lengths.filter(x=>x.length===29).length,large:lengths.filter(x=>x.length===30).length,sourceSmall:4,sourceCount:296,month,hour,sourceName:"晏相 (not independently identified)",sameDay300:p(birth-300+49),sameDay300Offset:300};
 const assertions={crt60:rows.every(x=>x.stemMatch&&x.branchMatch),involution60:rows.every(x=>x.involutive),noFixed:rows.every(x=>x.i!==x.combinedIndex),fiveCases:cases.every(x=>x.actual===x.expected),commutator30:rows.every(x=>x.commutator===30),sixPhases:Object.keys(byPhase).length===6&&Object.values(byPhase).every(x=>x===10),calendarStarts:days.every(x=>x.computed===x.source),historicalPair:historical.entry.day==="辛卯"&&historical.birth.day==="丙戌",inclusive296:inclusive===296&&elapsed===295&&historical.small===5&&historical.large===5,monthHour:month==="辛丑"&&hour==="己亥",inclusiveUnique:slotCounts.every(x=>x.matchingInclusive.length===1&&x.matchingElapsed.length===0),pairSplit:pairRows.every(x=>!x.samePair)};
 return {scope:"Native textual transforms, not a clinical conception method or validated natal predictions. Calendar table 991 candidate uses Julian dates, source named 晏相 not independently identified. Source four small months conflicts with five in proxy calendar; matching 296 inclusive not proof of original count convention. Day/hour generated using later standard Five Tigers/Rats only as conditional agreement, not pre1059 proof.",rows,cases,byPhase,slotCounts,pairRows,pairSameElement:pairRows.filter(x=>x.sameElement).length,nayinPreservation:rows.filter(x=>x.nayin===x.combinedNayin).length,historical,assertions};
}
const out=run(JSON.parse(readFileSync(new URL('../原始证据/GZ614_五方配筹与纳音实际输出_chatgpt.json',import.meta.url),'utf8')).sex);if(!Object.values(out.assertions).every(Boolean))throw Error('assertion');console.log(JSON.stringify(out,null,2));
