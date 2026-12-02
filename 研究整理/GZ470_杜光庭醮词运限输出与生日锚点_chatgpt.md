# GZ470 杜光庭醮词运限输出与生日锚点
2026-12-02；前驱 c0dc60bb3cfff1b205a013d6a541236e7f02dfb1。
## 本轮实际网页检索
1. 广成集卷十三 https://zh.wikisource.org/wiki/廣成集/卷十三 L159–163 胡璠尚书地网醮词，明确大运甲辰、小运丁巳；同卷为个人醮词。未找到胡璠独立生年、生日、年龄、具体醮年，故反演不作历史已知输入。杜光庭850–933（https://zh.daoinfo.org/index.php?title=杜光庭&variant=zh-hans），唐末五代著作归属；传本后出，未核原刻。
2. 御史中丞刘滉九曜醮词 https://zh.wikisource.org/wiki/御史中丞劉滉九曜醮詞 L109–112 大小运与生日相刑，土火照行年，天符飞旗临本宫、支命纳音；说明生日参与下游比较，不等生日生成小运或D→H。
3. 前嘉州团练使司空王宗玠本命词 https://ctext.org/wiki.pl?chapter=65231&if=en 及 https://wk.100ke.info/zh-hant/前嘉州團練使司空王宗玠本命詞 搜索摘录，太岁为六害之辰、小运当岁破之上。后网址打开403，未读全文原影；未取得独立生年、年龄及具体醮年。条件性把六害解释为本命年支与当年太岁、岁破为太岁对冲，采用固定男丙寅起小运及虚岁年差模型；此是可检验预测，不是原文明示王生申年。
4. 全唐文942 https://zh.wikisource.org/wiki/全唐文/卷0942 L143–145 先锋王承遂为祖母九曜醮词，代国太夫人年80、本命乙卯三月十三戊午生。CTP大和九年历表 https://ctext.org/date.pl?entityid=563097&if=gb&remap=gb&year=9 搜索结果三月丙午朔、第13戊午；按杜生卒及虚岁候选835出生、914醮年甲戌；775生854醮年时作者4岁，895生974醮年晚于卒。不能把914当独立定年；CTP表编算来源独立性及原影未核。chengxua/ytliu动态历表查835无法定位正文，未用作核验。未载时干时支。
5. 全唐文937 https://ctext.org/wiki.pl?chapter=304194&if=gb 搜索摘录大小运与生月、本命、土星并列；川主令公南斗醮词 https://zh.wikisource.org/wiki/廣成集_(四庫全書本)/卷08 及 https://ctext.org/wiki.pl?chapter=385093&if=en 多层星曜、大小运、九宫；不将术语并列当算法同源。四库12卷与道藏17卷异（四库提要 https://www.qiwentop.com/ji-zang/si-ku-bie-ji/guang-cheng-ji/），不以12卷缺文判全文无。敦煌P.4071/S.612原影及墓志、早期独立出生时柱本轮未取得，未解决GZ469五岁/54岁边界。
## 实际数学实验
- 胡璠：固定男一岁丙寅顺行反推年龄52 mod60；固定女壬申逆行16 mod60，仅作竞争负控，人物为男。假设52岁，传统月柱下一/上一柱起运，整数首运1..10岁，十年一步，正逆20种条件模型，所得月柱候选，不宣称已经恢复出生月。小运时柱反演60岁×2方向×2年龄口径240形式覆盖60个不同起点；缺年龄时无识别力。
- 王宗玠：12出生支×12年龄余数，固定男起运小支2+a−1，太岁支n+a−1，岁破条件令n=8；若再假设六害为出生年支与太岁，仅留亥年、年龄4 mod12、小运巳。该约束不涉及日时干，独立出生年或醮年可证伪。六害若比较其他地址，结论不成立。
- 代国太夫人：乙卯年与虚岁80及杜生卒，枚举醮年候选（含854，作者4岁应排除），914合理，835三月丙午朔+12=戊午。年龄口径与同年定年仍待独立核验。
## 实际运行JS
```js
function run(){
const S="甲乙丙丁戊己庚辛壬癸",B="子丑寅卯辰巳午未申酉戌亥",m=(x,n)=>(x%n+n)%n,p=x=>S[m(x,10)]+B[m(x,12)],idx=x=>Array.from({length:60},(_,i)=>i).find(i=>p(i)===x);
const ages=[];for(let a=1;a<=120;a++)for(let [sex,start,d] of [["男",idx("丙寅"),1],["女",idx("壬申"),-1]])if(p(start+d*(a-1))==="丁巳")ages.push({sex,a});
const hu=[];for(let t=1;t<=10;t++)for(let dir of [-1,1]){let k=Math.floor((52-t)/10),month=p(idx("甲辰")-dir*(k+1));hu.push({t,dir,k,month})}
const inverse=[];for(let a=1;a<=60;a++)for(let dir of [-1,1])for(let lag of [0,1]){let h=m(idx("丁巳")-dir*(a-lag),60);inverse.push({a,dir,lag,anchor:p(h)})}
const harms=[[0,7],[1,6],[2,5],[3,4],[8,11],[9,10]];
const wang=[];for(let n=0;n<12;n++)for(let a=1;a<=12;a++){let y=m(n+a-1,12),x=m(2+a-1,12);if(m(x-y,12)===6)wang.push({birth:B[n],age:a,year:B[y],small:B[x],harm:harms.some(([u,v])=>u===n&&v===y||u===y&&v===n)})}
const ancestor=[];for(let y=770;y<=933;y++)if(p(y-4)==="乙卯"&&y+79>=850&&y+79<=933)ancestor.push({birth:y,ritual:y+79,ritualGZ:p(y+79-4),day13:p(idx("丙午")+12)});
return {huAges:ages,huMonths:hu,huBirthAnchorForms:inverse.length,huDistinctAnchors:new Set(inverse.map(a=>a.anchor)).size,wangOpposite:wang.length,wangBoth:wang.filter(x=>x.harm),ancestor};
}
console.log(JSON.stringify(run(),null,2))
```
## 输出
```json
{
  "huAges": [
    {
      "sex": "女",
      "a": 16
    },
    {
      "sex": "男",
      "a": 52
    },
    {
      "sex": "女",
      "a": 76
    },
    {
      "sex": "男",
      "a": 112
    }
  ],
  "huMonths": [
    {
      "t": 1,
      "dir": -1,
      "k": 5,
      "month": "庚戌"
    },
    {
      "t": 1,
      "dir": 1,
      "k": 5,
      "month": "戊戌"
    },
    {
      "t": 2,
      "dir": -1,
      "k": 5,
      "month": "庚戌"
    },
    {
      "t": 2,
      "dir": 1,
      "k": 5,
      "month": "戊戌"
    },
    {
      "t": 3,
      "dir": -1,
      "k": 4,
      "month": "己酉"
    },
    {
      "t": 3,
      "dir": 1,
      "k": 4,
      "month": "己亥"
    },
    {
      "t": 4,
      "dir": -1,
      "k": 4,
      "month": "己酉"
    },
    {
      "t": 4,
      "dir": 1,
      "k": 4,
      "month": "己亥"
    },
    {
      "t": 5,
      "dir": -1,
      "k": 4,
      "month": "己酉"
    },
    {
      "t": 5,
      "dir": 1,
      "k": 4,
      "month": "己亥"
    },
    {
      "t": 6,
      "dir": -1,
      "k": 4,
      "month": "己酉"
    },
    {
      "t": 6,
      "dir": 1,
      "k": 4,
      "month": "己亥"
    },
    {
      "t": 7,
      "dir": -1,
      "k": 4,
      "month": "己酉"
    },
    {
      "t": 7,
      "dir": 1,
      "k": 4,
      "month": "己亥"
    },
    {
      "t": 8,
      "dir": -1,
      "k": 4,
      "month": "己酉"
    },
    {
      "t": 8,
      "dir": 1,
      "k": 4,
      "month": "己亥"
    },
    {
      "t": 9,
      "dir": -1,
      "k": 4,
      "month": "己酉"
    },
    {
      "t": 9,
      "dir": 1,
      "k": 4,
      "month": "己亥"
    },
    {
      "t": 10,
      "dir": -1,
      "k": 4,
      "month": "己酉"
    },
    {
      "t": 10,
      "dir": 1,
      "k": 4,
      "month": "己亥"
    }
  ],
  "huBirthAnchorForms": 240,
  "huDistinctAnchors": 60,
  "wangOpposite": 12,
  "wangBoth": [
    {
      "birth": "申",
      "age": 4,
      "year": "亥",
      "small": "巳",
      "harm": true
    }
  ],
  "ancestor": [
    {
      "birth": 775,
      "ritual": 854,
      "ritualGZ": "甲戌",
      "day13": "戊午"
    },
    {
      "birth": 835,
      "ritual": 914,
      "ritualGZ": "甲戌",
      "day13": "戊午"
    }
  ]
}
```
状态日志增量合并；根状态/research-log此前读空未覆盖。未核原影、早期出生D→H、P.4071边界、旧1059 D→H/历元/1183冬至及B/C；CLI/CI/P1–P8 NOT_RUN；E4不升格/E5 OPEN；main/master冻结。