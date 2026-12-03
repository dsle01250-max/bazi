# GZ583 开宝七年食季双锚与不进朔门控反证
2026-12-04｜ChatGPT-Web｜SOURCE_REVIEW_ONLY / static diagnostic
## 前驱
1dca070d81265ab600b0d657c60e9cc6014be0f7；CI47221952973 completed/success/job144666223524。实际回读前后完整CI清单12862跟踪路径、901候选894blob、899同path/blob、1新增1变化0移除、context unresolved0。主接续42131c656db32e1ccb97303f9315857a7ae3110c RELATED，原证768ffc5c51f21e1fb1c6c951562f413247a10119 REUSE。preflightHash 72c9e221c7c020cb52de8e0e67f5d56511880d0eafe682cdc5e8e8edc8bdeff6，context fullSha256 f7b9650e6f7303ba350739b8e2e5c78d5cb46a691b2c98a3bec828586350e974（CI刊值未独立重算）。固定901/901非本次提交生产许可，未新请求级全文精确查重。
## 实读来源
宋史69 https://zh.wikisource.org/zh-hans/宋史/卷069 L216 原术朔或有交正见者其朔不进。L393–397中盈/交初/阴阳历，L398–399食甚/初末准，L402–407黄赤道食差和距离修正，L414带食出入。分开节点预筛、食分、当地见食门控；未直接断定正见的历史布尔定义。宋52四库 https://wk.100ke.info/zh-hans/宋史_(四库全书本)/卷052 日食条明记开宝七年二月庚辰朔日食，未见该年五月或八月条；不从史书漏载推全球无食。NASA https://eclipse.gsfc.nasa.gov/SEcat5/SE0901-1000.html L308–309，974年仅两次日食，07064 Feb25 A、07065 Aug20 T（1582以前为儒略历）；非当地可见或宋人预报。上一轮二月、五月、八月历日相隔各88天，前后两锚确为现代日食日。NASA https://eclipse.gsfc.nasa.gov/SEsaros/SEperiodicity.html L33–37，平均食季间隔173.3日，食限15.39–18.59°。外部 https://lhttjdr.github.io/calendar/docs/calendar/compendium L715复核仍只说同季更低者反进，未列样本，实际CSV此前受阻，王书原页未得。
## 新条件反证
把两个日食日作为相邻节点附近的约束，构造均匀太阳相对节点速度180/173.3°/日，取最大现代食限18.59°作为锚点不确定范围。五月距任一锚88日，正向相位91.4°附近；前锚允许[step−limit,step+limit]，后锚允许[180−step−limit,180−step+limit]，取交集，计算距最近节点的最小值。该均速假设、民日代替准确合朔时刻、最大食限是显式现代诊断条件，非历史应天入交实际值或严格物理界限，不得将其输入应天古度食限；现代NASA目录无日食本身不依赖此近似。前后单锚及邻±1日保留，用来显示远离食限的数量级而非证明古历无误报。实际V8输出：
```json
{
  "season": 173.3,
  "limit": 18.59,
  "step": 91.40219272937102,
  "phases": [
    {
      "offset": -1,
      "phase": 90.36353144835545,
      "meanDistance": 89.63646855164455,
      "conditionalLower": 71.04646855164455,
      "additionalDisplacementToLimit": 52.456468551644555
    },
    {
      "offset": 0,
      "phase": 91.40219272937102,
      "meanDistance": 88.59780727062898,
      "conditionalLower": 70.00780727062897,
      "additionalDisplacementToLimit": 51.41780727062898
    },
    {
      "offset": 1,
      "phase": 92.4408540103866,
      "meanDistance": 87.5591459896134,
      "conditionalLower": 68.9691459896134,
      "additionalDisplacementToLimit": 50.3791459896134
    }
  ],
  "intervals": {
    "febAnchor": [
      72.81219272937102,
      109.99219272937103
    ],
    "augAnchor": [
      70.00780727062897,
      107.18780727062898
    ]
  },
  "overlap": [
    72.81219272937102,
    107.18780727062898
  ],
  "intersectionMinimumDistance": 72.81219272937102,
  "intersectionGap": 54.22219272937102
}
```
现代真实食门控不能解释974五月；古历误报、真实定朔误差、史载行用例外仍开放。下轮先查旧入交资产，再追宋69 L393–394混合尺度、常日月分及中准，不将真天象直接替代古历输出。未启动新生产run，不转GZ584，E4无新增/E5 OPEN，L477/508/510与28缺尾OPEN，旧28算子51签名226现代行、根状态日志/main/master冻结。
