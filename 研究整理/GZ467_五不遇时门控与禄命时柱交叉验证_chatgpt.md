# GZ467 五不遇时门控与禄命时柱交叉验证
2026-12-02；前驱 0117bfed18e445d9a10dc69d9de3d11fe6c0b3ca。
## 版本与原始证据
- 景祐遁甲符应经御制序 https://www.shidianguji.com/book/SDZJ0533/chapter/1k2ku3fvbsht2 L7–8 自述仁宗命杨惟德等资善堂撰集三卷；景祐1034–1038，书名及序支持著作归属，非现存逐句断代。卷上 https://www.shidianguji.com/zh/book/SDZJ0533/chapter/1k2ku3jqyjcj7 ，卷中 https://www.shidianguji.com/zh/book/SDZJ0533/chapter/1k2ku3jqyjp6b 甲己夜半甲子、子至辰甲乙丙丁戊、平旦丙寅。卷下 https://www.shidianguji.com/zh/book/SDZJ0533/chapter/1k2ku3jqyk1tf L17–19 五不遇时，日干顺序甲乙丙丁戊己庚辛壬癸对应午巳辰卯寅丑子酉申未。电子原读乙日己时、戉/夘/千等，乙日己时规范巳（时支、后出表交叉支持），原影未核。不将所引葛洪归为晋代确证。
- 书格 https://www.shuge.org/view/jingyou_dun_jia_fu_ying_jing/ L42–54、66–96 国会图书馆明末朱丝栏钞本，上部三卷旧题杨维德、下部三卷李氏崇祯五年1632序，王巽永乐十二年1414后序；馆藏 https://www.loc.gov/item/2012402536/ 实际访问403，未获原影。阮元《揅经室经进书录》卷三 https://zh.wikisource.org/zh-hans/揅經室經進書錄/卷三 记郑樵通志著录，属后出目录证据，未直接核通志原页；宋史艺文志著录与否有异说不裁。武经总要明刻线索 https://pandao.win/topic/wujing-zongyao 1599本1305页，未核后21原影；太白阴经最早传本与宋代逐句引文未闭。
- 清古今图书集成艺术典704卷 https://www.shidianguji.com/zh/book/GJTS17/chapter/1lpxdthwpuuqi L89–114 十组同表并“若到戌亥便越過”。707卷 https://www.shidianguji.com/book/GJTS17/chapter/1lpxdto7euujf 辛日丁亥异读，与辛日丁酉及公式不合，保留。明五要奇书 https://www.shidianguji.com/zh/book/SDZJ0483/chapter/1k2kutg8rjimy L6–14 列庚申日丙戌时作为真五不遇时，另有吊宫与上下干相克门控，不能视作同一规则完全相同。后世对戌亥另有不同选择，禁止倒推宋代已明文采用排除。
- 五行精纪卷四识典海虞瞿藏本 https://www.shidianguji.com/book/NGJ892411999013122114408/chapter/1lmyj9wsa017q L127–133、182–190、280–296 日时命例：丁己/丁巳、已/己字形以另一电子本 https://www.qiwentop.com/yizang/shu-shu/wu-xing-jing-ji/1/ L1500–1544、1570–1582 对勘；宰相命、两府命、神白经引例、尚康裕、董德元，5组均满足D→H（文本内命例，非独立出生登记，未核人物生年）。网络本四组括注甲己丙寅丁卯、乙庚丙子戊寅、丙辛辛卯癸巳、丁壬丙午戊申位于神白经引文附近，海虞瞿藏本无这些括注，天元变化书标在另一段之后，不能把括注归该书或早期神白经；保留传本差异。
## 算法
五不遇时目标H=D+6 mod10（同阴阳天干克），古十支对应h=6−D mod10，枚举1000形式aD+b+ch，10个满足十支约束，叠加GZ466完整起时锚剩(2,0,1)。在12时支中同余方程实际给12个解：己日乙丑/乙亥，庚日丙子/丙戌，其余各一。10条原表恰等于取首解/限制0..9两竞争实现，单凭宋表不能区分选择机制；后出704卷明说跳戌亥，五要奇书另一层门控允许丙戌。区分时干生成G和下游门控F，不改五鼠模型。此为文本规则重构，不认吉凶预测有效，也不证明五不遇时来源于出生术。
## 实际执行 JS
```js
function run(){
const stems="甲乙丙丁戊己庚辛壬癸",branches="子丑寅卯辰巳午未申酉戌亥",mod=(x,n)=>(x%n+n)%n;
const hours=[6,5,4,3,2,1,0,9,8,7],anchors=[0,2,4,6,8,0,2,4,6,8];
const named=[{name:"尚康裕",day:"戊戌",hour:"癸亥"},{name:"董德元",day:"辛酉",hour:"丙申"}];
const cases=[{name:"神白经引例",day:"乙酉",hour:"戊寅"},{name:"宰相命",day:"丁巳",hour:"辛亥"},{name:"两府命",day:"庚寅",hour:"己卯"},...named];
const models=[];for(let a=0;a<10;a++)for(let b=0;b<10;b++)for(let c=0;c<10;c++){
const H=(d,h)=>mod(a*d+b+c*h,10);
if(hours.every((h,d)=>H(d,h)===mod(d+6,10)))models.push({a,b,c,anchors:anchors.every((s,d)=>H(d,0)===s),step:c===1});
}
const rows=hours.map((h,d)=>{let hs=Array.from({length:12},(_,h)=>h).filter(h=>mod(2*d+h,10)===mod(d+6,10));return {d:stems[d],source:branches[h],pred:hs.map(h=>stems[mod(2*d+h,10)]+branches[h]),first:hs[0]===h}});
const birth=cases.map(x=>{const d=stems.indexOf(x.day[0]),h=branches.indexOf(x.hour[1]);return {...x,pred:stems[mod(2*d+h,10)]+branches[h],match:mod(2*d+h,10)===stems.indexOf(x.hour[0])}});
return {models,rows,birth,counts:{listed:rows.length,first:rows.filter(x=>x.first).length,all:rows.reduce((s,x)=>s+x.pred.length,0),birth:birth.filter(x=>x.match).length}};
}
console.log(JSON.stringify(run(),null,2));
```
## 实际输出
```json
{
  "models": [
    {
      "a": 0,
      "b": 2,
      "c": 9,
      "anchors": false,
      "step": false
    },
    {
      "a": 1,
      "b": 6,
      "c": 0,
      "anchors": false,
      "step": false
    },
    {
      "a": 2,
      "b": 0,
      "c": 1,
      "anchors": true,
      "step": true
    },
    {
      "a": 3,
      "b": 4,
      "c": 2,
      "anchors": false,
      "step": false
    },
    {
      "a": 4,
      "b": 8,
      "c": 3,
      "anchors": false,
      "step": false
    },
    {
      "a": 5,
      "b": 2,
      "c": 4,
      "anchors": false,
      "step": false
    },
    {
      "a": 6,
      "b": 6,
      "c": 5,
      "anchors": false,
      "step": false
    },
    {
      "a": 7,
      "b": 0,
      "c": 6,
      "anchors": false,
      "step": false
    },
    {
      "a": 8,
      "b": 4,
      "c": 7,
      "anchors": false,
      "step": false
    },
    {
      "a": 9,
      "b": 8,
      "c": 8,
      "anchors": false,
      "step": false
    }
  ],
  "rows": [
    {
      "d": "甲",
      "source": "午",
      "pred": [
        "庚午"
      ],
      "first": true
    },
    {
      "d": "乙",
      "source": "巳",
      "pred": [
        "辛巳"
      ],
      "first": true
    },
    {
      "d": "丙",
      "source": "辰",
      "pred": [
        "壬辰"
      ],
      "first": true
    },
    {
      "d": "丁",
      "source": "卯",
      "pred": [
        "癸卯"
      ],
      "first": true
    },
    {
      "d": "戊",
      "source": "寅",
      "pred": [
        "甲寅"
      ],
      "first": true
    },
    {
      "d": "己",
      "source": "丑",
      "pred": [
        "乙丑",
        "乙亥"
      ],
      "first": true
    },
    {
      "d": "庚",
      "source": "子",
      "pred": [
        "丙子",
        "丙戌"
      ],
      "first": true
    },
    {
      "d": "辛",
      "source": "酉",
      "pred": [
        "丁酉"
      ],
      "first": true
    },
    {
      "d": "壬",
      "source": "申",
      "pred": [
        "戊申"
      ],
      "first": true
    },
    {
      "d": "癸",
      "source": "未",
      "pred": [
        "己未"
      ],
      "first": true
    }
  ],
  "birth": [
    {
      "name": "神白经引例",
      "day": "乙酉",
      "hour": "戊寅",
      "pred": "戊寅",
      "match": true
    },
    {
      "name": "宰相命",
      "day": "丁巳",
      "hour": "辛亥",
      "pred": "辛亥",
      "match": true
    },
    {
      "name": "两府命",
      "day": "庚寅",
      "hour": "己卯",
      "pred": "己卯",
      "match": true
    },
    {
      "name": "尚康裕",
      "day": "戊戌",
      "hour": "癸亥",
      "pred": "癸亥",
      "match": true
    },
    {
      "name": "董德元",
      "day": "辛酉",
      "hour": "丙申",
      "pred": "丙申",
      "match": true
    }
  ],
  "counts": {
    "listed": 10,
    "first": 10,
    "all": 12,
    "birth": 5
  }
}
```
## 状态增量
D→H跨式占及禄命文本内一致性加强，原影、1059年前同期实物及独立出生记录、早期引书断代、时界、传播方向未闭。GZ465月序边缘及B/C判别未做。E4不升格/E5 OPEN、CLI/CI/P1–P8 NOT_RUN，根状态和research-log先前读取空未覆盖，增量合并本文件，main/master冻结。