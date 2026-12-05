import fs from 'node:fs';
function run(old,prev){
 const stem="甲乙丙丁戊己庚辛壬癸",br="子丑寅卯辰巳午未申酉戌亥",mod=(n,m)=>((n%m)+m)%m,gz=n=>stem[mod(n,10)]+br[mod(n,12)],idx=s=>Array.from({length:60},(_,i)=>gz(i)).indexOf(s),E=["木","金","火","水","土"],offs=[-6,0,3,5,6],exclusive=[-7,0,4,6,7];
 const text=`丁亥 戊子 己丑 庚寅 辛卯 壬辰
癸巳 甲午 乙未 丙申 丁酉 戊戌
丙申 丁酉 戊戌 己亥 庚子 辛丑
戊戌 己亥 庚子 辛丑 壬寅 癸卯
己亥 庚子 辛丑 壬寅 癸卯 甲辰
癸巳 甲午 乙未 丙申 丁酉 戊戌
己亥 庚子 辛丑 壬寅 癸卯 甲辰
壬寅 癸卯 甲辰 己巳 丙午 丁未
甲辰 乙巳 丙午 丁未 戊申 己酉
乙巳 丙午 丁未 戊申 己酉 庚戌
己亥 庚子 辛丑 壬寅 癸卯 甲辰
乙巳 丙午 丁未 戊申 己酉 庚戌
戊申 己酉 庚戌 辛亥 壬子 癸丑
庚戌 辛亥 壬子 癸丑 甲寅 乙卯
辛亥 壬子 癸丑 甲寅 乙卯 丙辰
乙巳 丙午 丁未 戊申 己酉 庚戌
辛亥 壬子 癸丑 甲寅 乙卯 丙辰
甲寅 乙卯 丙辰 丁巳 戊午 己未
丙辰 丁巳 戊午 己未 庚申 辛酉
丁巳 戊午 己未 庚申 辛酉 壬戌
辛亥 壬子 癸丑 甲寅 乙卯 丙辰
丁巳 戊午 己未 庚申 辛酉 壬戌
庚申 辛酉 壬戌 癸亥 甲子 乙丑
壬戌 癸亥 甲子 乙丑 丙寅 丁卯
癸亥 甲子 乙丑 丙寅 丁卯 戊辰
丁巳 戊午 己未 庚申 辛酉 壬戌
癸亥 甲子 乙丑 丙寅 丁卯 戊辰
丙寅 丁卯 戊辰 己巳 庚午 辛未
戊辰 己巳 庚午 辛未 壬申 癸酉
己巳 庚午 辛未 壬申 癸酉 甲戌
癸亥 甲子 乙丑 丙寅 丁卯 戊辰
己巳 庚午 辛未 壬申 癸酉 甲戌
壬申 癸酉 甲戌 乙亥 丙子 丁丑
甲戌 乙亥 丙子 丁丑 戊寅 己卯
乙亥 丙子 丁丑 戊寅 己卯 庚辰
己巳 庚午 辛未 壬申 癸酉 甲戌
乙亥 丙子 丁丑 戊寅 己卯 庚辰
戊寅 己卯 庚辰 辛巳 壬午 癸未
庚辰 辛巳 壬午 癸未 甲申 乙酉
辛巳 壬午 癸未 甲申 乙酉 丙戌
乙亥 丙子 丁丑 戊寅 己卯 庚辰
辛巳 壬午 癸未 甲申 乙酉 丙戌
甲申 乙酉 丙戌 丁亥 戊子 己丑
丙戌 丁亥 戊子 己丑 庚寅 辛卯
丁亥 戊子 己丑 庚寅 辛卯 壬辰
辛巳 壬午 癸未 甲申 乙酉 丙戌
丁亥 戊子 己丑 庚寅 辛卯 壬辰
庚寅 辛卯 壬辰 癸巳 甲午 乙未
壬辰 癸巳 甲午 乙未 丙申 丁酉
癸巳 甲午 乙未 丙申 乙酉 戊戌`.split("\n").map(s=>s.split(" "));
 const rows=text.flatMap((a,i)=>a.map((raw,k)=>{let y=Math.floor(i/5),r=i%5,base=29+6*y+k;return {line:83+i,y,r,k,element:E[y%5],raw,pred:gz(base+offs[r]),exclusive:gz(base+exclusive[r]),offset:idx(raw)<0?null:mod(idx(raw)-base,60)}}));
 const bad=rows.filter(x=>x.raw!==x.pred),scores=offs.map((off,r)=>({r,off,inclusive:rows.filter(x=>x.r===r&&x.raw===x.pred).length,exclusive:rows.filter(x=>x.r===r&&x.raw===x.exclusive).length}));
 const phase=Array.from({length:60},(_,p)=>({p,match:rows.filter(x=>x.raw===gz(6*x.y+x.k+p+offs[x.r])).length}));const base=rows.filter(x=>x.r===1);
 const groups=Array(60).fill(null);for(let r of base)groups[idx(r.raw)]=r.element;
 const spatial={"东南":"木","东":"木","西":"金","西北":"金","西南":"火","南":"火","北":"水","东北":"水","中":"土","中侧":"土"};
 const align=Array.from({length:60},(_,p)=>({p,same:groups.filter((g,d)=>g===spatial[old.small[Math.floor(mod(d+p,60)/6)].aX]).length}));
 const yearly=Array.from({length:10},(_,y)=>{let u=rows.filter(x=>x.y===y),set=new Set(u.map(x=>x.pred));return {y,element:E[y%5],rawUnique:new Set(u.map(x=>x.raw)).size,unique:set.size,first:gz(29+6*y-6),last:gz(29+6*y+11)}});
 const oldCompare=prev.upper.map(x=>({y:x.y,k:x.k,raw:x.actual,shi:base.find(r=>r.y===x.y&&r.k===x.k).raw,delta:mod(idx(base.find(r=>r.y===x.y&&r.k===x.k).raw)-idx(x.actual),60)}));
 const perDay=Array.from({length:60},(_,d)=>{let src=rows.filter(r=>idx(r.pred)===d);return {d,day:gz(d),group:groups[d],offsetGroups:[...new Set(src.map(x=>x.element))],centerBase:groups[d]==="土",centerExtended:src.some(x=>x.element==="土"),rawCount:rows.filter(r=>idx(r.raw)===d).length,modelCount:src.length,shiftedGroup:groups[mod(d-1,60)],small:spatial[old.small[Math.floor(d/6)].aX]}});
 const audit=prev.smallRows.filter(x=>x.sourceX!==x.oldX).map(x=>({line:x.line,day:x.day,old:x.oldX,new:x.sourceX,groupSame:spatial[x.oldX]===spatial[x.sourceX],centralSame:["中","中侧"].includes(x.oldX)===["中","中侧"].includes(x.sourceX)}));
 const checks=[rows.length===300,bad.length===2,bad.map(x=>x.line).join(",")==="90,132",scores.reduce((s,x)=>s+x.inclusive,0)===298,scores.reduce((s,x)=>s+x.exclusive,0)===60,phase.filter(x=>x.match===298).map(x=>x.p).join(",")==="29",new Set(base.map(x=>x.raw)).size===60,E.every(e=>groups.filter(x=>x===e).length===12),oldCompare.every(x=>x.delta===30),align.filter(x=>x.same===60).map(x=>x.p).join(",")==="1,31",perDay.every(x=>x.shiftedGroup===x.small),perDay.filter(x=>x.centerBase).length===12,perDay.filter(x=>x.centerExtended).length===36,yearly.every(x=>x.unique===18),perDay.every(x=>x.modelCount===5),audit.length===1,audit.every(x=>x.groupSame&&x.centralSame),prev.checks===25];
 if(!checks.every(Boolean))throw Error(JSON.stringify({checks,bad,scores,align:align.filter(x=>x.same===60),yearly,audit}));return {scope:"Independent transcription of IHP Shifa electronic abstract lines 83–132, not original silk. Inclusive offsets and 366 compilation algebra; five-direction projection of Xingde corners is a diagnostic convention, not historically adjudicated. No Tianyi nine-state spatial mapping assumed.",checks:checks.length,rows,bad,scores,phase,base,groups,align,yearly,oldCompare,perDay,audit};
}
const paths=["原始证据/GZ675_刑德四五宫年游与六日中央跳转反证实际输出_chatgpt.json","原始证据/GZ676_刑德七日门控与上朔双历时钟具名反证实际输出_chatgpt.json"];console.log(JSON.stringify(run(...paths.map((path,i)=>JSON.parse(fs.readFileSync(process.argv[i+2]??path,'utf8'))))));
