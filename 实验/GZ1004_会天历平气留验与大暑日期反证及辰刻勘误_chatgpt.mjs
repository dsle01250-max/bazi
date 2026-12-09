import {readFileSync} from 'node:fs';
function run(old){
const m=old.rows.length===12?[30,29,30,29,29,30,29,29,30,30,30,29]:null,terms="立春 雨水 惊蛰 春分 清明 谷雨 立夏 小满 芒种 夏至 小暑 大暑 立秋 处暑 白露 秋分 寒露 霜降 立冬 小雪 大雪 冬至 小寒 大寒".split(" ");
const q=[[1,1,"申正初"],[1,16,"亥初一"],[2,2,"丑正二"],[2,17,"辰初三"],[3,3,"未初初"],[3,18,"酉正一"],[4,3,"子初二"],[4,19,"寅正三"],[5,5,"巳正初"],[5,20,null],[6,6,"戌正二"],[6,23,null],[7,7,"辰初初"],[7,22,"午正一"],[8,8,"酉初二"],[8,23,"亥正三"],[9,10,"寅初四"],[9,25,"巳初初"],[10,10,"未正一"],[10,25,"戌初二"],[11,11,"子正四"],[11,26,"卯正初"],[12,11,"午初一"],[12,26,"申正二"]];
const ord=a=>m.slice(0,a[0]-1).reduce((s,x)=>s+x,0)+a[1]-1,clock=x=>((2*"子丑寅卯辰巳午未申酉戌亥".indexOf(x[0])+(x[1]==="正"?1:0)+23)%24)*25+6*"初一二三四".indexOf(x[2]);
const a=q.map((x,i)=>({i,term:terms[i],q:x,ord:ord(x),t:x[2]===null?null:600*ord(x)+clock(x[2])}));
const anchor=a[0].t,step=a[1].t-anchor,expected=i=>anchor+step*i,known=a.filter(x=>x.t!==null),hold=known.filter(x=>x.i>1).map(x=>({term:x.term,delta:x.t-expected(x.i)})),max=Math.max(...hold.map(x=>Math.abs(x.delta)));
const dashu=[22,23].map(d=>{const cs=[..."子丑寅卯辰巳午未申酉戌亥"].map(b=>({b,delta:600*ord([6,d])+clock(b+"初三")-expected(11)}));return {d,candidates:cs,best:cs.reduce((a,b)=>Math.abs(a.delta)<Math.abs(b.delta)?a:b)}});
const corrections=[{term:"夏至",old:"寅初一",now:"未初一",page:12},{term:"霜降",old:"亥初一",now:"亥初三",page:22},{term:"小雪",old:null,now:"卯初初",page:24},{term:"冬至",old:null,now:"亥初初",page:24}];
const change=old.rows.filter(x=>x.start).map(x=>{let c=corrections.find(y=>y.term===x.term);let start=[...x.start];if(c)start[3]=c.now;let qt=a.find(y=>y.term===x.term);return {term:x.term,start,q:qt.q,interval:qt.t===null||!start[3]?null:600*ord(start)+clock(start[3])-qt.t,oldInterval:x.conditionalSixthKe};});
const tests={anchors:anchor===400&&step===9131,known:known.length===22&&hold.length===20,holdout:max===4,missing:a.filter(x=>x.t===null).map(x=>x.term).join()==="夏至,大暑",dashu22:dashu[0].best.b==="丑"&&dashu[0].best.delta===2,dashu23:dashu[1].best.b==="丑"&&dashu[1].best.delta===602,allCandidates:dashu.every(x=>x.candidates.length===12),corrections:corrections.every(c=>old.rows.find(x=>x.term===c.term).start[3]===c.old),timePairs:change.filter(x=>x.interval!==null).length===9,october:change.find(x=>x.term==="霜降").interval-change.find(x=>x.term==="霜降").oldInterval===12};
for(const [k,v] of Object.entries(tests))if(!v)throw Error(k+" "+JSON.stringify({dashu,change,max}));
return {clockModel:"nominal 100 ke per day; 600 sixth-ke per civil day; zi chu 23h and zi zheng 0h; 立夏 其夜 treated as 23h on printed date",a,anchor,step,stepDays:step/600,impliedYear:step*24/600,hold,max,dashu,corrections,change,tests};}
const old=JSON.parse(readFileSync(new URL('../原始证据/GZ1003_会天历十一换位原影与大暑双日界异文实际输出_chatgpt.json',import.meta.url),'utf8'));
console.log(JSON.stringify(run(old),null,2));
