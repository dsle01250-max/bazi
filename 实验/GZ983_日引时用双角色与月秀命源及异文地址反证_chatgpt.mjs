import fs from 'node:fs';
function run(a,b,c){
const checks=[],check=(v,n)=>{if(!v)throw Error(n);checks.push(n)},S="甲乙丙丁戊己庚辛壬癸",Z="子丑寅卯辰巳午未申酉戌亥",E="木木火火土土金金水水",mod=(a,b)=>(a%b+b)%b;
const gates=[];for(const I of [0,1])for(const U of [0,1])gates.push({I,U,count:I+U,midConstraint:U&&!I?"中年奔驰":null,lateConstraint:I&&!U?"晚年不佳":null,bothQualified:I&&U?"引用得地仍需其他条件":null});
const cases=[
{m:7,d:"辛巳",h:"癸巳",tag:"近贵无权",source:"卷十二L3745"},
{m:8,d:"辛巳",h:"癸巳",tag:"从金得贵",source:"卷十二L3752"},
{m:9,d:"辛巳",h:"癸巳",tag:"金长生奇福",source:"卷十二L3761"},
{m:11,d:"辛巳",h:"丙申",host:"戌",tag:"显达",source:"识典L275–277"},
{m:11,d:"辛巳",h:"丙申",host:"辰",tag:"遇而不遇",source:"识典L275–277"},
{m:12,d:"庚申",h:"丁丑",tag:"全美",source:"识典L265"},
{m:12,d:"庚申",h:"辛巳",tag:"全美",source:"识典L265"},
{m:12,d:"庚申",h:"甲申",tag:"全美",source:"识典L265"},
{m:12,d:"庚申",h:"丙戌",tag:"遇而不遇",source:"识典L265"},
{m:12,d:"庚申",h:"丙子",tag:"遇而不遇",source:"识典L265"},
{m:6,d:"庚寅",h:"甲申",tag:"不能大成",source:"维基L3738"},
{m:10,d:"庚寅",h:"甲申",tag:"失主客",source:"维基L3770"}
].map(x=>{let di=S.indexOf(x.d[0]),hi=S.indexOf(x.h[0]),hz=Z.indexOf(x.h[1]);return {...x,hourLegal:hi===mod(2*di+hz,10),base:[E[di],E[hi]],pair:x.d+x.h}});
const hostRows=Array.from({length:60},(_,i)=>({p:S[i%10]+Z[i%12],stem:i%10===4,xu:i%12===10,chen:i%12===4}));const host={stem:hostRows.filter(x=>x.stem).length,xu:hostRows.filter(x=>x.xu).length,both:hostRows.filter(x=>x.stem&&x.xu).map(x=>x.p),xor:hostRows.filter(x=>x.stem!==x.xu).map(x=>x.p),stemChen:hostRows.filter(x=>x.stem&&x.chen).map(x=>x.p)};
const sourceCases=cases.slice(0,3),hostCases=cases.slice(3,5),dec=cases.slice(5,10);
check(a.counts.sameCountDifferentClass===2&&a.counts.emptyPositionGateCollisions===6,"reuse GZ961 positional counterexamples");
check(b.time.life.find(x=>x.L===75).agree_third_years===225,"reuse GZ262 time distinction no new durations");
check(c.checks.helpNotAlwaysGeneration===true,"reuse GZ944 help not equivalent to generate");
check(gates.length===4&&gates.filter(x=>x.count===1).length===2,"four role states with two singleton");
check(gates.find(x=>x.I===1&&x.U===0).lateConstraint!==null&&gates.find(x=>x.I===0&&x.U===1).midConstraint!==null,"same count different temporal constraints");
check(sourceCases.every(x=>x.pair===sourceCases[0].pair)&&new Set(sourceCases.map(x=>x.tag)).size===3,"same day-hour across months different source labels");
check(hostCases.every(x=>x.pair===hostCases[0].pair&&x.m===11)&&hostCases[0].tag!==hostCases[1].tag,"same month-day-hour different host in Shidian reading");
check(cases.every(x=>x.hourLegal),"12 transcribed entries satisfy modern hour-stem rule");
check(dec.filter(x=>x.tag==="全美").length===3&&dec.filter(x=>x.tag==="遇而不遇").length===2,"conditional five hours on same day in Shidian reading");
check(host.stem===6&&host.xu===5&&host.both.join()==="戊戌"&&host.xor.length===9,"戊 versus 戌 typed candidate sets differ");
check(host.stemChen.join()==="戊辰","stem reading overlaps negative 辰 branch candidate");
return {round:"GZ983",scope:"Text clauses not validated predictions; modern hour-stem compatibility only, not full birth-date reconstruction. 4 Boolean states do not assign unmentioned outcomes. 戊/戌 candidate host sets assume year stem/branch only, not edition verdict.",checks,gates,cases,host,hostRows,old:{position:a.counts,time75:b.time.life.find(x=>x.L===75),help:c.checks.helpNotAlwaysGeneration}};}
const read=p=>JSON.parse(fs.readFileSync(p,'utf8'));
console.log(JSON.stringify(run(read("原始证据/GZ961_福神救助与三元旺相的柱位门控实际输出_chatgpt.json"),read("实验/GZ262_三限空间与相邻柱_实际输出_chatgpt.json"),read("原始证据/GZ944_反鬼作官与三层链式发用及同前缀门控实际输出_chatgpt.json")),null,2));
