# GZ468 登科录出生日期与六十日时贵格检验
2026-12-02；前驱 8b778f458ca7aabecdc2a3949b8709bcad8e7b74。
## 原典与证据
《绍兴十八年同年小录》https://www.shidianguji.com/book/SK0897/chapter/1lln5sob139k6 L18 与 https://ctext.org/wiki.pl?chapter=278667&if=gb&remap=gb 条9 董德元年53十月初五。以1148虚岁反推1096，chengxua https://www.chengxua.com/lishi/LiaoJinYuan_calendars_simp.html L2495–2508 绍圣三年十月丁巳朔10/19儒略，初五10/23。JDN+49模60复算辛酉，年丙子。《五行精纪》卷四 https://www.001h.cn/dianji/五行精纪/第1段/ 丙子戊戌辛酉丙申。登科录未载时支时干；不计独立D→H证据。戊戌为节月候选，太阳近似黄经计算（低阶太阳公式，仅诊断、非精密星历/古历原术）与195–225°戌月相容，不把阴历十月直接当亥月。宋史31 https://zh.wikisource.org/zh-hans/宋史/卷031 1155董任参政；命书52/59岁恰年差而非精确周岁（登科时虚岁53、1155虚岁60）；不声称年龄完全吻合。生年1096晚于1059；网络1097/1164与1096/1163不同，不裁卒年。尚康裕未获可独立识别生日来源，且连写姓名/官称有歧义。
《五行精纪》卷十 https://www.shidianguji.com/book/NGJ892411999013122114408/chapter/1lmyja469rqk3 L75–79 明言遁月从年、遁时从日，主本双锚，非证明日干唯一主轴。殆知阁 https://daizhige.org/易藏/术数/五行精纪.html L1623–1688 释日时贵格60日表，逐行仅抽明写时柱，排除六丙、六辛、六壬附加规则及断语，不补缺。辛未日续行己亥归入同日。手工转录，原影未核。248词、247合法干支、241匹配；六不匹配一非法。海虞瞿氏藏本识典同卷L150–203、393–421对勘：甲戌辛卯、丙子甲申、癸丑丙寅、癸卯辛丑仍见，乙丑辛未异作癸未（支持模型），丙寅乙亥该电子本不载，癸卯癸辛异作癸亥（支持模型）。识典另本 https://www.shidianguji.com/book/NGJ8922621209348/chapter/1lnvyvc5tli5f L354–382 同样保留癸丑丙寅、癸卯辛丑及癸亥。另异本新增的乙丑乙卯、乙酉乙卯、丙申戊午等异常未全量统计，不以选择性异文替代整个版本。原表末句明说神白经注语或引用或附入，不能将整个表归神白经或1059前。98%近似一致仅检验时干编码，不检验贵格吉凶。
《遁甲演义》四库卷二 https://zh.wikisource.org/zh/遁甲演義_(四庫全書本)/卷2 十组同表，另丙戌三奇入墓，未证明戌亥跳过早期明文。《奇门宝鉴御定》https://zh.wikisource.org/zh-hans/奇门宝鉴御定 L272–277 明确庚加午逆行越戌亥及逆数五干；清代汇编有唐徐道符题名的源流段，不把该段全书署唐。没有新增早期跳过明文。
P.4071据论文 https://www.academia.edu/145350781/ 敦煌开宝七年星命书新探（检索返回完整题名与转录）庚寅丙戌月己巳日房日兔申时；时只见申，模型预测壬申但不能补作原文。钮卫星相关研究 https://www.scribd.com/document/747493610/ 指出前三柱完整时柱只支；小运男女固定起点与出生时柱起运可区分，待读取原写本及完整行年条文，非新增D→H直接证据。
## 实际V8
```js
const input="甲子 丙寅 己巳 辛未 乙亥\n甲寅 甲子 乙丑 丙寅 戊辰 己巳 辛未\n甲辰 乙丑 丙寅 庚午 甲戌\n甲午 甲子 辛未 壬申 癸酉\n甲申 乙丑 丙寅 己巳 辛未 壬申 乙亥\n甲戌 甲子 丙寅 辛卯 乙亥\n乙丑 戊寅 己卯 辛未 甲申 乙酉 丁亥\n乙卯 丙子 己卯 壬午 甲申\n乙巳 丙子 壬午 甲申 丙戌 丁亥\n乙未 丙子 己卯 丁亥\n乙酉 丙子 己卯 丁亥 庚辰\n乙亥 丙子 庚辰 甲申\n丙子 壬辰 癸巳 甲申\n丙寅 己丑 乙亥 庚寅 辛卯 癸巳\n丙辰 庚寅 甲午 己亥\n丙午 壬辰 癸巳 丙申 戊戌 己亥\n丙申 戊子 己丑 癸巳\n丙戌 己丑 辛卯 癸巳 甲午 丙申\n丁丑 壬寅 丙午 戊申\n丁卯 壬寅 甲辰 丙午 辛亥\n丁巳 庚子 辛丑 壬寅 丙午 丁未\n丁未 壬寅 丙午 庚戌\n丁酉 壬寅 甲辰 丙午 辛亥\n丁亥 壬寅 甲辰 丙午\n戊子 甲寅 乙卯 丁巳 戊午\n戊寅 甲寅 丁巳 癸亥\n戊辰 丁巳 庚申 癸亥 乙卯\n戊午 甲寅 丁巳 癸亥\n戊申 壬子 丁巳 己未\n戊戌 乙卯 丁巳 己未\n己丑 甲子 庚午 壬申 甲戌 丙寅\n己卯 丙寅 庚午 甲戌 乙亥\n己巳 甲子 庚午 甲戌 乙亥\n己未 甲子 庚午 丙寅\n己酉 丙寅 庚午 辛未 壬申\n己亥 丙寅 庚午 壬申 乙亥\n庚子 丙子 甲申 丁亥\n庚寅 丁丑 癸未 甲申 戊寅 辛巳 丁亥\n庚辰 辛巳 壬午 甲申 乙酉\n庚午 丙子 癸未 甲申 丁亥\n庚申 丁丑 甲申 乙酉\n庚戌 丙子 戊寅 壬午 癸未 甲申\n辛丑 戊子 己丑 庚寅 癸巳 丙申 丁酉 己亥\n辛卯 庚寅 戊子 丙申\n辛巳 庚寅 戊子 癸巳 甲午 丙申 丁酉\n辛未 戊子 庚寅 壬辰 丁酉 丙申 己亥\n辛酉 戊子 庚寅 壬辰 癸巳 丙申 丁酉\n辛亥 戊子 庚寅 壬辰 丁酉\n壬子 辛丑 壬寅 丙午 辛亥\n壬寅 庚子 壬寅 丁未 辛亥\n壬辰 壬寅 甲辰 己酉 辛亥\n壬午 壬寅 癸卯 甲辰 丁未 辛亥\n壬申 庚子 壬寅 甲辰 乙巳 辛亥\n壬戌 壬寅 庚戌 辛亥\n癸丑 甲寅 丙寅 戊午 庚申 癸亥\n癸卯 癸丑 乙卯 辛丑 癸辛\n癸巳 壬子 甲寅 庚申\n癸未 甲寅 丙辰 癸亥\n癸酉 丙辰 庚申 癸亥\n癸亥 壬子 甲寅 戊午 庚申 癸亥";
function run(input){
const s="甲乙丙丁戊己庚辛壬癸",b="子丑寅卯辰巳午未申酉戌亥";
const rows=input.split("\n").map(line=>{let [d,...hours]=line.split(" ");return {d,hours:hours.map(h=>{let i=b.indexOf(h[1]),j=s.indexOf(d[0]),k=s.indexOf(h[0]);return {h,pred:i<0?null:s[(2*j+i)%10]+h[1],valid:i>=0&&k>=0,match:i>=0&&(2*j+i)%10===k}})}});
const all=rows.flatMap(x=>x.hours.map(h=>({...h,d:x.d})));
const jd=(y,m,d)=>{let a=Math.floor((14-m)/12),z=y+4800-a,c=m+12*a-3;return d+Math.floor((153*c+2)/5)+365*z+Math.floor(z/4)-32083};
const day=i=>s[i%10]+b[i%12];const birth=jd(1096,10,23),start=jd(1096,10,19);
const yy=1148-53+1,Y=(yy-4)%60;
const t=(birth-2451545)/36525,rad=Math.PI/180,mod=x=>(x%360+360)%360,L=mod(280.46646+36000.76983*t+.0003032*t*t),M=mod(357.52911+35999.05029*t-.0001537*t*t),C=(1.914602-.004817*t-.000014*t*t)*Math.sin(M*rad)+(.019993-.000101*t)*Math.sin(2*M*rad)+.000289*Math.sin(3*M*rad),solar=mod(L+C-.00569-.00478*Math.sin((125.04-1934.136*t)*rad));
return {rows:rows.length,total:all.length,valid:all.filter(x=>x.valid).length,matched:all.filter(x=>x.match).length,errors:all.filter(x=>!x.match),byBranch:[...b].map(h=>({h,n:all.filter(x=>x.h[1]===h).length,match:all.filter(x=>x.h[1]===h&&x.match).length})),dong:{birthYear:yy,yearPillar:day(Y),startJDN:start,startPillar:day((start+49)%60),birthJDN:birth,dayPillar:day((birth+49)%60),solarApprox:solar,solarMonthPillar:s[(2*(Y%10)+2+8)%10]+"戌",hourPillarConditional:s[(2*((birth+49)%10)+8)%10]+"申",age1148:1148-yy+1,age1155:1155-yy+1,elapsedYearDiff:[1148-yy,1155-yy]}};
}
console.log(JSON.stringify(run(input),null,2));
```
## 实际结果
```json
{
  "rows": 60,
  "total": 248,
  "valid": 247,
  "matched": 241,
  "errors": [
    {
      "h": "辛卯",
      "pred": "丁卯",
      "valid": true,
      "match": false,
      "d": "甲戌"
    },
    {
      "h": "辛未",
      "pred": "癸未",
      "valid": true,
      "match": false,
      "d": "乙丑"
    },
    {
      "h": "甲申",
      "pred": "丙申",
      "valid": true,
      "match": false,
      "d": "丙子"
    },
    {
      "h": "乙亥",
      "pred": "己亥",
      "valid": true,
      "match": false,
      "d": "丙寅"
    },
    {
      "h": "丙寅",
      "pred": "甲寅",
      "valid": true,
      "match": false,
      "d": "癸丑"
    },
    {
      "h": "辛丑",
      "pred": "癸丑",
      "valid": true,
      "match": false,
      "d": "癸卯"
    },
    {
      "h": "癸辛",
      "pred": null,
      "valid": false,
      "match": false,
      "d": "癸卯"
    }
  ],
  "byBranch": [
    {
      "h": "子",
      "n": 27,
      "match": 27
    },
    {
      "h": "丑",
      "n": 13,
      "match": 12
    },
    {
      "h": "寅",
      "n": 41,
      "match": 40
    },
    {
      "h": "卯",
      "n": 12,
      "match": 11
    },
    {
      "h": "辰",
      "n": 16,
      "match": 16
    },
    {
      "h": "巳",
      "n": 20,
      "match": 20
    },
    {
      "h": "午",
      "n": 24,
      "match": 24
    },
    {
      "h": "未",
      "n": 14,
      "match": 13
    },
    {
      "h": "申",
      "n": 29,
      "match": 28
    },
    {
      "h": "酉",
      "n": 10,
      "match": 10
    },
    {
      "h": "戌",
      "n": 8,
      "match": 8
    },
    {
      "h": "亥",
      "n": 33,
      "match": 32
    }
  ],
  "dong": {
    "birthYear": 1096,
    "yearPillar": "丙子",
    "startJDN": 2121664,
    "startPillar": "丁巳",
    "birthJDN": 2121668,
    "dayPillar": "辛酉",
    "solarApprox": 216.58923434826875,
    "solarMonthPillar": "戊戌",
    "hourPillarConditional": "丙申",
    "age1148": 53,
    "age1155": 60,
    "elapsedYearDiff": [
      52,
      59
    ]
  }
}
```
## 状态
原始证据及日志状态增量合并；根状态/research-log此前读空不覆盖；E4不升格/E5 OPEN，CLI/CI/P1–P8 NOT_RUN；原影、独立1059前D→H、神白经年代、早期戌亥规则、D/H日界、完整月序边缘均未闭。main/master冻结。