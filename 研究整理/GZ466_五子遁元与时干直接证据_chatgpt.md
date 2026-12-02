# GZ466 五子遁元与时干直接证据
2026-12-02；前驱 b9629b532fffe9be36318b7574835276d45e18b8。
## 实查文本及版本
1. 京都大学人文科学研究所公开《五行大義》卷二校录 https://www.zinbun.kyoto-u.ac.jp/~takeda/kyoudou/gogyou/gogyoutaigi/gogyo_gogyo_02_g.html L24 作甲己之日夜半起甲子；识典 https://www.shidianguji.com/zh/book/CADAL01025957/chapter/1l3dfs54eqsdl 及维基卷二L156作甲巳。卷四识典 https://www.shidianguji.com/book/CZBZZ173/chapter/1kxs2rz09qjvf L16 遁甲起元明作甲己。京都文本与同书卷四相互支持甲己校读，尚非日本古抄本图像核验。
2. 《太白阴经》卷九 https://zh.wikisource.org/wiki/太白陰經/卷九 L154–158 五子遁元完整五对（首对电子原读甲巳，校读甲己）、L185五日六十时、L224十时易符、L229–242同日起甲子、乙丑、丁卯、癸酉、甲戌。识典 https://www.shidianguji.com/zh/book/CADAL08000326/chapter/1l1u7jtfcfui0 L52–55、91–95、138–169、181–195 同构，部分例作甲己/甲已。五组以日干为输入非年干。唐李筌著作归属，现存文本后世传本；《四库总目》https://zh.wikisource.org/zh-hant/太白陰經 记十卷著录与八卷传本问题，不能径断卷九每句为唐原文。
3. 《武经总要》后集卷21 https://zh.wikisource.org/zh-hant/武經總要/後集/卷二十一 L394–397 完整甲己等五对并五日六十时周而复始，甲子日寅时用丙、卯时丁卯，L后文甲己日午时庚午。其成书一般说1044，科学院自然科学史研究所 https://ihns.cas.cn/yjcg/xszz/zztj/202212/t20221207_6570689.html 载1043始修1047成书，皆早于1059。该研究所说明现存明清版本源失传南宋绍定本；宋刻已失（另https://www.81.mil.cn/yd_208600/16374702.html）。后集具体段落的早期传承仍须校不同刻本与引用，不能宣称见到1059前实物。两书可能共祖/引承，作为文本交叉支持，不算独立观测。
4. 本轮检索出《遁甲符应经》卷中 https://ctext.org/wiki.pl?chapter=420575&if=gb 条63甲己日子至辰甲乙丙丁戊为旁证，具体版本年代待核，不纳入早期独立计数。
## 数学结构
零基D为日干,h为时支，枚举H=aD+b+ch mod10共1000形式。五组初始表确定a,b，连续时序或非子时实例确定c。各实例为不同条文的文献内部约束，非独立历史出生记录。60日×12时720格与连续时序完全同构，五日60时一周，D→H保留日干mod5而非完整日柱。此为算法层直接支持，不证明命理应用时间/日界细节、实际出生例、传播方向或历史起源。前轮仓库默认分支搜索未完整覆盖研究分支，未声称项目首次发现。
## 实际执行JS
```js
function experiment(){
const stems="甲乙丙丁戊己庚辛壬癸",branches="子丑寅卯辰巳午未申酉戌亥",mod=(x,n)=>(x%n+n)%n;
const anchors=[[0,0],[5,0],[1,2],[6,2],[2,4],[7,4],[3,6],[8,6],[4,8],[9,8]];
const examples=[{source:"太白阴经课式",D:0,h:1,H:1},{source:"太白阴经课式",D:0,h:3,H:3},{source:"太白阴经课式",D:0,h:9,H:9},{source:"太白阴经课式",D:0,h:10,H:0},{source:"武经总要后21",D:0,h:2,H:2},{source:"武经总要后21",D:0,h:3,H:3},{source:"武经总要后21",D:0,h:6,H:6},{source:"武经总要后21",D:5,h:6,H:6}];
let models=[];for(let a=0;a<10;a++)for(let b=0;b<10;b++)for(let c=0;c<10;c++){let H=(D,h)=>mod(a*D+b+c*h,10);models.push({a,b,c,anchor:anchors.filter(([D,z])=>H(D,0)===z).length,examples:examples.filter(e=>H(e.D,e.h)===e.H).length,step:c===1})}
const seq=Array.from({length:60},(_,n)=>{let d=Math.floor(n/12),h=n%12;return {n,D:stems[d],h:branches[h],stem:stems[(2*d+h)%10],index:(12*d+h)%60,pair:stems[n%10]+branches[n%12]};});
const cyclic=Array.from({length:60},(_,n)=>Array.from({length:12},(_,h)=>{let d=n%10;return {n,h,H:(2*d+h)%10,index:(12*n+h)%60,continuous:(2*d+h)%10===(12*n+h)%10}})).flat();
return {counts:{all:models.length,onePair:models.filter(m=>m.b===0&&5*m.a%10===0).length,fullAnchors:models.filter(m=>m.anchor===10).length,anchorsAndExamples:models.filter(m=>m.anchor===10&&m.examples===examples.length).map(({a,b,c})=>({a,b,c})),anchorsAndStep:models.filter(m=>m.anchor===10&&m.step).map(({a,b,c})=>({a,b,c})),continuous:cyclic.filter(x=>x.continuous).length,n:cyclic.length,uniqueInFiveDays:new Set(seq.map(x=>x.pair)).size,dayBoundary:seq.filter(x=>x.h==="子"||x.h==="亥").map(x=>({day:x.D,pair:x.pair,h:x.h}))},anchors,examples,seq};
}
console.log(JSON.stringify(experiment(),null,2));
```
## 实际输出
```json
{
 "counts": {
  "all": 1000,
  "onePair": 50,
  "fullAnchors": 10,
  "anchorsAndExamples": [
   {
    "a": 2,
    "b": 0,
    "c": 1
   }
  ],
  "anchorsAndStep": [
   {
    "a": 2,
    "b": 0,
    "c": 1
   }
  ],
  "continuous": 720,
  "n": 720,
  "uniqueInFiveDays": 60,
  "dayBoundary": [
   {
    "day": "甲",
    "pair": "甲子",
    "h": "子"
   },
   {
    "day": "甲",
    "pair": "乙亥",
    "h": "亥"
   },
   {
    "day": "乙",
    "pair": "丙子",
    "h": "子"
   },
   {
    "day": "乙",
    "pair": "丁亥",
    "h": "亥"
   },
   {
    "day": "丙",
    "pair": "戊子",
    "h": "子"
   },
   {
    "day": "丙",
    "pair": "己亥",
    "h": "亥"
   },
   {
    "day": "丁",
    "pair": "庚子",
    "h": "子"
   },
   {
    "day": "丁",
    "pair": "辛亥",
    "h": "亥"
   },
   {
    "day": "戊",
    "pair": "壬子",
    "h": "子"
   },
   {
    "day": "戊",
    "pair": "癸亥",
    "h": "亥"
   }
  ]
 },
 "anchors": [
  [
   0,
   0
  ],
  [
   5,
   0
  ],
  [
   1,
   2
  ],
  [
   6,
   2
  ],
  [
   2,
   4
  ],
  [
   7,
   4
  ],
  [
   3,
   6
  ],
  [
   8,
   6
  ],
  [
   4,
   8
  ],
  [
   9,
   8
  ]
 ],
 "examples": [
  {
   "source": "太白阴经课式",
   "D": 0,
   "h": 1,
   "H": 1
  },
  {
   "source": "太白阴经课式",
   "D": 0,
   "h": 3,
   "H": 3
  },
  {
   "source": "太白阴经课式",
   "D": 0,
   "h": 9,
   "H": 9
  },
  {
   "source": "太白阴经课式",
   "D": 0,
   "h": 10,
   "H": 0
  },
  {
   "source": "武经总要后21",
   "D": 0,
   "h": 2,
   "H": 2
  },
  {
   "source": "武经总要后21",
   "D": 0,
   "h": 3,
   "H": 3
  },
  {
   "source": "武经总要后21",
   "D": 0,
   "h": 6,
   "H": 6
  },
  {
   "source": "武经总要后21",
   "D": 5,
   "h": 6,
   "H": 6
  }
 ],
 "seq": [
  {
   "n": 0,
   "D": "甲",
   "h": "子",
   "stem": "甲",
   "index": 0,
   "pair": "甲子"
  },
  {
   "n": 1,
   "D": "甲",
   "h": "丑",
   "stem": "乙",
   "index": 1,
   "pair": "乙丑"
  },
  {
   "n": 2,
   "D": "甲",
   "h": "寅",
   "stem": "丙",
   "index": 2,
   "pair": "丙寅"
  },
  {
   "n": 3,
   "D": "甲",
   "h": "卯",
   "stem": "丁",
   "index": 3,
   "pair": "丁卯"
  },
  {
   "n": 4,
   "D": "甲",
   "h": "辰",
   "stem": "戊",
   "index": 4,
   "pair": "戊辰"
  },
  {
   "n": 5,
   "D": "甲",
   "h": "巳",
   "stem": "己",
   "index": 5,
   "pair": "己巳"
  },
  {
   "n": 6,
   "D": "甲",
   "h": "午",
   "stem": "庚",
   "index": 6,
   "pair": "庚午"
  },
  {
   "n": 7,
   "D": "甲",
   "h": "未",
   "stem": "辛",
   "index": 7,
   "pair": "辛未"
  },
  {
   "n": 8,
   "D": "甲",
   "h": "申",
   "stem": "壬",
   "index": 8,
   "pair": "壬申"
  },
  {
   "n": 9,
   "D": "甲",
   "h": "酉",
   "stem": "癸",
   "index": 9,
   "pair": "癸酉"
  },
  {
   "n": 10,
   "D": "甲",
   "h": "戌",
   "stem": "甲",
   "index": 10,
   "pair": "甲戌"
  },
  {
   "n": 11,
   "D": "甲",
   "h": "亥",
   "stem": "乙",
   "index": 11,
   "pair": "乙亥"
  },
  {
   "n": 12,
   "D": "乙",
   "h": "子",
   "stem": "丙",
   "index": 12,
   "pair": "丙子"
  },
  {
   "n": 13,
   "D": "乙",
   "h": "丑",
   "stem": "丁",
   "index": 13,
   "pair": "丁丑"
  },
  {
   "n": 14,
   "D": "乙",
   "h": "寅",
   "stem": "戊",
   "index": 14,
   "pair": "戊寅"
  },
  {
   "n": 15,
   "D": "乙",
   "h": "卯",
   "stem": "己",
   "index": 15,
   "pair": "己卯"
  },
  {
   "n": 16,
   "D": "乙",
   "h": "辰",
   "stem": "庚",
   "index": 16,
   "pair": "庚辰"
  },
  {
   "n": 17,
   "D": "乙",
   "h": "巳",
   "stem": "辛",
   "index": 17,
   "pair": "辛巳"
  },
  {
   "n": 18,
   "D": "乙",
   "h": "午",
   "stem": "壬",
   "index": 18,
   "pair": "壬午"
  },
  {
   "n": 19,
   "D": "乙",
   "h": "未",
   "stem": "癸",
   "index": 19,
   "pair": "癸未"
  },
  {
   "n": 20,
   "D": "乙",
   "h": "申",
   "stem": "甲",
   "index": 20,
   "pair": "甲申"
  },
  {
   "n": 21,
   "D": "乙",
   "h": "酉",
   "stem": "乙",
   "index": 21,
   "pair": "乙酉"
  },
  {
   "n": 22,
   "D": "乙",
   "h": "戌",
   "stem": "丙",
   "index": 22,
   "pair": "丙戌"
  },
  {
   "n": 23,
   "D": "乙",
   "h": "亥",
   "stem": "丁",
   "index": 23,
   "pair": "丁亥"
  },
  {
   "n": 24,
   "D": "丙",
   "h": "子",
   "stem": "戊",
   "index": 24,
   "pair": "戊子"
  },
  {
   "n": 25,
   "D": "丙",
   "h": "丑",
   "stem": "己",
   "index": 25,
   "pair": "己丑"
  },
  {
   "n": 26,
   "D": "丙",
   "h": "寅",
   "stem": "庚",
   "index": 26,
   "pair": "庚寅"
  },
  {
   "n": 27,
   "D": "丙",
   "h": "卯",
   "stem": "辛",
   "index": 27,
   "pair": "辛卯"
  },
  {
   "n": 28,
   "D": "丙",
   "h": "辰",
   "stem": "壬",
   "index": 28,
   "pair": "壬辰"
  },
  {
   "n": 29,
   "D": "丙",
   "h": "巳",
   "stem": "癸",
   "index": 29,
   "pair": "癸巳"
  },
  {
   "n": 30,
   "D": "丙",
   "h": "午",
   "stem": "甲",
   "index": 30,
   "pair": "甲午"
  },
  {
   "n": 31,
   "D": "丙",
   "h": "未",
   "stem": "乙",
   "index": 31,
   "pair": "乙未"
  },
  {
   "n": 32,
   "D": "丙",
   "h": "申",
   "stem": "丙",
   "index": 32,
   "pair": "丙申"
  },
  {
   "n": 33,
   "D": "丙",
   "h": "酉",
   "stem": "丁",
   "index": 33,
   "pair": "丁酉"
  },
  {
   "n": 34,
   "D": "丙",
   "h": "戌",
   "stem": "戊",
   "index": 34,
   "pair": "戊戌"
  },
  {
   "n": 35,
   "D": "丙",
   "h": "亥",
   "stem": "己",
   "index": 35,
   "pair": "己亥"
  },
  {
   "n": 36,
   "D": "丁",
   "h": "子",
   "stem": "庚",
   "index": 36,
   "pair": "庚子"
  },
  {
   "n": 37,
   "D": "丁",
   "h": "丑",
   "stem": "辛",
   "index": 37,
   "pair": "辛丑"
  },
  {
   "n": 38,
   "D": "丁",
   "h": "寅",
   "stem": "壬",
   "index": 38,
   "pair": "壬寅"
  },
  {
   "n": 39,
   "D": "丁",
   "h": "卯",
   "stem": "癸",
   "index": 39,
   "pair": "癸卯"
  },
  {
   "n": 40,
   "D": "丁",
   "h": "辰",
   "stem": "甲",
   "index": 40,
   "pair": "甲辰"
  },
  {
   "n": 41,
   "D": "丁",
   "h": "巳",
   "stem": "乙",
   "index": 41,
   "pair": "乙巳"
  },
  {
   "n": 42,
   "D": "丁",
   "h": "午",
   "stem": "丙",
   "index": 42,
   "pair": "丙午"
  },
  {
   "n": 43,
   "D": "丁",
   "h": "未",
   "stem": "丁",
   "index": 43,
   "pair": "丁未"
  },
  {
   "n": 44,
   "D": "丁",
   "h": "申",
   "stem": "戊",
   "index": 44,
   "pair": "戊申"
  },
  {
   "n": 45,
   "D": "丁",
   "h": "酉",
   "stem": "己",
   "index": 45,
   "pair": "己酉"
  },
  {
   "n": 46,
   "D": "丁",
   "h": "戌",
   "stem": "庚",
   "index": 46,
   "pair": "庚戌"
  },
  {
   "n": 47,
   "D": "丁",
   "h": "亥",
   "stem": "辛",
   "index": 47,
   "pair": "辛亥"
  },
  {
   "n": 48,
   "D": "戊",
   "h": "子",
   "stem": "壬",
   "index": 48,
   "pair": "壬子"
  },
  {
   "n": 49,
   "D": "戊",
   "h": "丑",
   "stem": "癸",
   "index": 49,
   "pair": "癸丑"
  },
  {
   "n": 50,
   "D": "戊",
   "h": "寅",
   "stem": "甲",
   "index": 50,
   "pair": "甲寅"
  },
  {
   "n": 51,
   "D": "戊",
   "h": "卯",
   "stem": "乙",
   "index": 51,
   "pair": "乙卯"
  },
  {
   "n": 52,
   "D": "戊",
   "h": "辰",
   "stem": "丙",
   "index": 52,
   "pair": "丙辰"
  },
  {
   "n": 53,
   "D": "戊",
   "h": "巳",
   "stem": "丁",
   "index": 53,
   "pair": "丁巳"
  },
  {
   "n": 54,
   "D": "戊",
   "h": "午",
   "stem": "戊",
   "index": 54,
   "pair": "戊午"
  },
  {
   "n": 55,
   "D": "戊",
   "h": "未",
   "stem": "己",
   "index": 55,
   "pair": "己未"
  },
  {
   "n": 56,
   "D": "戊",
   "h": "申",
   "stem": "庚",
   "index": 56,
   "pair": "庚申"
  },
  {
   "n": 57,
   "D": "戊",
   "h": "酉",
   "stem": "辛",
   "index": 57,
   "pair": "辛酉"
  },
  {
   "n": 58,
   "D": "戊",
   "h": "戌",
   "stem": "壬",
   "index": 58,
   "pair": "壬戌"
  },
  {
   "n": 59,
   "D": "戊",
   "h": "亥",
   "stem": "癸",
   "index": 59,
   "pair": "癸亥"
  }
 ]
}
```
## 状态增量
原典电子文本已核，D→H数学结构文本直接见证加强；1059以前著作归属证据与传本断代分级，原影、最早可定年见证、研究分支既有证据去重、出生应用仍未完成。GZ465延长1183月序及B/C判别尚未做。E4不升格/E5 OPEN；CLI/CI/P1–P8 NOT_RUN；根状态及research-log此前读取空不覆盖，合并本文件，main/master冻结。