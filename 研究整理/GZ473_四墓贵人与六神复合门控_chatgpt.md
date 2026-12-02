# GZ473 四墓、贵人登天门与六神受制
2026-12-02；前驱 9d2bbe703af141bd8db0166f5e702f7fcde9b621。
## 外部证据与原影校勘
吴羽2017《唐宋四大吉时的理论来源、变化及其实践》 https://www11.ihp.sinica.edu.tw/storage/w2_file/2857pjdPbqn.pdf ，实际打开#page=4成功，零基3截图成功（印刷p248），零基7截图成功（p252）；原PDF无fragment打开失败，后以搜索命中PDF打开。p248影像明确二月河魁庚申日加坤，OCR L60误卯；甲戊庚OCR误甲戌庚，影像乙己非乙巳。天空落乙为引文影像实读，非OCR错误。p249 L77作者说明坤；p255 L242–252先月将加时、再日干昼夜天乙、再天官生克，注35明确批评旧研究将坤误申。该文引《地理新书校理》304–305，不是直接看古书原刻。p253–254 L155–188 引景祐六壬神定经卷二天乙与十二天官。
《武经总要》后20四库电子本 https://zh.wikisource.org/zh-hant/武經總要_(四庫全書本)/後集卷20 及识典 https://www.shidianguji.com/book/SK1390/chapter/1l94varbcsr3i 搜索段落二月庚申申时、天乙临乾、天空临巽，原刻未核。明《武备志》卷187 https://www.shidianguji.com/book/CADAL02092259/chapter/1lb3x0nx4j6lw 搜索摘录三月庚申坤时河魁加坤、丑昼贵临乾；三月/河魁不一致须保留，或月将换键造成而非自动改字。明《三历撮要》 https://www.shidianguji.com/book/CADAL01024431/chapter/1l0a74o1g8hsf 搜索摘录二月庚申艮时、河魁加艮、小吉暮贵临乾，六神最后天空巽，作独立夜例的文本约束（非独立实测）。未核版本年代与原影。景祐六壬神定经 https://www.shidianguji.com/book/CADAL01023818/chapter/1lqbpssl906x2 搜索摘要及吴羽引文支持十日干昼夜表：甲戊庚丑未、乙己子申、丙丁亥酉、辛午寅、壬癸巳卯；CTP https://ctext.org/wiki.pl?chapter=3096771&if=gb 搜索可见、打开失败。后世通行顺逆规则 https://www.mingyisidao.cn/classics/liuren/六壬经纬/ 搜索摘要为十二支落地规则，不直接插入24环奇位，不宣称古24位方向律已恢复。
## 数学分层
T(s)=h+2(s−J) mod24；四墓门控A:h−2J≡1 mod6。天乙取日干昼夜表g，Q=T(g)。六凶将按相对位次k=[1,2,4,−3,−5,−6]，位置P=Q+2ek，e=±1竞争方向；五行地盘采用标准八干、十二支及后天四维乾金坤土艮土巽木，克制为地盘元素克将元素；这是显式候选模型。全域12×24×10×2×2=11520形式（昼夜独立输入、方向独立输入），另用h6..17为昼的固定简化门槛，非古晷漏。原例坤日昼、河魁J10、庚日g1得到Q21乾；顺向六神壬癸甲坤丙巽6/6五行受制，地理引文最后乙与模型巽不同但皆木，不按模型自动改原文。申时Q亥、卯时Q午；夜例艮g7同得Q乾。全域计数是结构枚举，不是历史频率或吉凶效验，不将前后方向自由选择视作实际排盘。按两方向分别比较六神受制、四墓、天门及交集；古24位顺逆及真实昼夜界未闭。
## 实际V8
```js
function run(){
const ring=[..."子癸丑艮寅甲卯乙辰巽巳丙午丁未坤申庚酉辛戌乾亥壬"],el=[..."水水土土木木木木土木火火火火土土金金金金土金水水"],B="子丑寅卯辰巳午未申酉戌亥",D="甲乙丙丁戊己庚辛壬癸",m=(x,n)=>(x%n+n)%n;
const day=[1,0,11,11,1,0,1,6,5,5],night=[7,8,9,9,7,8,7,2,3,3],kill={木:"土",土:"水",水:"火",火:"金",金:"木"},six=[["螣蛇",1,"火"],["朱雀",2,"火"],["勾陈",4,"土"],["玄武",-3,"水"],["白虎",-5,"金"],["天空",-6,"土"]];
function evalcase(j,h,d,n,e){let g=(n?night:day)[d],q=m(h+2*(g-j),24);let f=six.map(([name,k,element])=>{let p=m(q+e*2*k,24);return {name,at:ring[p],element,ground:el[p],ok:kill[el[p]]===element}});return {j:B[j],h:ring[h],d:D[d],n,e,g:B[g],q:ring[q],qIndex:q,A:m(h-2*j,6)===1,door:q===21,B:f.every(x=>x.ok),score:f.filter(x=>x.ok).length,f}}
let all=[];for(let j=0;j<12;j++)for(let h=0;h<24;h++)for(let d=0;d<10;d++)for(let n of [0,1])for(let e of [1,-1])all.push(evalcase(j,h,d,n,e));
const counts=arr=>({n:arr.length,A:arr.filter(x=>x.A).length,B:arr.filter(x=>x.B).length,both:arr.filter(x=>x.A&&x.B).length,door:arr.filter(x=>x.door).length,doorB:arr.filter(x=>x.door&&x.B).length,Adoor:arr.filter(x=>x.A&&x.door).length});
const byQ=Array.from({length:24},(_,q)=>({q:ring[q],plus:all.find(x=>x.qIndex===q&&x.e===1).score,minus:all.find(x=>x.qIndex===q&&x.e===-1).score}));
const clock=all.filter(x=>x.n===(ring.indexOf(x.h)>=6&&ring.indexOf(x.h)<18?0:1));
const old=[evalcase(10,15,6,0,1),evalcase(10,6,6,0,1),evalcase(10,16,6,0,1),evalcase(10,3,6,1,1)];
return {old,byQ,counts:counts(all),forward:counts(all.filter(x=>x.e===1)),reverse:counts(all.filter(x=>x.e===-1)),clock:counts(clock),clockForward:counts(clock.filter(x=>x.e===1)),perD:[...D].map(d=>({d,...counts(clock.filter(x=>x.d===d&&x.e===1))})),byDayNight:[0,1].map(n=>({n,...counts(all.filter(x=>x.n===n&&x.e===1))}))};
}
console.log(JSON.stringify(run(),null,2));
```
## 实际输出
```json
{
  "old": [
    {
      "j": "戌",
      "h": "坤",
      "d": "庚",
      "n": 0,
      "e": 1,
      "g": "丑",
      "q": "乾",
      "qIndex": 21,
      "A": true,
      "door": true,
      "B": true,
      "score": 6,
      "f": [
        {
          "name": "螣蛇",
          "at": "壬",
          "element": "火",
          "ground": "水",
          "ok": true
        },
        {
          "name": "朱雀",
          "at": "癸",
          "element": "火",
          "ground": "水",
          "ok": true
        },
        {
          "name": "勾陈",
          "at": "甲",
          "element": "土",
          "ground": "木",
          "ok": true
        },
        {
          "name": "玄武",
          "at": "坤",
          "element": "水",
          "ground": "土",
          "ok": true
        },
        {
          "name": "白虎",
          "at": "丙",
          "element": "金",
          "ground": "火",
          "ok": true
        },
        {
          "name": "天空",
          "at": "巽",
          "element": "土",
          "ground": "木",
          "ok": true
        }
      ]
    },
    {
      "j": "戌",
      "h": "卯",
      "d": "庚",
      "n": 0,
      "e": 1,
      "g": "丑",
      "q": "午",
      "qIndex": 12,
      "A": false,
      "door": false,
      "B": false,
      "score": 0,
      "f": [
        {
          "name": "螣蛇",
          "at": "未",
          "element": "火",
          "ground": "土",
          "ok": false
        },
        {
          "name": "朱雀",
          "at": "申",
          "element": "火",
          "ground": "金",
          "ok": false
        },
        {
          "name": "勾陈",
          "at": "戌",
          "element": "土",
          "ground": "土",
          "ok": false
        },
        {
          "name": "玄武",
          "at": "卯",
          "element": "水",
          "ground": "木",
          "ok": false
        },
        {
          "name": "白虎",
          "at": "丑",
          "element": "金",
          "ground": "土",
          "ok": false
        },
        {
          "name": "天空",
          "at": "子",
          "element": "土",
          "ground": "水",
          "ok": false
        }
      ]
    },
    {
      "j": "戌",
      "h": "申",
      "d": "庚",
      "n": 0,
      "e": 1,
      "g": "丑",
      "q": "亥",
      "qIndex": 22,
      "A": false,
      "door": false,
      "B": false,
      "score": 3,
      "f": [
        {
          "name": "螣蛇",
          "at": "子",
          "element": "火",
          "ground": "水",
          "ok": true
        },
        {
          "name": "朱雀",
          "at": "丑",
          "element": "火",
          "ground": "土",
          "ok": false
        },
        {
          "name": "勾陈",
          "at": "卯",
          "element": "土",
          "ground": "木",
          "ok": true
        },
        {
          "name": "玄武",
          "at": "申",
          "element": "水",
          "ground": "金",
          "ok": false
        },
        {
          "name": "白虎",
          "at": "午",
          "element": "金",
          "ground": "火",
          "ok": true
        },
        {
          "name": "天空",
          "at": "巳",
          "element": "土",
          "ground": "火",
          "ok": false
        }
      ]
    },
    {
      "j": "戌",
      "h": "艮",
      "d": "庚",
      "n": 1,
      "e": 1,
      "g": "未",
      "q": "乾",
      "qIndex": 21,
      "A": true,
      "door": true,
      "B": true,
      "score": 6,
      "f": [
        {
          "name": "螣蛇",
          "at": "壬",
          "element": "火",
          "ground": "水",
          "ok": true
        },
        {
          "name": "朱雀",
          "at": "癸",
          "element": "火",
          "ground": "水",
          "ok": true
        },
        {
          "name": "勾陈",
          "at": "甲",
          "element": "土",
          "ground": "木",
          "ok": true
        },
        {
          "name": "玄武",
          "at": "坤",
          "element": "水",
          "ground": "土",
          "ok": true
        },
        {
          "name": "白虎",
          "at": "丙",
          "element": "金",
          "ground": "火",
          "ok": true
        },
        {
          "name": "天空",
          "at": "巽",
          "element": "土",
          "ground": "木",
          "ok": true
        }
      ]
    }
  ],
  "byQ": [
    {
      "q": "子",
      "plus": 0,
      "minus": 2
    },
    {
      "q": "癸",
      "plus": 1,
      "minus": 2
    },
    {
      "q": "丑",
      "plus": 1,
      "minus": 4
    },
    {
      "q": "艮",
      "plus": 0,
      "minus": 3
    },
    {
      "q": "寅",
      "plus": 0,
      "minus": 1
    },
    {
      "q": "甲",
      "plus": 0,
      "minus": 1
    },
    {
      "q": "卯",
      "plus": 0,
      "minus": 0
    },
    {
      "q": "乙",
      "plus": 0,
      "minus": 0
    },
    {
      "q": "辰",
      "plus": 1,
      "minus": 1
    },
    {
      "q": "巽",
      "plus": 1,
      "minus": 1
    },
    {
      "q": "巳",
      "plus": 0,
      "minus": 0
    },
    {
      "q": "丙",
      "plus": 0,
      "minus": 0
    },
    {
      "q": "午",
      "plus": 0,
      "minus": 1
    },
    {
      "q": "丁",
      "plus": 0,
      "minus": 1
    },
    {
      "q": "未",
      "plus": 1,
      "minus": 2
    },
    {
      "q": "坤",
      "plus": 0,
      "minus": 1
    },
    {
      "q": "申",
      "plus": 1,
      "minus": 1
    },
    {
      "q": "庚",
      "plus": 1,
      "minus": 2
    },
    {
      "q": "酉",
      "plus": 2,
      "minus": 1
    },
    {
      "q": "辛",
      "plus": 2,
      "minus": 1
    },
    {
      "q": "戌",
      "plus": 5,
      "minus": 1
    },
    {
      "q": "乾",
      "plus": 6,
      "minus": 2
    },
    {
      "q": "亥",
      "plus": 3,
      "minus": 0
    },
    {
      "q": "壬",
      "plus": 3,
      "minus": 0
    }
  ],
  "counts": {
    "n": 11520,
    "A": 1920,
    "B": 240,
    "both": 72,
    "door": 480,
    "doorB": 240,
    "Adoor": 144
  },
  "forward": {
    "n": 5760,
    "A": 960,
    "B": 240,
    "both": 72,
    "door": 240,
    "doorB": 240,
    "Adoor": 72
  },
  "reverse": {
    "n": 5760,
    "A": 960,
    "B": 0,
    "both": 0,
    "door": 240,
    "doorB": 0,
    "Adoor": 72
  },
  "clock": {
    "n": 5760,
    "A": 960,
    "B": 120,
    "both": 36,
    "door": 240,
    "doorB": 120,
    "Adoor": 72
  },
  "clockForward": {
    "n": 2880,
    "A": 480,
    "B": 120,
    "both": 36,
    "door": 120,
    "doorB": 120,
    "Adoor": 36
  },
  "perD": [
    {
      "d": "甲",
      "n": 288,
      "A": 48,
      "B": 12,
      "both": 12,
      "door": 12,
      "doorB": 12,
      "Adoor": 12
    },
    {
      "d": "乙",
      "n": 288,
      "A": 48,
      "B": 12,
      "both": 0,
      "door": 12,
      "doorB": 12,
      "Adoor": 0
    },
    {
      "d": "丙",
      "n": 288,
      "A": 48,
      "B": 12,
      "both": 0,
      "door": 12,
      "doorB": 12,
      "Adoor": 0
    },
    {
      "d": "丁",
      "n": 288,
      "A": 48,
      "B": 12,
      "both": 0,
      "door": 12,
      "doorB": 12,
      "Adoor": 0
    },
    {
      "d": "戊",
      "n": 288,
      "A": 48,
      "B": 12,
      "both": 12,
      "door": 12,
      "doorB": 12,
      "Adoor": 12
    },
    {
      "d": "己",
      "n": 288,
      "A": 48,
      "B": 12,
      "both": 0,
      "door": 12,
      "doorB": 12,
      "Adoor": 0
    },
    {
      "d": "庚",
      "n": 288,
      "A": 48,
      "B": 12,
      "both": 12,
      "door": 12,
      "doorB": 12,
      "Adoor": 12
    },
    {
      "d": "辛",
      "n": 288,
      "A": 48,
      "B": 12,
      "both": 0,
      "door": 12,
      "doorB": 12,
      "Adoor": 0
    },
    {
      "d": "壬",
      "n": 288,
      "A": 48,
      "B": 12,
      "both": 0,
      "door": 12,
      "doorB": 12,
      "Adoor": 0
    },
    {
      "d": "癸",
      "n": 288,
      "A": 48,
      "B": 12,
      "both": 0,
      "door": 12,
      "doorB": 12,
      "Adoor": 0
    }
  ],
  "byDayNight": [
    {
      "n": 2880,
      "A": 480,
      "B": 120,
      "both": 36,
      "door": 120,
      "doorB": 120,
      "Adoor": 36
    },
    {
      "n": 2880,
      "A": 480,
      "B": 120,
      "both": 36,
      "door": 120,
      "doorB": 120,
      "Adoor": 36
    }
  ]
}
```
## 状态增量
研究证据分账：PDF论文引文影像已核、古书原刻未核；无新增1059前独立出生时柱，旧1183冬至、B/C及十二次精确过次未闭。E4不升格/E5 OPEN；CLI/CI/P1–P8 NOT_RUN；根状态和research-log未更新（此前读取空），增量合并本件；main/master冻结。