# GZ464 定朔干名、中气置闰与时干地址
2026-12-02；前驱 e61b7ec55d9f69dbffc2d5be257fb774725131b5。
## 证据
实际web《宋史》79 https://zh.wikisource.org/zh-hans/宋史/卷079 “求朔弦望定日”及四库本 https://zh.wikisource.org/zh-hant/宋史_(四庫全書本)/卷079 ，定朔干名与后朔同则大，异则小，无中气闰月，其后注历进退；又明确日月迟疾盈缩可能四大三小，常仪调整三大二小，不能混为天文硬约束。《宋史》69四库本 https://zh.wikisource.org/zh-hans/宋史_(四庫全書本)/卷069 亦有同构干名大小月、无中气与七曜日辰和进退门控。电子原文，非原影。实际检索D→H早期资料仅返回五子元月干二手线索（S.0612V），没有新增1059年前独立时干例；不能把Y→M当D→H。
## 运算
GZ461原JS重新执行得到O；定朔日、注朔日分别比较相邻差及干名。连续中气取淳熙岁实/12平气，三种区间为定朔连续时间、定朔民日区间、注朔民日区间，均左闭右开；冬至锚用GZ461候选近冬至干支匹配，未独立锁定，按同一冬至锚向前后延长以覆盖1190末月（初步仅从有朔样本的历算年取中气导致末月缺中气，已修正）。以GZ462二手朔闰表1186闰七月8/17作外部约束，不将其作为拟合参数。无中气只是候选条件，未实现完整冬至月号、闰年选择等规则。D→H用后世五鼠形式H=(2*(D%5)+h)%10，固定时支模拟日地址±1，非证明1059年前该法存在。真实生日干支与注历事件日不可混用。
## 实际运行JS
重用GZ461文档的run(o)得到O。
```js
function experiment(o){
const D=5640n,F=10000n,Y=2059974n,P=1665525600n,year=Number(Y)/Number(D),unit=Number(D*F);
const moons=o.unique.filter(x=>x.phase===0).sort((a,b)=>a.noteDay-b.noteDay),stem=j=>(j+49)%10;
const anchors=[];for(let y=1184;y<=1191;y++){let a=moons.find(x=>x.y===y);if(!a)continue;let Q=(52421972n+BigInt(y-1176))*Y*F,M=Q-Q%P+BigInt(a.i)*P;anchors.push({y,t:a.meanDay-Number(M/(D*F)-Q/(D*F))+Number(Q%(D*F))/unit})}
const origin=anchors[0],terms=[];for(let y=1183;y<=1192;y++)for(let i=0;i<12;i++)terms.push({y,i,t:origin.t+(y-origin.y)*year+i*year/12});
const rows=moons.slice(0,-1).map((a,i)=>{let b=moons[i+1],def=b.defDay-a.defDay,note=b.noteDay-a.noteDay;let sets=[[a.defDay+a.hour/24,b.defDay+b.hour/24],[a.defDay,b.defDay],[a.noteDay,b.noteDay]].map(([lo,hi])=>terms.filter(z=>z.t>=lo&&z.t<hi).map(z=>`${z.y}:${z.i}`));return {date:a.note,def,note,defStemSame:stem(a.defDay)===stem(b.defDay),noteStemSame:stem(a.noteDay)===stem(b.noteDay),advA:a.advance,advB:b.advance,sets,leap:sets.map(s=>s.length===0)}});
const summary={n:rows.length,defBig:rows.filter(x=>x.def===30).length,noteBig:rows.filter(x=>x.note===30).length,defInvalid:rows.filter(x=>![29,30].includes(x.def)),noteInvalid:rows.filter(x=>![29,30].includes(x.note)),diff:rows.filter(x=>x.def!==x.note).length,up:rows.filter(x=>x.def===29&&x.note===30).length,down:rows.filter(x=>x.def===30&&x.note===29).length,stemDefCorrect:rows.filter(x=>x.defStemSame===(x.def===30)).length,stemNoteCorrect:rows.filter(x=>x.noteStemSame===(x.note===30)).length,crossStemCorrect:rows.filter(x=>x.defStemSame===(x.note===30)).length,leapCounts:[0,1,2].map(i=>rows.filter(x=>x.leap[i]).length),leapDiff:rows.filter(x=>new Set(x.leap).size>1),termDiff:rows.filter(x=>new Set(x.sets.map(s=>s.join())).size>1)};
const shifts=[-1,0,1].map(delta=>{let cases=[];for(let d=0;d<60;d++)for(let h=0;h<12;h++){let d1=(d+delta+60)%60,s=(2*(d%5)+h)%10,s1=(2*(d1%5)+h)%10;cases.push({s,s1,diff:(s1-s+10)%10})}return {delta,n:cases.length,unchanged:cases.filter(x=>x.s===x.s1).length,offsets:[...new Set(cases.map(x=>x.diff))]}});
return {summary,shifts,anchors:anchors.map(a=>({...a,residual:a.t-(origin.t+(a.y-origin.y)*year)})),rows,terms};
}
console.log(JSON.stringify(experiment(O),null,2));
```
## 实际输出
```json
{
 "summary": {
  "n": 86,
  "defBig": 45,
  "noteBig": 46,
  "defInvalid": [],
  "noteInvalid": [],
  "diff": 51,
  "up": 26,
  "down": 25,
  "stemDefCorrect": 86,
  "stemNoteCorrect": 86,
  "crossStemCorrect": 35,
  "leapCounts": [
   3,
   2,
   2
  ],
  "leapDiff": [
   {
    "date": "1184-1-15",
    "def": 30,
    "note": 30,
    "defStemSame": true,
    "noteStemSame": true,
    "advA": false,
    "advB": false,
    "sets": [
     [],
     [
      "1184:1"
     ],
     [
      "1184:1"
     ]
    ],
    "leap": [
     true,
     false,
     false
    ]
   },
   {
    "date": "1186-8-17",
    "def": 30,
    "note": 29,
    "defStemSame": true,
    "noteStemSame": false,
    "advA": true,
    "advB": false,
    "sets": [
     [
      "1186:9"
     ],
     [],
     []
    ],
    "leap": [
     false,
     true,
     true
    ]
   },
   {
    "date": "1186-9-15",
    "def": 29,
    "note": 29,
    "defStemSame": false,
    "noteStemSame": false,
    "advA": false,
    "advB": false,
    "sets": [
     [],
     [
      "1186:9"
     ],
     [
      "1186:9"
     ]
    ],
    "leap": [
     true,
     false,
     false
    ]
   }
  ],
  "termDiff": [
   {
    "date": "1184-1-15",
    "def": 30,
    "note": 30,
    "defStemSame": true,
    "noteStemSame": true,
    "advA": false,
    "advB": false,
    "sets": [
     [],
     [
      "1184:1"
     ],
     [
      "1184:1"
     ]
    ],
    "leap": [
     true,
     false,
     false
    ]
   },
   {
    "date": "1186-8-17",
    "def": 30,
    "note": 29,
    "defStemSame": true,
    "noteStemSame": false,
    "advA": true,
    "advB": false,
    "sets": [
     [
      "1186:9"
     ],
     [],
     []
    ],
    "leap": [
     false,
     true,
     true
    ]
   },
   {
    "date": "1186-9-15",
    "def": 29,
    "note": 29,
    "defStemSame": false,
    "noteStemSame": false,
    "advA": false,
    "advB": false,
    "sets": [
     [],
     [
      "1186:9"
     ],
     [
      "1186:9"
     ]
    ],
    "leap": [
     true,
     false,
     false
    ]
   }
  ]
 },
 "shifts": [
  {
   "delta": -1,
   "n": 720,
   "unchanged": 0,
   "offsets": [
    8
   ]
  },
  {
   "delta": 0,
   "n": 720,
   "unchanged": 720,
   "offsets": [
    0
   ]
  },
  {
   "delta": 1,
   "n": 720,
   "unchanged": 0,
   "offsets": [
    2
   ]
  }
 ],
 "anchors": [
  {
   "y": 1184,
   "t": 2153497.6170212766,
   "residual": 0
  },
  {
   "y": 1185,
   "t": 2153862.860638298,
   "residual": 0
  },
  {
   "y": 1186,
   "t": 2154228.104255319,
   "residual": 0
  },
  {
   "y": 1187,
   "t": 2154593.3478723406,
   "residual": 0
  },
  {
   "y": 1188,
   "t": 2154958.5914893616,
   "residual": 0
  },
  {
   "y": 1189,
   "t": 2155323.835106383,
   "residual": 0
  },
  {
   "y": 1190,
   "t": 2155689.078723404,
   "residual": 0
  }
 ],
 "rows": [
  {
   "date": "1184-1-15",
   "def": 30,
   "note": 30,
   "defStemSame": true,
   "noteStemSame": true,
   "advA": false,
   "advB": false,
   "sets": [
    [],
    [
     "1184:1"
    ],
    [
     "1184:1"
    ]
   ],
   "leap": [
    true,
    false,
    false
   ]
  },
  {
   "date": "1184-2-14",
   "def": 29,
   "note": 29,
   "defStemSame": false,
   "noteStemSame": false,
   "advA": false,
   "advB": false,
   "sets": [
    [
     "1184:2"
    ],
    [
     "1184:2"
    ],
    [
     "1184:2"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1184-3-14",
   "def": 29,
   "note": 30,
   "defStemSame": false,
   "noteStemSame": true,
   "advA": false,
   "advB": true,
   "sets": [
    [
     "1184:3"
    ],
    [
     "1184:3"
    ],
    [
     "1184:3"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1184-4-13",
   "def": 30,
   "note": 29,
   "defStemSame": true,
   "noteStemSame": false,
   "advA": true,
   "advB": false,
   "sets": [
    [
     "1184:4"
    ],
    [
     "1184:4"
    ],
    [
     "1184:4"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1184-5-12",
   "def": 29,
   "note": 29,
   "defStemSame": false,
   "noteStemSame": false,
   "advA": false,
   "advB": false,
   "sets": [
    [
     "1184:5"
    ],
    [
     "1184:5"
    ],
    [
     "1184:5"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1184-6-10",
   "def": 29,
   "note": 30,
   "defStemSame": false,
   "noteStemSame": true,
   "advA": false,
   "advB": true,
   "sets": [
    [
     "1184:6"
    ],
    [
     "1184:6"
    ],
    [
     "1184:6"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1184-7-10",
   "def": 30,
   "note": 29,
   "defStemSame": true,
   "noteStemSame": false,
   "advA": true,
   "advB": false,
   "sets": [
    [
     "1184:7"
    ],
    [
     "1184:7"
    ],
    [
     "1184:7"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1184-8-8",
   "def": 30,
   "note": 30,
   "defStemSame": true,
   "noteStemSame": true,
   "advA": false,
   "advB": false,
   "sets": [
    [
     "1184:8"
    ],
    [
     "1184:8"
    ],
    [
     "1184:8"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1184-9-7",
   "def": 29,
   "note": 29,
   "defStemSame": false,
   "noteStemSame": false,
   "advA": false,
   "advB": false,
   "sets": [
    [
     "1184:9"
    ],
    [
     "1184:9"
    ],
    [
     "1184:9"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1184-10-6",
   "def": 30,
   "note": 30,
   "defStemSame": true,
   "noteStemSame": true,
   "advA": false,
   "advB": false,
   "sets": [
    [
     "1184:10"
    ],
    [
     "1184:10"
    ],
    [
     "1184:10"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1184-11-5",
   "def": 30,
   "note": 30,
   "defStemSame": true,
   "noteStemSame": true,
   "advA": false,
   "advB": false,
   "sets": [
    [
     "1184:11"
    ],
    [
     "1184:11"
    ],
    [
     "1184:11"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1184-12-5",
   "def": 30,
   "note": 30,
   "defStemSame": true,
   "noteStemSame": true,
   "advA": false,
   "advB": false,
   "sets": [
    [
     "1185:0"
    ],
    [
     "1185:0"
    ],
    [
     "1185:0"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1185-1-4",
   "def": 29,
   "note": 29,
   "defStemSame": false,
   "noteStemSame": false,
   "advA": false,
   "advB": false,
   "sets": [
    [
     "1185:1"
    ],
    [
     "1185:1"
    ],
    [
     "1185:1"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1185-2-2",
   "def": 30,
   "note": 30,
   "defStemSame": true,
   "noteStemSame": true,
   "advA": false,
   "advB": false,
   "sets": [
    [
     "1185:2"
    ],
    [
     "1185:2"
    ],
    [
     "1185:2"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1185-3-4",
   "def": 29,
   "note": 29,
   "defStemSame": false,
   "noteStemSame": false,
   "advA": false,
   "advB": false,
   "sets": [
    [
     "1185:3"
    ],
    [
     "1185:3"
    ],
    [
     "1185:3"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1185-4-2",
   "def": 29,
   "note": 30,
   "defStemSame": false,
   "noteStemSame": true,
   "advA": false,
   "advB": true,
   "sets": [
    [
     "1185:4"
    ],
    [
     "1185:4"
    ],
    [
     "1185:4"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1185-5-2",
   "def": 30,
   "note": 29,
   "defStemSame": true,
   "noteStemSame": false,
   "advA": true,
   "advB": false,
   "sets": [
    [
     "1185:5"
    ],
    [
     "1185:5"
    ],
    [
     "1185:5"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1185-5-31",
   "def": 29,
   "note": 29,
   "defStemSame": false,
   "noteStemSame": false,
   "advA": false,
   "advB": false,
   "sets": [
    [
     "1185:6"
    ],
    [
     "1185:6"
    ],
    [
     "1185:6"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1185-6-29",
   "def": 29,
   "note": 30,
   "defStemSame": false,
   "noteStemSame": true,
   "advA": false,
   "advB": true,
   "sets": [
    [
     "1185:7"
    ],
    [
     "1185:7"
    ],
    [
     "1185:7"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1185-7-29",
   "def": 30,
   "note": 29,
   "defStemSame": true,
   "noteStemSame": false,
   "advA": true,
   "advB": false,
   "sets": [
    [
     "1185:8"
    ],
    [
     "1185:8"
    ],
    [
     "1185:8"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1185-8-27",
   "def": 29,
   "note": 30,
   "defStemSame": false,
   "noteStemSame": true,
   "advA": false,
   "advB": true,
   "sets": [
    [
     "1185:9"
    ],
    [
     "1185:9"
    ],
    [
     "1185:9"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1185-9-26",
   "def": 30,
   "note": 29,
   "defStemSame": true,
   "noteStemSame": false,
   "advA": true,
   "advB": false,
   "sets": [
    [
     "1185:10"
    ],
    [
     "1185:10"
    ],
    [
     "1185:10"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1185-10-25",
   "def": 30,
   "note": 30,
   "defStemSame": true,
   "noteStemSame": true,
   "advA": false,
   "advB": false,
   "sets": [
    [
     "1185:11"
    ],
    [
     "1185:11"
    ],
    [
     "1185:11"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1185-11-24",
   "def": 30,
   "note": 30,
   "defStemSame": true,
   "noteStemSame": true,
   "advA": false,
   "advB": false,
   "sets": [
    [
     "1186:0"
    ],
    [
     "1186:0"
    ],
    [
     "1186:0"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1185-12-24",
   "def": 29,
   "note": 30,
   "defStemSame": false,
   "noteStemSame": true,
   "advA": false,
   "advB": true,
   "sets": [
    [
     "1186:1"
    ],
    [
     "1186:1"
    ],
    [
     "1186:1"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1186-1-23",
   "def": 30,
   "note": 29,
   "defStemSame": true,
   "noteStemSame": false,
   "advA": true,
   "advB": false,
   "sets": [
    [
     "1186:2"
    ],
    [
     "1186:2"
    ],
    [
     "1186:2"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1186-2-21",
   "def": 30,
   "note": 30,
   "defStemSame": true,
   "noteStemSame": true,
   "advA": false,
   "advB": false,
   "sets": [
    [
     "1186:3"
    ],
    [
     "1186:3"
    ],
    [
     "1186:3"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1186-3-23",
   "def": 29,
   "note": 29,
   "defStemSame": false,
   "noteStemSame": false,
   "advA": false,
   "advB": false,
   "sets": [
    [
     "1186:4"
    ],
    [
     "1186:4"
    ],
    [
     "1186:4"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1186-4-21",
   "def": 29,
   "note": 30,
   "defStemSame": false,
   "noteStemSame": true,
   "advA": false,
   "advB": true,
   "sets": [
    [
     "1186:5"
    ],
    [
     "1186:5"
    ],
    [
     "1186:5"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1186-5-21",
   "def": 30,
   "note": 29,
   "defStemSame": true,
   "noteStemSame": false,
   "advA": true,
   "advB": false,
   "sets": [
    [
     "1186:6"
    ],
    [
     "1186:6"
    ],
    [
     "1186:6"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1186-6-19",
   "def": 29,
   "note": 29,
   "defStemSame": false,
   "noteStemSame": false,
   "advA": false,
   "advB": false,
   "sets": [
    [
     "1186:7"
    ],
    [
     "1186:7"
    ],
    [
     "1186:7"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1186-7-18",
   "def": 29,
   "note": 30,
   "defStemSame": false,
   "noteStemSame": true,
   "advA": false,
   "advB": true,
   "sets": [
    [
     "1186:8"
    ],
    [
     "1186:8"
    ],
    [
     "1186:8"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1186-8-17",
   "def": 30,
   "note": 29,
   "defStemSame": true,
   "noteStemSame": false,
   "advA": true,
   "advB": false,
   "sets": [
    [
     "1186:9"
    ],
    [],
    []
   ],
   "leap": [
    false,
    true,
    true
   ]
  },
  {
   "date": "1186-9-15",
   "def": 29,
   "note": 29,
   "defStemSame": false,
   "noteStemSame": false,
   "advA": false,
   "advB": false,
   "sets": [
    [],
    [
     "1186:9"
    ],
    [
     "1186:9"
    ]
   ],
   "leap": [
    true,
    false,
    false
   ]
  },
  {
   "date": "1186-10-14",
   "def": 30,
   "note": 30,
   "defStemSame": true,
   "noteStemSame": true,
   "advA": false,
   "advB": false,
   "sets": [
    [
     "1186:10"
    ],
    [
     "1186:10"
    ],
    [
     "1186:10"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1186-11-13",
   "def": 30,
   "note": 30,
   "defStemSame": true,
   "noteStemSame": true,
   "advA": false,
   "advB": false,
   "sets": [
    [
     "1186:11"
    ],
    [
     "1186:11"
    ],
    [
     "1186:11"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1186-12-13",
   "def": 29,
   "note": 30,
   "defStemSame": false,
   "noteStemSame": true,
   "advA": false,
   "advB": true,
   "sets": [
    [
     "1187:0"
    ],
    [
     "1187:0"
    ],
    [
     "1187:0"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1187-1-12",
   "def": 30,
   "note": 29,
   "defStemSame": true,
   "noteStemSame": false,
   "advA": true,
   "advB": false,
   "sets": [
    [
     "1187:1"
    ],
    [
     "1187:1"
    ],
    [
     "1187:1"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1187-2-10",
   "def": 30,
   "note": 30,
   "defStemSame": true,
   "noteStemSame": true,
   "advA": false,
   "advB": false,
   "sets": [
    [
     "1187:2"
    ],
    [
     "1187:2"
    ],
    [
     "1187:2"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1187-3-12",
   "def": 29,
   "note": 30,
   "defStemSame": false,
   "noteStemSame": true,
   "advA": false,
   "advB": true,
   "sets": [
    [
     "1187:3"
    ],
    [
     "1187:3"
    ],
    [
     "1187:3"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1187-4-11",
   "def": 30,
   "note": 29,
   "defStemSame": true,
   "noteStemSame": false,
   "advA": true,
   "advB": false,
   "sets": [
    [
     "1187:4"
    ],
    [
     "1187:4"
    ],
    [
     "1187:4"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1187-5-10",
   "def": 29,
   "note": 30,
   "defStemSame": false,
   "noteStemSame": true,
   "advA": false,
   "advB": true,
   "sets": [
    [
     "1187:5"
    ],
    [
     "1187:5"
    ],
    [
     "1187:5"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1187-6-9",
   "def": 30,
   "note": 29,
   "defStemSame": true,
   "noteStemSame": false,
   "advA": true,
   "advB": false,
   "sets": [
    [
     "1187:6"
    ],
    [
     "1187:6"
    ],
    [
     "1187:6"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1187-7-8",
   "def": 29,
   "note": 29,
   "defStemSame": false,
   "noteStemSame": false,
   "advA": false,
   "advB": false,
   "sets": [
    [
     "1187:7"
    ],
    [
     "1187:7"
    ],
    [
     "1187:7"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1187-8-6",
   "def": 29,
   "note": 30,
   "defStemSame": false,
   "noteStemSame": true,
   "advA": false,
   "advB": true,
   "sets": [
    [
     "1187:8"
    ],
    [
     "1187:8"
    ],
    [
     "1187:8"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1187-9-5",
   "def": 30,
   "note": 29,
   "defStemSame": true,
   "noteStemSame": false,
   "advA": true,
   "advB": false,
   "sets": [
    [
     "1187:9"
    ],
    [
     "1187:9"
    ],
    [
     "1187:9"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1187-10-4",
   "def": 29,
   "note": 29,
   "defStemSame": false,
   "noteStemSame": false,
   "advA": false,
   "advB": false,
   "sets": [
    [
     "1187:10"
    ],
    [
     "1187:10"
    ],
    [
     "1187:10"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1187-11-2",
   "def": 30,
   "note": 30,
   "defStemSame": true,
   "noteStemSame": true,
   "advA": false,
   "advB": false,
   "sets": [
    [
     "1187:11"
    ],
    [
     "1187:11"
    ],
    [
     "1187:11"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1187-12-2",
   "def": 29,
   "note": 30,
   "defStemSame": false,
   "noteStemSame": true,
   "advA": false,
   "advB": true,
   "sets": [
    [
     "1188:0"
    ],
    [
     "1188:0"
    ],
    [
     "1188:0"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1188-1-1",
   "def": 30,
   "note": 29,
   "defStemSame": true,
   "noteStemSame": false,
   "advA": true,
   "advB": false,
   "sets": [
    [
     "1188:1"
    ],
    [
     "1188:1"
    ],
    [
     "1188:1"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1188-1-30",
   "def": 30,
   "note": 30,
   "defStemSame": true,
   "noteStemSame": true,
   "advA": false,
   "advB": false,
   "sets": [
    [
     "1188:2"
    ],
    [
     "1188:2"
    ],
    [
     "1188:2"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1188-2-29",
   "def": 30,
   "note": 30,
   "defStemSame": true,
   "noteStemSame": true,
   "advA": false,
   "advB": false,
   "sets": [
    [
     "1188:3"
    ],
    [
     "1188:3"
    ],
    [
     "1188:3"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1188-3-30",
   "def": 29,
   "note": 30,
   "defStemSame": false,
   "noteStemSame": true,
   "advA": false,
   "advB": true,
   "sets": [
    [
     "1188:4"
    ],
    [
     "1188:4"
    ],
    [
     "1188:4"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1188-4-29",
   "def": 30,
   "note": 29,
   "defStemSame": true,
   "noteStemSame": false,
   "advA": true,
   "advB": false,
   "sets": [
    [
     "1188:5"
    ],
    [
     "1188:5"
    ],
    [
     "1188:5"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1188-5-28",
   "def": 29,
   "note": 30,
   "defStemSame": false,
   "noteStemSame": true,
   "advA": false,
   "advB": true,
   "sets": [
    [
     "1188:6"
    ],
    [
     "1188:6"
    ],
    [
     "1188:6"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1188-6-27",
   "def": 30,
   "note": 29,
   "defStemSame": true,
   "noteStemSame": false,
   "advA": true,
   "advB": false,
   "sets": [
    [
     "1188:7"
    ],
    [
     "1188:7"
    ],
    [
     "1188:7"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1188-7-26",
   "def": 29,
   "note": 29,
   "defStemSame": false,
   "noteStemSame": false,
   "advA": false,
   "advB": false,
   "sets": [
    [
     "1188:8"
    ],
    [
     "1188:8"
    ],
    [
     "1188:8"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1188-8-24",
   "def": 29,
   "note": 30,
   "defStemSame": false,
   "noteStemSame": true,
   "advA": false,
   "advB": true,
   "sets": [
    [
     "1188:9"
    ],
    [
     "1188:9"
    ],
    [
     "1188:9"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1188-9-23",
   "def": 30,
   "note": 29,
   "defStemSame": true,
   "noteStemSame": false,
   "advA": true,
   "advB": false,
   "sets": [
    [
     "1188:10"
    ],
    [
     "1188:10"
    ],
    [
     "1188:10"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1188-10-22",
   "def": 29,
   "note": 29,
   "defStemSame": false,
   "noteStemSame": false,
   "advA": false,
   "advB": false,
   "sets": [
    [
     "1188:11"
    ],
    [
     "1188:11"
    ],
    [
     "1188:11"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1188-11-20",
   "def": 30,
   "note": 30,
   "defStemSame": true,
   "noteStemSame": true,
   "advA": false,
   "advB": false,
   "sets": [
    [
     "1189:0"
    ],
    [
     "1189:0"
    ],
    [
     "1189:0"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1188-12-20",
   "def": 29,
   "note": 30,
   "defStemSame": false,
   "noteStemSame": true,
   "advA": false,
   "advB": true,
   "sets": [
    [
     "1189:1"
    ],
    [
     "1189:1"
    ],
    [
     "1189:1"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1189-1-19",
   "def": 30,
   "note": 29,
   "defStemSame": true,
   "noteStemSame": false,
   "advA": true,
   "advB": false,
   "sets": [
    [
     "1189:2"
    ],
    [
     "1189:2"
    ],
    [
     "1189:2"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1189-2-17",
   "def": 30,
   "note": 30,
   "defStemSame": true,
   "noteStemSame": true,
   "advA": false,
   "advB": false,
   "sets": [
    [
     "1189:3"
    ],
    [
     "1189:3"
    ],
    [
     "1189:3"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1189-3-19",
   "def": 29,
   "note": 30,
   "defStemSame": false,
   "noteStemSame": true,
   "advA": false,
   "advB": true,
   "sets": [
    [
     "1189:4"
    ],
    [
     "1189:4"
    ],
    [
     "1189:4"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1189-4-18",
   "def": 30,
   "note": 29,
   "defStemSame": true,
   "noteStemSame": false,
   "advA": true,
   "advB": false,
   "sets": [
    [
     "1189:5"
    ],
    [
     "1189:5"
    ],
    [
     "1189:5"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1189-5-17",
   "def": 30,
   "note": 30,
   "defStemSame": true,
   "noteStemSame": true,
   "advA": false,
   "advB": false,
   "sets": [
    [
     "1189:6"
    ],
    [
     "1189:6"
    ],
    [
     "1189:6"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1189-6-16",
   "def": 29,
   "note": 29,
   "defStemSame": false,
   "noteStemSame": false,
   "advA": false,
   "advB": false,
   "sets": [
    [],
    [],
    []
   ],
   "leap": [
    true,
    true,
    true
   ]
  },
  {
   "date": "1189-7-15",
   "def": 30,
   "note": 30,
   "defStemSame": true,
   "noteStemSame": true,
   "advA": false,
   "advB": false,
   "sets": [
    [
     "1189:7"
    ],
    [
     "1189:7"
    ],
    [
     "1189:7"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1189-8-14",
   "def": 29,
   "note": 29,
   "defStemSame": false,
   "noteStemSame": false,
   "advA": false,
   "advB": false,
   "sets": [
    [
     "1189:8"
    ],
    [
     "1189:8"
    ],
    [
     "1189:8"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1189-9-12",
   "def": 29,
   "note": 30,
   "defStemSame": false,
   "noteStemSame": true,
   "advA": false,
   "advB": true,
   "sets": [
    [
     "1189:9"
    ],
    [
     "1189:9"
    ],
    [
     "1189:9"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1189-10-12",
   "def": 30,
   "note": 29,
   "defStemSame": true,
   "noteStemSame": false,
   "advA": true,
   "advB": false,
   "sets": [
    [
     "1189:10"
    ],
    [
     "1189:10"
    ],
    [
     "1189:10"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1189-11-10",
   "def": 29,
   "note": 30,
   "defStemSame": false,
   "noteStemSame": true,
   "advA": false,
   "advB": true,
   "sets": [
    [
     "1189:11"
    ],
    [
     "1189:11"
    ],
    [
     "1189:11"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1189-12-10",
   "def": 30,
   "note": 29,
   "defStemSame": true,
   "noteStemSame": false,
   "advA": true,
   "advB": false,
   "sets": [
    [
     "1190:0"
    ],
    [
     "1190:0"
    ],
    [
     "1190:0"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1190-1-8",
   "def": 29,
   "note": 30,
   "defStemSame": false,
   "noteStemSame": true,
   "advA": false,
   "advB": true,
   "sets": [
    [
     "1190:1"
    ],
    [
     "1190:1"
    ],
    [
     "1190:1"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1190-2-7",
   "def": 30,
   "note": 29,
   "defStemSame": true,
   "noteStemSame": false,
   "advA": true,
   "advB": false,
   "sets": [
    [
     "1190:2"
    ],
    [
     "1190:2"
    ],
    [
     "1190:2"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1190-3-8",
   "def": 29,
   "note": 30,
   "defStemSame": false,
   "noteStemSame": true,
   "advA": false,
   "advB": true,
   "sets": [
    [
     "1190:3"
    ],
    [
     "1190:3"
    ],
    [
     "1190:3"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1190-4-7",
   "def": 30,
   "note": 29,
   "defStemSame": true,
   "noteStemSame": false,
   "advA": true,
   "advB": false,
   "sets": [
    [
     "1190:4"
    ],
    [
     "1190:4"
    ],
    [
     "1190:4"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1190-5-6",
   "def": 30,
   "note": 30,
   "defStemSame": true,
   "noteStemSame": true,
   "advA": false,
   "advB": false,
   "sets": [
    [
     "1190:5"
    ],
    [
     "1190:5"
    ],
    [
     "1190:5"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1190-6-5",
   "def": 29,
   "note": 30,
   "defStemSame": false,
   "noteStemSame": true,
   "advA": false,
   "advB": true,
   "sets": [
    [
     "1190:6"
    ],
    [
     "1190:6"
    ],
    [
     "1190:6"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1190-7-5",
   "def": 30,
   "note": 29,
   "defStemSame": true,
   "noteStemSame": false,
   "advA": true,
   "advB": false,
   "sets": [
    [
     "1190:7"
    ],
    [
     "1190:7"
    ],
    [
     "1190:7"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1190-8-3",
   "def": 29,
   "note": 30,
   "defStemSame": false,
   "noteStemSame": true,
   "advA": false,
   "advB": true,
   "sets": [
    [
     "1190:8"
    ],
    [
     "1190:8"
    ],
    [
     "1190:8"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1190-9-2",
   "def": 30,
   "note": 29,
   "defStemSame": true,
   "noteStemSame": false,
   "advA": true,
   "advB": false,
   "sets": [
    [
     "1190:9"
    ],
    [
     "1190:9"
    ],
    [
     "1190:9"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1190-10-1",
   "def": 29,
   "note": 30,
   "defStemSame": false,
   "noteStemSame": true,
   "advA": false,
   "advB": true,
   "sets": [
    [
     "1190:10"
    ],
    [
     "1190:10"
    ],
    [
     "1190:10"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1190-10-31",
   "def": 30,
   "note": 29,
   "defStemSame": true,
   "noteStemSame": false,
   "advA": true,
   "advB": false,
   "sets": [
    [
     "1190:11"
    ],
    [
     "1190:11"
    ],
    [
     "1190:11"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  },
  {
   "date": "1190-11-29",
   "def": 29,
   "note": 30,
   "defStemSame": false,
   "noteStemSame": true,
   "advA": false,
   "advB": true,
   "sets": [
    [
     "1191:0"
    ],
    [
     "1191:0"
    ],
    [
     "1191:0"
    ]
   ],
   "leap": [
    false,
    false,
    false
   ]
  }
 ],
 "terms": [
  {
   "y": 1183,
   "i": 0,
   "t": 2153132.373404255
  },
  {
   "y": 1183,
   "i": 1,
   "t": 2153162.81037234
  },
  {
   "y": 1183,
   "i": 2,
   "t": 2153193.2473404254
  },
  {
   "y": 1183,
   "i": 3,
   "t": 2153223.6843085103
  },
  {
   "y": 1183,
   "i": 4,
   "t": 2153254.1212765956
  },
  {
   "y": 1183,
   "i": 5,
   "t": 2153284.5582446805
  },
  {
   "y": 1183,
   "i": 6,
   "t": 2153314.995212766
  },
  {
   "y": 1183,
   "i": 7,
   "t": 2153345.4321808508
  },
  {
   "y": 1183,
   "i": 8,
   "t": 2153375.869148936
  },
  {
   "y": 1183,
   "i": 9,
   "t": 2153406.306117021
  },
  {
   "y": 1183,
   "i": 10,
   "t": 2153436.7430851064
  },
  {
   "y": 1183,
   "i": 11,
   "t": 2153467.1800531913
  },
  {
   "y": 1184,
   "i": 0,
   "t": 2153497.6170212766
  },
  {
   "y": 1184,
   "i": 1,
   "t": 2153528.0539893615
  },
  {
   "y": 1184,
   "i": 2,
   "t": 2153558.490957447
  },
  {
   "y": 1184,
   "i": 3,
   "t": 2153588.9279255318
  },
  {
   "y": 1184,
   "i": 4,
   "t": 2153619.364893617
  },
  {
   "y": 1184,
   "i": 5,
   "t": 2153649.801861702
  },
  {
   "y": 1184,
   "i": 6,
   "t": 2153680.2388297874
  },
  {
   "y": 1184,
   "i": 7,
   "t": 2153710.6757978722
  },
  {
   "y": 1184,
   "i": 8,
   "t": 2153741.1127659576
  },
  {
   "y": 1184,
   "i": 9,
   "t": 2153771.5497340425
  },
  {
   "y": 1184,
   "i": 10,
   "t": 2153801.986702128
  },
  {
   "y": 1184,
   "i": 11,
   "t": 2153832.4236702127
  },
  {
   "y": 1185,
   "i": 0,
   "t": 2153862.860638298
  },
  {
   "y": 1185,
   "i": 1,
   "t": 2153893.297606383
  },
  {
   "y": 1185,
   "i": 2,
   "t": 2153923.7345744683
  },
  {
   "y": 1185,
   "i": 3,
   "t": 2153954.171542553
  },
  {
   "y": 1185,
   "i": 4,
   "t": 2153984.6085106386
  },
  {
   "y": 1185,
   "i": 5,
   "t": 2154015.0454787235
  },
  {
   "y": 1185,
   "i": 6,
   "t": 2154045.482446809
  },
  {
   "y": 1185,
   "i": 7,
   "t": 2154075.9194148937
  },
  {
   "y": 1185,
   "i": 8,
   "t": 2154106.356382979
  },
  {
   "y": 1185,
   "i": 9,
   "t": 2154136.793351064
  },
  {
   "y": 1185,
   "i": 10,
   "t": 2154167.2303191493
  },
  {
   "y": 1185,
   "i": 11,
   "t": 2154197.667287234
  },
  {
   "y": 1186,
   "i": 0,
   "t": 2154228.104255319
  },
  {
   "y": 1186,
   "i": 1,
   "t": 2154258.541223404
  },
  {
   "y": 1186,
   "i": 2,
   "t": 2154288.9781914894
  },
  {
   "y": 1186,
   "i": 3,
   "t": 2154319.4151595742
  },
  {
   "y": 1186,
   "i": 4,
   "t": 2154349.8521276596
  },
  {
   "y": 1186,
   "i": 5,
   "t": 2154380.2890957445
  },
  {
   "y": 1186,
   "i": 6,
   "t": 2154410.72606383
  },
  {
   "y": 1186,
   "i": 7,
   "t": 2154441.1630319147
  },
  {
   "y": 1186,
   "i": 8,
   "t": 2154471.6
  },
  {
   "y": 1186,
   "i": 9,
   "t": 2154502.036968085
  },
  {
   "y": 1186,
   "i": 10,
   "t": 2154532.4739361703
  },
  {
   "y": 1186,
   "i": 11,
   "t": 2154562.910904255
  },
  {
   "y": 1187,
   "i": 0,
   "t": 2154593.3478723406
  },
  {
   "y": 1187,
   "i": 1,
   "t": 2154623.7848404255
  },
  {
   "y": 1187,
   "i": 2,
   "t": 2154654.221808511
  },
  {
   "y": 1187,
   "i": 3,
   "t": 2154684.6587765957
  },
  {
   "y": 1187,
   "i": 4,
   "t": 2154715.095744681
  },
  {
   "y": 1187,
   "i": 5,
   "t": 2154745.532712766
  },
  {
   "y": 1187,
   "i": 6,
   "t": 2154775.9696808513
  },
  {
   "y": 1187,
   "i": 7,
   "t": 2154806.406648936
  },
  {
   "y": 1187,
   "i": 8,
   "t": 2154836.8436170216
  },
  {
   "y": 1187,
   "i": 9,
   "t": 2154867.2805851065
  },
  {
   "y": 1187,
   "i": 10,
   "t": 2154897.717553192
  },
  {
   "y": 1187,
   "i": 11,
   "t": 2154928.1545212767
  },
  {
   "y": 1188,
   "i": 0,
   "t": 2154958.5914893616
  },
  {
   "y": 1188,
   "i": 1,
   "t": 2154989.0284574465
  },
  {
   "y": 1188,
   "i": 2,
   "t": 2155019.465425532
  },
  {
   "y": 1188,
   "i": 3,
   "t": 2155049.9023936167
  },
  {
   "y": 1188,
   "i": 4,
   "t": 2155080.339361702
  },
  {
   "y": 1188,
   "i": 5,
   "t": 2155110.776329787
  },
  {
   "y": 1188,
   "i": 6,
   "t": 2155141.2132978723
  },
  {
   "y": 1188,
   "i": 7,
   "t": 2155171.650265957
  },
  {
   "y": 1188,
   "i": 8,
   "t": 2155202.0872340426
  },
  {
   "y": 1188,
   "i": 9,
   "t": 2155232.5242021275
  },
  {
   "y": 1188,
   "i": 10,
   "t": 2155262.961170213
  },
  {
   "y": 1188,
   "i": 11,
   "t": 2155293.3981382977
  },
  {
   "y": 1189,
   "i": 0,
   "t": 2155323.835106383
  },
  {
   "y": 1189,
   "i": 1,
   "t": 2155354.272074468
  },
  {
   "y": 1189,
   "i": 2,
   "t": 2155384.7090425533
  },
  {
   "y": 1189,
   "i": 3,
   "t": 2155415.146010638
  },
  {
   "y": 1189,
   "i": 4,
   "t": 2155445.5829787236
  },
  {
   "y": 1189,
   "i": 5,
   "t": 2155476.0199468085
  },
  {
   "y": 1189,
   "i": 6,
   "t": 2155506.456914894
  },
  {
   "y": 1189,
   "i": 7,
   "t": 2155536.8938829787
  },
  {
   "y": 1189,
   "i": 8,
   "t": 2155567.330851064
  },
  {
   "y": 1189,
   "i": 9,
   "t": 2155597.767819149
  },
  {
   "y": 1189,
   "i": 10,
   "t": 2155628.2047872343
  },
  {
   "y": 1189,
   "i": 11,
   "t": 2155658.641755319
  },
  {
   "y": 1190,
   "i": 0,
   "t": 2155689.078723404
  },
  {
   "y": 1190,
   "i": 1,
   "t": 2155719.515691489
  },
  {
   "y": 1190,
   "i": 2,
   "t": 2155749.9526595743
  },
  {
   "y": 1190,
   "i": 3,
   "t": 2155780.389627659
  },
  {
   "y": 1190,
   "i": 4,
   "t": 2155810.8265957446
  },
  {
   "y": 1190,
   "i": 5,
   "t": 2155841.2635638295
  },
  {
   "y": 1190,
   "i": 6,
   "t": 2155871.700531915
  },
  {
   "y": 1190,
   "i": 7,
   "t": 2155902.1374999997
  },
  {
   "y": 1190,
   "i": 8,
   "t": 2155932.574468085
  },
  {
   "y": 1190,
   "i": 9,
   "t": 2155963.01143617
  },
  {
   "y": 1190,
   "i": 10,
   "t": 2155993.4484042553
  },
  {
   "y": 1190,
   "i": 11,
   "t": 2156023.88537234
  },
  {
   "y": 1191,
   "i": 0,
   "t": 2156054.3223404256
  },
  {
   "y": 1191,
   "i": 1,
   "t": 2156084.7593085105
  },
  {
   "y": 1191,
   "i": 2,
   "t": 2156115.196276596
  },
  {
   "y": 1191,
   "i": 3,
   "t": 2156145.6332446807
  },
  {
   "y": 1191,
   "i": 4,
   "t": 2156176.070212766
  },
  {
   "y": 1191,
   "i": 5,
   "t": 2156206.507180851
  },
  {
   "y": 1191,
   "i": 6,
   "t": 2156236.9441489363
  },
  {
   "y": 1191,
   "i": 7,
   "t": 2156267.381117021
  },
  {
   "y": 1191,
   "i": 8,
   "t": 2156297.8180851066
  },
  {
   "y": 1191,
   "i": 9,
   "t": 2156328.2550531914
  },
  {
   "y": 1191,
   "i": 10,
   "t": 2156358.692021277
  },
  {
   "y": 1191,
   "i": 11,
   "t": 2156389.1289893617
  },
  {
   "y": 1192,
   "i": 0,
   "t": 2156419.565957447
  },
  {
   "y": 1192,
   "i": 1,
   "t": 2156450.002925532
  },
  {
   "y": 1192,
   "i": 2,
   "t": 2156480.4398936173
  },
  {
   "y": 1192,
   "i": 3,
   "t": 2156510.876861702
  },
  {
   "y": 1192,
   "i": 4,
   "t": 2156541.3138297875
  },
  {
   "y": 1192,
   "i": 5,
   "t": 2156571.7507978724
  },
  {
   "y": 1192,
   "i": 6,
   "t": 2156602.187765958
  },
  {
   "y": 1192,
   "i": 7,
   "t": 2156632.6247340427
  },
  {
   "y": 1192,
   "i": 8,
   "t": 2156663.061702128
  },
  {
   "y": 1192,
   "i": 9,
   "t": 2156693.498670213
  },
  {
   "y": 1192,
   "i": 10,
   "t": 2156723.9356382983
  },
  {
   "y": 1192,
   "i": 11,
   "t": 2156754.372606383
  }
 ]
}
```
根状态及日志此前读空未覆盖，状态增量合并。E4不升格/E5 OPEN；CLI/CI/P1–P8 NOT_RUN，原影、独立历元、真实历史D→H/旧缺口保留；main/master冻结。