import {readFileSync} from 'node:fs';
function run(old){
const terms="雨水 春分 谷雨 小满 夏至 大暑 处暑 秋分 霜降 小雪 冬至 大寒".split(" "),monthLengths=old.monthLengths;
const q=[[1,16,"戊申","亥初一"],[2,17,"己卯","辰初三"],[3,18,"己酉","酉正一"],[4,19,"庚辰","寅正三"],[5,20,"庚戌",null],[6,23,null,null],[7,22,"辛亥","午正一"],[8,23,"辛巳","亥正三"],[9,25,"壬子","巳初初"],[10,25,"壬午","戌初二"],[11,26,"癸丑","卯正初"],[12,26,"癸未","申正二"]];
const a=[null,[2,19,"辛巳","酉初初",6],[3,23,"甲寅","卯正三",8],[4,24,"乙酉","未初一",10],[5,24,"甲寅","寅初一",12],[6,25,"甲申","辰正初",14],[7,26,"乙卯","申正三",16],[9,1,"戊子","戌初二",20],[10,3,"庚申","亥初一",22],[11,3,"庚寅",null,24],[11,29,"丙辰",null,24],[12,27,"甲申","辰初一",26]];
const ord=(x)=>monthLengths.slice(0,x[0]-1).reduce((s,v)=>s+v,0)+x[1]-1;
const cycle=Array.from({length:60},(_,i)=>"甲乙丙丁戊己庚辛壬癸"[i%10]+"子丑寅卯辰巳午未申酉戌亥"[i%12]);
const day=x=>cycle[(29+ord(x))%60];
const clock=x=>{const b="子丑寅卯辰巳午未申酉戌亥".indexOf(x[0]),p=x[1]==="正"?1:0,k="初一二三四".indexOf(x[2]);return ((2*b+p+23)%24)*25+6*k;};
const rows=terms.map((term,i)=>{let s=a[i],t=q[i],d=s?ord(s)-ord(t):null;return {term,q:t,start:s,dayDifference:d,oldDifference:old.models.baoyou[i],residual:s?d-old.models.baoyou[i]:null,hidden:old.rows[i].hidden,qDayMatches:t[2]===null?null:day(t)===t[2],startDayMatches:s?day(s)===s[2]:null,conditionalSixthKe:s&&s[3]&&t[3]?600*d+clock(s[3])-clock(t[3]):null};});
const alt={term:"大暑",qDaily:[6,22,"辛巳"],start:a[5],dayDifference:ord(a[5])-ord([6,22]),headingDayDifference:rows[5].dayDifference};
const known=rows.filter(x=>x.start),time=known.filter(x=>x.conditionalSixthKe!==null);
const tests={eleven:known.length===11,monthLengths:monthLengths.reduce((s,v)=>s+v,0)===354,qSexagenary:rows.filter(x=>x.qDayMatches!==null).every(x=>x.qDayMatches),startSexagenary:known.every(x=>x.startDayMatches),onlyDashu:known.filter(x=>x.residual!==0).map(x=>x.term).join()==="大暑",dailyAlternative:alt.dayDifference===old.models.baoyou[5]&&alt.headingDayDifference===2,missingRain:rows[0].start===null,strictlyPositive:known.every(x=>x.dayDifference>0),timePairs:time.length===7,quantum:time.every(x=>Math.abs(x.conditionalSixthKe-600*x.dayDifference)<600)};
for(let [k,v] of Object.entries(tests))if(!v)throw Error(k+" "+JSON.stringify(rows));
return {rows,alt,summary:{n:known.length,headingTotal:known.reduce((s,x)=>s+x.dayDifference,0),hidden:known.filter(x=>x.hidden).reduce((s,x)=>s+x.dayDifference,0),visible:known.filter(x=>!x.hidden).reduce((s,x)=>s+x.dayDifference,0),timePairs:time.length},tests};
}
const old=JSON.parse(readFileSync(new URL('../原始证据/GZ1002_会天历原页换位留验与四正宿度隐蔽窗口实际输出_chatgpt.json',import.meta.url),'utf8'));
console.log(JSON.stringify(run(old),null,2));
