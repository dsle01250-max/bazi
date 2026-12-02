# GZ471 唐宋墓志二十四时制与五鼠反演的假阳性
2026-12-02；前驱 c43707cbd568a1fbee610b6dc45f8a874e8d64ee。
## 实际网页核验
- 《金石综例》卷二 https://www.shidianguji.com/zh/book/CADAL01035254/chapter/1l204x4gxgun9 L50；《金石萃编》卷89 https://www.shidianguji.com/zh/book/7565700072977989632/chapter/1lhk3r8696o0r ；《隋唐刻石拾遗》卷上 https://www.shidianguji.com/book/CADAL01026963/chapter/1lcmreem9x6hb 。潘智昭墓志有天宝七载七月五日景时，正文癸酉日，实沈/月字有歧义，七月己巳朔+4癸酉为金石学者历表考证；景避丙讳，清人据癸酉遁丙辰，是后人解释，不是唐代明示时支。未找到原拓。
- 吴羽《唐宋四大吉时的理论来源、变化及其实践》 https://www11.ihp.sinica.edu.tw/storage/w2_file/2857pjdPbqn.pdf L550–790（印刷pp268–272）明确批量墓志使用十二支八干四维计时；L530–540宋代从星命月到太阳十二次，L801–816宋初例。实际尝试web screenshot页24/25均TimeoutError，未见图像；使用论文可读文字及表格。该表为作者整理的择日样本，非随机墓志总体，星命月标签照录未独立计算。规范景→丙、良→艮，不改原值。表18条，按旧法月模3循环计算（孟甲丙庚壬、仲艮巽坤乾、季癸乙丁辛）；宋智亮和苏德宏保留反例，后者日期疑问不调参；潘氏为掌历生事、曾侍一行的记载支持择时语境，但不证明其确切葬时。论文指出旧法至1030年代仍用、新法约景祐至庆历/熙宁间变化，具体断代仍需原典及反例。
- 《关中金石记》卷5 https://www.shidianguji.com/zh/book/HY2440/chapter/1kpahqi1bl5vz 与《授堂金石文字续跋》卷9 https://www.shidianguji.com/zh/book/CADAL02090530/chapter/1lb0qynv3nz1e 1020邓保碑明确巳后午前丙时；后者日期月字缺，吴羽L816引金石萃编128作十月27日，未据模型补月日。北岳康廷让题名《授堂金石文字续跋》卷8 https://www.shidianguji.com/zh/book/CADAL02090530/chapter/1lb0qylb6tnvn 卯后四刻用乙时，吴羽L806引1013年二月25日，另一钱大昕记作祥符五年闰十月25（https://ctext.org/wiki.pl?chapter=164323&if=gb），保留日期版本差异。两条均支持24时标签位置，不据此计算五鼠。
- 吴羽L802定州开元寺1001年七月庚午朔十八日丁亥丙时，丁日五鼠丙午与丙位邻巳午有重合，不能仅据相容判D→H。潘癸酉丙辰则与丙位邻巳午不相交。24等分环仅位置模型（非精确古刻边界），子起[子癸丑艮寅甲卯乙辰巽巳丙午丁未坤申庚酉辛戌乾亥壬]。对10日干×10单干时标签，五鼠总能反演至少一时支，其中20组双解、80单解；在8个方位干×10日干中仅16/80与相邻支重合。此为可识别性证明，不是历史概率。
- 《金石综例》L57天庆八年（辽1118）五月17戊戌甲寅时，完整日时候选但晚1059，甲寅是否符合五鼠（戊日甲寅）为后出正控；该条原石/原拓未核，年/月字异，未作为同期早证。唐宋实物完整日时组合仍未获。论文所引严和尚748六月丁卯寅时，只有时支，不能补壬寅为原文。P4071/S612及GZ469年龄边界未新增。
## 实际V8
```js
function run(){
const ring=[..."子癸丑艮寅甲卯乙辰巽巳丙午丁未坤申庚酉辛戌乾亥壬"],stems="甲乙丙丁戊己庚辛壬癸",branches="子丑寅卯辰巳午未申酉戌亥",mod=(x,n)=>(x%n+n)%n;
const raw=[["麻氏",631,3,9,3,"丁"],["王柱",667,2,18,2,"坤"],["王玄",672,5,24,5,"巽"],["孙达",676,10,15,10,"景"],["宋智亮",696,5,26,5,"甲"],["卢延庆",699,8,9,8,"坤"],["窦思真",705,10,24,10,"甲"],["李延嗣",709,10,14,10,"庚"],["孙节",732,1,29,1,"丙"],["王阿奴夫人",732,3,18,3,"乙"],["王怡",732,9,2,8,"良"],["独孤氏",743,11,2,10,"庚"],["许澄",744,1,26,1,"丙"],["潘智昭",748,7,5,7,"景"],["李秀",748,11,24,11,"坤"],["苏德宏",749,9,21,10,"坤"],["元苹",776,11,6,11,"巽"],["李鹏",859,7,20,7,"甲"]];
const G=m=>Array.from({length:4},(_,j)=>ring[mod(5-2*(m-1)+6*j,24)]);
const rows=raw.map(([name,y,m,d,solarMonth,rawTime])=>{let time=rawTime==="景"?"丙":rawTime==="良"?"艮":rawTime;let g=G(solarMonth);return {name,y,m,d,solarMonth,rawTime,time,allowed:g,match:g.includes(time),lunarMatch:G(m).includes(time)}});
const tests=[{name:"潘智昭",day:"癸酉",label:"丙"},{name:"定州开元寺",day:"丁亥",label:"丙"}].map(x=>{let D=stems.indexOf(x.day[0]),H=stems.indexOf(x.label),q=ring.indexOf(x.label),hours=Array.from({length:12},(_,h)=>h).filter(h=>mod(2*D+h,10)===H);let adjacent=[mod((q-1)/2,12),mod((q+1)/2,12)];return {...x,reverse:hours.map(h=>x.label+branches[h]),adjacent:adjacent.map(h=>branches[h]),compatible:hours.some(h=>adjacent.includes(h))}});
let ambiguity=[];for(let D=0;D<10;D++)for(let H=0;H<10;H++){let hs=Array.from({length:12},(_,h)=>h).filter(h=>mod(2*D+h,10)===H);let q=ring.indexOf(stems[H]);let adj=q<0?[]:[mod((q-1)/2,12),mod((q+1)/2,12)];ambiguity.push({D,H,n:hs.length,spatial:q>=0,compatible:hs.some(h=>adj.includes(h))})}
return {rows,score:rows.filter(x=>x.match).length,lunarScore:rows.filter(x=>x.lunarMatch).length,stemRows:rows.filter(x=>stems.includes(x.time)).length,trigramRows:rows.filter(x=>!stems.includes(x.time)).length,tests,ambiguity:{one:ambiguity.filter(x=>x.n===1).length,two:ambiguity.filter(x=>x.n===2).length,spatial:ambiguity.filter(x=>x.spatial).length,overlap:ambiguity.filter(x=>x.spatial&&x.compatible).length},groups:[1,2,3].map(m=>G(m))};
}
console.log(JSON.stringify(run(),null,2))
```
## 输出
```json
{
  "rows": [
    {
      "name": "麻氏",
      "y": 631,
      "m": 3,
      "d": 9,
      "solarMonth": 3,
      "rawTime": "丁",
      "time": "丁",
      "allowed": [
        "癸",
        "乙",
        "丁",
        "辛"
      ],
      "match": true,
      "lunarMatch": true
    },
    {
      "name": "王柱",
      "y": 667,
      "m": 2,
      "d": 18,
      "solarMonth": 2,
      "rawTime": "坤",
      "time": "坤",
      "allowed": [
        "艮",
        "巽",
        "坤",
        "乾"
      ],
      "match": true,
      "lunarMatch": true
    },
    {
      "name": "王玄",
      "y": 672,
      "m": 5,
      "d": 24,
      "solarMonth": 5,
      "rawTime": "巽",
      "time": "巽",
      "allowed": [
        "乾",
        "艮",
        "巽",
        "坤"
      ],
      "match": true,
      "lunarMatch": true
    },
    {
      "name": "孙达",
      "y": 676,
      "m": 10,
      "d": 15,
      "solarMonth": 10,
      "rawTime": "景",
      "time": "丙",
      "allowed": [
        "丙",
        "庚",
        "壬",
        "甲"
      ],
      "match": true,
      "lunarMatch": true
    },
    {
      "name": "宋智亮",
      "y": 696,
      "m": 5,
      "d": 26,
      "solarMonth": 5,
      "rawTime": "甲",
      "time": "甲",
      "allowed": [
        "乾",
        "艮",
        "巽",
        "坤"
      ],
      "match": false,
      "lunarMatch": false
    },
    {
      "name": "卢延庆",
      "y": 699,
      "m": 8,
      "d": 9,
      "solarMonth": 8,
      "rawTime": "坤",
      "time": "坤",
      "allowed": [
        "坤",
        "乾",
        "艮",
        "巽"
      ],
      "match": true,
      "lunarMatch": true
    },
    {
      "name": "窦思真",
      "y": 705,
      "m": 10,
      "d": 24,
      "solarMonth": 10,
      "rawTime": "甲",
      "time": "甲",
      "allowed": [
        "丙",
        "庚",
        "壬",
        "甲"
      ],
      "match": true,
      "lunarMatch": true
    },
    {
      "name": "李延嗣",
      "y": 709,
      "m": 10,
      "d": 14,
      "solarMonth": 10,
      "rawTime": "庚",
      "time": "庚",
      "allowed": [
        "丙",
        "庚",
        "壬",
        "甲"
      ],
      "match": true,
      "lunarMatch": true
    },
    {
      "name": "孙节",
      "y": 732,
      "m": 1,
      "d": 29,
      "solarMonth": 1,
      "rawTime": "丙",
      "time": "丙",
      "allowed": [
        "甲",
        "丙",
        "庚",
        "壬"
      ],
      "match": true,
      "lunarMatch": true
    },
    {
      "name": "王阿奴夫人",
      "y": 732,
      "m": 3,
      "d": 18,
      "solarMonth": 3,
      "rawTime": "乙",
      "time": "乙",
      "allowed": [
        "癸",
        "乙",
        "丁",
        "辛"
      ],
      "match": true,
      "lunarMatch": true
    },
    {
      "name": "王怡",
      "y": 732,
      "m": 9,
      "d": 2,
      "solarMonth": 8,
      "rawTime": "良",
      "time": "艮",
      "allowed": [
        "坤",
        "乾",
        "艮",
        "巽"
      ],
      "match": true,
      "lunarMatch": false
    },
    {
      "name": "独孤氏",
      "y": 743,
      "m": 11,
      "d": 2,
      "solarMonth": 10,
      "rawTime": "庚",
      "time": "庚",
      "allowed": [
        "丙",
        "庚",
        "壬",
        "甲"
      ],
      "match": true,
      "lunarMatch": false
    },
    {
      "name": "许澄",
      "y": 744,
      "m": 1,
      "d": 26,
      "solarMonth": 1,
      "rawTime": "丙",
      "time": "丙",
      "allowed": [
        "甲",
        "丙",
        "庚",
        "壬"
      ],
      "match": true,
      "lunarMatch": true
    },
    {
      "name": "潘智昭",
      "y": 748,
      "m": 7,
      "d": 5,
      "solarMonth": 7,
      "rawTime": "景",
      "time": "丙",
      "allowed": [
        "庚",
        "壬",
        "甲",
        "丙"
      ],
      "match": true,
      "lunarMatch": true
    },
    {
      "name": "李秀",
      "y": 748,
      "m": 11,
      "d": 24,
      "solarMonth": 11,
      "rawTime": "坤",
      "time": "坤",
      "allowed": [
        "巽",
        "坤",
        "乾",
        "艮"
      ],
      "match": true,
      "lunarMatch": true
    },
    {
      "name": "苏德宏",
      "y": 749,
      "m": 9,
      "d": 21,
      "solarMonth": 10,
      "rawTime": "坤",
      "time": "坤",
      "allowed": [
        "丙",
        "庚",
        "壬",
        "甲"
      ],
      "match": false,
      "lunarMatch": false
    },
    {
      "name": "元苹",
      "y": 776,
      "m": 11,
      "d": 6,
      "solarMonth": 11,
      "rawTime": "巽",
      "time": "巽",
      "allowed": [
        "巽",
        "坤",
        "乾",
        "艮"
      ],
      "match": true,
      "lunarMatch": true
    },
    {
      "name": "李鹏",
      "y": 859,
      "m": 7,
      "d": 20,
      "solarMonth": 7,
      "rawTime": "甲",
      "time": "甲",
      "allowed": [
        "庚",
        "壬",
        "甲",
        "丙"
      ],
      "match": true,
      "lunarMatch": true
    }
  ],
  "score": 16,
  "lunarScore": 14,
  "stemRows": 11,
  "trigramRows": 7,
  "tests": [
    {
      "name": "潘智昭",
      "day": "癸酉",
      "label": "丙",
      "reverse": [
        "丙辰"
      ],
      "adjacent": [
        "巳",
        "午"
      ],
      "compatible": false
    },
    {
      "name": "定州开元寺",
      "day": "丁亥",
      "label": "丙",
      "reverse": [
        "丙午"
      ],
      "adjacent": [
        "巳",
        "午"
      ],
      "compatible": true
    }
  ],
  "ambiguity": {
    "one": 80,
    "two": 20,
    "spatial": 80,
    "overlap": 16
  },
  "groups": [
    [
      "甲",
      "丙",
      "庚",
      "壬"
    ],
    [
      "艮",
      "巽",
      "坤",
      "乾"
    ],
    [
      "癸",
      "乙",
      "丁",
      "辛"
    ]
  ]
}
```
根状态/research-log此前读空未覆盖，增量合并；E4不升格/E5 OPEN，CLI/CI/P1–P8 NOT_RUN，原影、1059前同期完整D→H、古日界、1183冬至及B/C等旧缺口保留，main/master冻结。