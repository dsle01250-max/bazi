# GZ469 P.4071小运锚点的可识别性与大运年龄边界
2026-12-02；前驱 8be7c449e17bba12823d17bcf19f4c8207e40f52。
## 原始证据及分账
- 法国国家图书馆馆藏 Pelliot chinois 4071，Biblissima https://iiif.biblissima.fr/collections/manifest/9517a9fc7bade82688ecdb4a2546a4c287933a88 L29–60、94–107：10世纪抄本，星命书部分1r–8r，康遵落款开宝七年十二月十一日（975-01-25），不是卷首出生年。原影入口 https://gallica.bnf.fr/ark:/12148/btv1b83002045 ，IIIF manifest https://gallica.bnf.fr/iiif/ark:/12148/btv1b83002045/manifest.json 。本轮未直接读原影。
- 识典 P.Ch.4071 https://www.shidianguji.com/book/PC4071/chapter/1m6a7zldi37s6 L16–24、63–80，机器转录多讹脱，不据其单独裁文。钮卫星《敦煌遗书开宝七年星命书(P.4071)中的十一曜行度及相关问题研究》，自然科学史研究34卷4期2015 pp411–424，作者页 https://faculty.ustc.edu.cn/niuweixing/zh_CN/lwcg/64044/content/20711.htm ，Scribd全文页面 https://www.scribd.com/document/747493610/ （L356–427，特别pp419–420即L400–427），明确摘录5岁入丁亥、50大运小运卯、54大运辰、57（小）运戌。末项小字是整理补读，条件证据。卷首年庚寅月丙戌日己巳申时，壬申是模型补全非原字。钮2015已经用固定男丙寅规则反推小运、丙戌月及庚年，本轮非声称首次发现，而是新增反演等价类和边界消融。
- 同文L411–416引S.612太平兴国三年978应天具注历日固定男丙寅顺、女壬申逆规则。S.612识典 https://www.shidianguji.com/book/S00612/chapter/1m5vbwpcl144b 本轮检索未取得该条完整电子文字，未核原影；https://mooc1.chaoxing.com/mooc-ans/ztnodedetailcontroller/visitnodedetail?_fromV2_=&_from_=&courseId=213516685&contentId=334558969 （实际页面参数原为 knowledgeId=334558969）确认篇名，不能代具体原文。乾符四年877历已列小运灾厄法篇名：https://mooc1.chaoxing.com/mooc-ans/ztnodedetailcontroller/visitnodedetail?_fromV2_=&_from_=&courseId=213516685&knowledgeId=334558940 ，未核具体起点。后世《三命通会》卷二识典 https://www.shidianguji.com/ens/book/NGJ89241199902970167139/chapter/1lvoreq7zrx9y 与 https://zh.wikisource.org/zh-hans/欽定古今圖書集成/博物彙編/藝術典/第598卷 可见固定及出生时起小运两个传统，后出证据不倒推。
- 葛业静《敦煌遗书开宝七年星命书(P.4071)新探》，敦煌研究2025年第5期 https://www.qikan.com.cn/article/dhyj20250509.html ；https://www.researchgate.net/publication/398421805_dunhuangyishukaibaoqinianxingmingshuP4071xintanA_New_Exploration_into_Dunhuang_Manuscript_P4071_a_Horoscope_Text_Dating_to_the_Seventh_Year_of_the_Kaibao_Era 摘要与表1支持卷首及行年为同一人的解释，提出曹延恭候选；与2015卷首/行年可能不同来源存在张力。暂仅用运限离散输出，不以某身份或同人假说拟合。
## 数学实验
1. 固定起点及出生壬申四种顺逆/零一岁约定，50、57岁地支2条，固定男2/2，其余0/2；即便仅采用50岁明确小运卯，四种出生时柱起运仍0/1。57岁小字成立时，两观测相差7年，支差7 mod12，只支持每年+1而不支持−1；无57证据则方向不能从单条独立推出。枚举60干支×2方向×2年龄锚点=240；10个形式、5个不同一岁时柱（甲/丙/戊/庚/壬寅），一岁支寅可识别但干不可识别。出生申支固定，遍历5合法时干×2方向×2起点20组均0/2。无任意额外偏置拟合；不能排除其他未测算法。地支输出在任何时干变化下不变，不能从此恢复D→H。
2. 十年大运首丁亥，假定实岁整数5为精确起点，则5丁亥、50辛卯、54辛卯（原辰），55壬辰。若仅要求5岁已经丁亥，整数起点1..4都能符合三记录（不满足5岁精确入运）；若将年龄一致解释为第a个周岁区间[a−1,a)，首运确入5岁则t∈[4,5)，次辰t+50∈[54,55)，与54岁区间[53,54)无交；端点口径、虚岁或岁内事件、错读、运长规则待核，不能用自行偏移修史。丙戌为首丁亥前一柱的条件性反推，五虎形式年干乙庚可生丙戌；阳男假设取庚，并非独立证明生年。钮2015已有该反推，本轮独立指出精确十年边界张力。
3. 大小运输出与十二宫行年可并存，不能直接等同。未核GZ465等旧账。
## 实际V8代码
```js
function run(){
const S="甲乙丙丁戊己庚辛壬癸",B="子丑寅卯辰巳午未申酉戌亥",m=(x,n)=>(x%n+n)%n,p=n=>S[m(n,10)]+B[m(n,12)],idx=s=>Array.from({length:60},(_,i)=>i).find(i=>p(i)===s);
const obs=[{age:50,b:3},{age:57,b:10}],h=idx("壬申");
const models=[{name:"固定男",a:idx("丙寅"),dir:1,lag:1},{name:"固定女",a:idx("壬申"),dir:-1,lag:1},...[-1,1].flatMap(dir=>[0,1].map(lag=>({name:"出生时柱",a:h,dir,lag})))].map(a=>({...a,pred:obs.map(o=>p(a.a+a.dir*(o.age-a.lag))),score:obs.filter(o=>m(a.a+a.dir*(o.age-a.lag),12)===o.b).length}));
const inverse=[];for(let a=0;a<60;a++)for(let dir of [-1,1])for(let lag of [0,1])if(obs.every(o=>m(a+dir*(o.age-lag),12)===o.b))inverse.push({anchor:p(a),dir,lag,age1:p(a+dir*(1-lag))});
const birthStemCandidates=Array.from({length:60},(_,a)=>a).filter(a=>m(a,12)===8).flatMap(a=>[-1,1].flatMap(dir=>[0,1].map(lag=>({anchor:p(a),dir,lag,score:obs.filter(o=>m(a+dir*(o.age-lag),12)===o.b).length}))));
const big=[5,50,54].map(age=>({age,p:p(idx("丁亥")+Math.floor((age-5)/10))}));
const startInteger=Array.from({length:5},(_,i)=>i+1).map(t=>({t,steps:[5,50,54].map(a=>Math.floor((a-t)/10))})).map(x=>({...x,match:x.steps.join()==="0,4,5"}));
return {models,inverse,distinctAge1:[...new Set(inverse.map(x=>x.age1))],birthStemCandidates,big,startInteger,monthReverse:p(idx("丁亥")-1),yearStems:[...S].filter((s,d)=>(2*d+2+8)%10===2)};
}
console.log(JSON.stringify(run(),null,2));
```
## 实际输出
```json
{
  "models": [
    {
      "name": "固定男",
      "a": 2,
      "dir": 1,
      "lag": 1,
      "pred": [
        "乙卯",
        "壬戌"
      ],
      "score": 2
    },
    {
      "name": "固定女",
      "a": 8,
      "dir": -1,
      "lag": 1,
      "pred": [
        "癸未",
        "丙子"
      ],
      "score": 0
    },
    {
      "name": "出生时柱",
      "a": 8,
      "dir": -1,
      "lag": 0,
      "pred": [
        "壬午",
        "乙亥"
      ],
      "score": 0
    },
    {
      "name": "出生时柱",
      "a": 8,
      "dir": -1,
      "lag": 1,
      "pred": [
        "癸未",
        "丙子"
      ],
      "score": 0
    },
    {
      "name": "出生时柱",
      "a": 8,
      "dir": 1,
      "lag": 0,
      "pred": [
        "壬戌",
        "己巳"
      ],
      "score": 0
    },
    {
      "name": "出生时柱",
      "a": 8,
      "dir": 1,
      "lag": 1,
      "pred": [
        "辛酉",
        "戊辰"
      ],
      "score": 0
    }
  ],
  "inverse": [
    {
      "anchor": "乙丑",
      "dir": 1,
      "lag": 0,
      "age1": "丙寅"
    },
    {
      "anchor": "丙寅",
      "dir": 1,
      "lag": 1,
      "age1": "丙寅"
    },
    {
      "anchor": "丁丑",
      "dir": 1,
      "lag": 0,
      "age1": "戊寅"
    },
    {
      "anchor": "戊寅",
      "dir": 1,
      "lag": 1,
      "age1": "戊寅"
    },
    {
      "anchor": "己丑",
      "dir": 1,
      "lag": 0,
      "age1": "庚寅"
    },
    {
      "anchor": "庚寅",
      "dir": 1,
      "lag": 1,
      "age1": "庚寅"
    },
    {
      "anchor": "辛丑",
      "dir": 1,
      "lag": 0,
      "age1": "壬寅"
    },
    {
      "anchor": "壬寅",
      "dir": 1,
      "lag": 1,
      "age1": "壬寅"
    },
    {
      "anchor": "癸丑",
      "dir": 1,
      "lag": 0,
      "age1": "甲寅"
    },
    {
      "anchor": "甲寅",
      "dir": 1,
      "lag": 1,
      "age1": "甲寅"
    }
  ],
  "distinctAge1": [
    "丙寅",
    "戊寅",
    "庚寅",
    "壬寅",
    "甲寅"
  ],
  "birthStemCandidates": [
    {
      "anchor": "壬申",
      "dir": -1,
      "lag": 0,
      "score": 0
    },
    {
      "anchor": "壬申",
      "dir": -1,
      "lag": 1,
      "score": 0
    },
    {
      "anchor": "壬申",
      "dir": 1,
      "lag": 0,
      "score": 0
    },
    {
      "anchor": "壬申",
      "dir": 1,
      "lag": 1,
      "score": 0
    },
    {
      "anchor": "甲申",
      "dir": -1,
      "lag": 0,
      "score": 0
    },
    {
      "anchor": "甲申",
      "dir": -1,
      "lag": 1,
      "score": 0
    },
    {
      "anchor": "甲申",
      "dir": 1,
      "lag": 0,
      "score": 0
    },
    {
      "anchor": "甲申",
      "dir": 1,
      "lag": 1,
      "score": 0
    },
    {
      "anchor": "丙申",
      "dir": -1,
      "lag": 0,
      "score": 0
    },
    {
      "anchor": "丙申",
      "dir": -1,
      "lag": 1,
      "score": 0
    },
    {
      "anchor": "丙申",
      "dir": 1,
      "lag": 0,
      "score": 0
    },
    {
      "anchor": "丙申",
      "dir": 1,
      "lag": 1,
      "score": 0
    },
    {
      "anchor": "戊申",
      "dir": -1,
      "lag": 0,
      "score": 0
    },
    {
      "anchor": "戊申",
      "dir": -1,
      "lag": 1,
      "score": 0
    },
    {
      "anchor": "戊申",
      "dir": 1,
      "lag": 0,
      "score": 0
    },
    {
      "anchor": "戊申",
      "dir": 1,
      "lag": 1,
      "score": 0
    },
    {
      "anchor": "庚申",
      "dir": -1,
      "lag": 0,
      "score": 0
    },
    {
      "anchor": "庚申",
      "dir": -1,
      "lag": 1,
      "score": 0
    },
    {
      "anchor": "庚申",
      "dir": 1,
      "lag": 0,
      "score": 0
    },
    {
      "anchor": "庚申",
      "dir": 1,
      "lag": 1,
      "score": 0
    }
  ],
  "big": [
    {
      "age": 5,
      "p": "丁亥"
    },
    {
      "age": 50,
      "p": "辛卯"
    },
    {
      "age": 54,
      "p": "辛卯"
    }
  ],
  "startInteger": [
    {
      "t": 1,
      "steps": [
        0,
        4,
        5
      ],
      "match": true
    },
    {
      "t": 2,
      "steps": [
        0,
        4,
        5
      ],
      "match": true
    },
    {
      "t": 3,
      "steps": [
        0,
        4,
        5
      ],
      "match": true
    },
    {
      "t": 4,
      "steps": [
        0,
        4,
        5
      ],
      "match": true
    },
    {
      "t": 5,
      "steps": [
        0,
        4,
        4
      ],
      "match": false
    }
  ],
  "monthReverse": "丙戌",
  "yearStems": [
    "乙",
    "庚"
  ]
}
```
## 状态与接续
仓库search_commits query4071为空（搜索非完整研究分支），不能证明此前未做。早期贵格异常原影与神白经引书未核，保留。P.4071小运固定起点模型胜于直接出生时起运；该负控不补时干，不升格E4，E5 OPEN。根状态/research-log先前读取空未覆盖，状态日志增量合并此文档；独立CLI/CI/P1–P8 NOT_RUN；1059前同期完整出生时柱、历元、1183首冬至、B/C等旧缺口保留；main/master冻结。