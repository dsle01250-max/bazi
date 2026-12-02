# GZ472 四杀没四维与太阳过次换键
2026-12-02；前驱 ad7f2d4bd1efb66452517228acef8e727bda70fb。
## 本轮实际外部证据
吴羽《唐宋四大吉时的理论来源、变化及其实践》中央研究院史语所集刊88.2 (2017) https://www11.ihp.sinica.edu.tw/storage/w2_file/2857pjdPbqn.pdf ：pp261–262（电子L418–449）《地理新书》旧星命月改历算日躔所在辰次；p262（PDF零基17）本轮web截图成功，p265（零基20）表截图成功；p266（零基21）截图超时，但电子L504–536可读。p265表明确《武经总要》十二宫、《地理新书》《筮原总录》十二次，不将二者预设为同一精确坐标。原书引文夏至鹑尾、季组子为吴羽校为鹑首、乙，记录原读；筮原霜降的寒露亦为作者校订。GZ471截图失败本轮只补得17、20，墓志原拓仍未核。
《武经总要》后集20 https://www.shidianguji.com/book/SK1390/chapter/1l94varbcsr3i 及 https://www.zhonghuashu.com/wiki/武經總要_(四庫全書本)/後集卷20 检索返回正文，旧孟仲季规则、八十五年退一度、太阳至双鱼才用甲丙庚壬，并明言辰戌丑未四杀、乾坤艮巽四维；同卷另一表雨水后一日而非二日、处暑后四日而非七日（吴羽p264注72），保持异表。沈括《梦溪笔谈》卷7 https://www.shidianguji.com/book/SBCK364/chapter/SBCK364_13 与 https://www.shidianguji.com/zh/book/NGJ892411999008621111817/chapter/1luu7m1jxf47v 搜索结果明确日躔过宫及雨水后1/春分后4/谷雨后5，未逐段核原影。清《御定星历考原》卷5 https://zh.wikisource.org/zh-hans/御定星历考原_(四库全书本)/卷5 正月亥加甲丙庚壬，四杀临四维；《协纪辨方书》全览1 https://zh.wikisource.org/zh-hans/钦定协纪辨方书_(四库全书本)/全览1 另明示四杀没与贵登天门、十二天将不是同一步，不能把全部凶将藏没直接等同四杀。清文本作晚出解释，宋武经总要已给四墓四维，非清文倒推。
吴羽p266–267：1211嘉定历小满后4日戌正缺刻起甲组、霜降后8日卯正一刻起乙组；1256宝祐历十一条见表；1182淳熙残片小满后4日仍见四维组及文字/干支疑问，作者视有误，仍保留反例，不改参数。本轮未核官历实物。论文将改革年代置1034–1041，后续实践可能延至熙宁；没有独立断定精确敕令年。
## 实验
24环由子起，支j在2j，月将加时h，相对旋转T(s)=h+2(s−j) mod24，四墓s=1,4,7,10，四维索引3,9,15,21；故h−2j≡1 mod6（4解）。旧月i从正月1计，建=i+1、将=12−i mod12，建+将=13≡1 mod12；代入h≡1−2i mod6，与GZ471公式一致。288组合实际枚举，非吉凶有效性证据。相邻月将四时集合完全不交；跨实际过次时刻应切换，不把当日全部归一类。四墓投影和十二天将另模块，下轮验贵登天门及六凶神受制，保留地理新书/武经总要例不同字。
日差数组按雨水至大寒排序，地理A、武经W、筮原Z、1256历C（雨水缺）。按有符号日差逐项绝对比较；大寒前一日−1至后一日+1差2日，与论文叙述差3日可能为含首尾口径，不能抹平。1211两条对A均差1日。以平气间隔365.243617/24作明确的粗粒度代理，旧节起到各新中气+offset之间全部是相邻月将，累积窗口计算；不是真实逐年过次、岁差量、恒星黄经、历史采用率或现代精确天文。各源日差差异不能直接归单一固定岁差常数。1256日内时刻尚不独立计算，原影待核。
## 实际V8
```js
function run(){
const ring=[..."子癸丑艮寅甲卯乙辰巽巳丙午丁未坤申庚酉辛戌乾亥壬"],B="子丑寅卯辰巳午未申酉戌亥",m=(x,n)=>(x%n+n)%n;
const graves=[1,4,7,10],corners=[3,9,15,21],G=j=>Array.from({length:24},(_,h)=>h).filter(h=>graves.every(s=>corners.includes(m(h+2*(s-j),24))));
const rows=Array.from({length:12},(_,i)=>{let j=m(11-i,12),g=G(j),old=Array.from({length:4},(_,k)=>m(5-2*i+6*k,24));return {month:i+1,build:B[m(i+2,12)],general:B[j],hours:g.map(h=>ring[h]),same:g.length===4&&old.every(h=>g.includes(h)),intersectionNext:g.filter(h=>G(m(j-1,12)).includes(h)).length,example:g.map(h=>({hour:ring[h],mapped:graves.map(s=>ring[m(h+2*(s-j),24)])}))}});
const qi=["雨水","春分","谷雨","小满","夏至","大暑","处暑","秋分","霜降","小雪","冬至","大寒"];
const A=[-1,2,4,5,4,2,3,7,9,7,4,-1],W=[2,3,5,5,6,3,7,8,10,8,4,1],Z=[-1,2,5,5,4,3,3,7,9,7,4,1],C=[null,2,5,5,4,3,4,7,8,8,3,1];
const meanYear=365.2436170212766,half=meanYear/24;
const comparisons=(x,y)=>{let ds=x.map((v,i)=>v===null||y[i]===null?null:y[i]-v).filter(v=>v!==null);return {n:ds.length,same:ds.filter(d=>d===0).length,meanAbs:ds.reduce((s,d)=>s+Math.abs(d),0)/ds.length,maxAbs:Math.max(...ds.map(Math.abs)),absSum:ds.reduce((s,d)=>s+Math.abs(d),0)}};
const oldDisagree=x=>x.reduce((s,d)=>s+half+d,0);
const timing={A,W,Z,C,half,oldVsA:{days:oldDisagree(A),fraction:oldDisagree(A)/meanYear},oldVsW:{days:oldDisagree(W),fraction:oldDisagree(W)/meanYear},oldVsZ:{days:oldDisagree(Z),fraction:oldDisagree(Z)/meanYear},Aw:comparisons(A,W),Az:comparisons(A,Z),Ac:comparisons(A,C),annualProxyAvW:comparisons(A,W).absSum/meanYear,offsets:qi.map((q,i)=>({q,A:A[i],W:W[i],Z:Z[i],C:C[i],group:rows[i].hours}))};
let projections=[];for(let j=0;j<12;j++)for(let h=0;h<24;h++){let q=graves.map(s=>m(h+2*(s-j),24));projections.push({j,h,valid:q.every(v=>corners.includes(v)),offset:m(h-2*j,6)})}
return {rows,counts:{n:projections.length,valid:projections.filter(x=>x.valid).length,modRuleMatches:projections.filter(x=>x.valid===(x.offset===1)).length,oldFormula:rows.filter(x=>x.same).length,distinctGroups:new Set(rows.map(x=>x.hours.join())).size,adjacentDisjoint:rows.filter(x=>x.intersectionNext===0).length},timing};
}
console.log(JSON.stringify(run(),null,2))
```
## 实际输出
```json
{
  "rows": [
    {
      "month": 1,
      "build": "寅",
      "general": "亥",
      "hours": [
        "甲",
        "丙",
        "庚",
        "壬"
      ],
      "same": true,
      "intersectionNext": 0,
      "example": [
        {
          "hour": "甲",
          "mapped": [
            "巽",
            "坤",
            "乾",
            "艮"
          ]
        },
        {
          "hour": "丙",
          "mapped": [
            "坤",
            "乾",
            "艮",
            "巽"
          ]
        },
        {
          "hour": "庚",
          "mapped": [
            "乾",
            "艮",
            "巽",
            "坤"
          ]
        },
        {
          "hour": "壬",
          "mapped": [
            "艮",
            "巽",
            "坤",
            "乾"
          ]
        }
      ]
    },
    {
      "month": 2,
      "build": "卯",
      "general": "戌",
      "hours": [
        "艮",
        "巽",
        "坤",
        "乾"
      ],
      "same": true,
      "intersectionNext": 0,
      "example": [
        {
          "hour": "艮",
          "mapped": [
            "巽",
            "坤",
            "乾",
            "艮"
          ]
        },
        {
          "hour": "巽",
          "mapped": [
            "坤",
            "乾",
            "艮",
            "巽"
          ]
        },
        {
          "hour": "坤",
          "mapped": [
            "乾",
            "艮",
            "巽",
            "坤"
          ]
        },
        {
          "hour": "乾",
          "mapped": [
            "艮",
            "巽",
            "坤",
            "乾"
          ]
        }
      ]
    },
    {
      "month": 3,
      "build": "辰",
      "general": "酉",
      "hours": [
        "癸",
        "乙",
        "丁",
        "辛"
      ],
      "same": true,
      "intersectionNext": 0,
      "example": [
        {
          "hour": "癸",
          "mapped": [
            "巽",
            "坤",
            "乾",
            "艮"
          ]
        },
        {
          "hour": "乙",
          "mapped": [
            "坤",
            "乾",
            "艮",
            "巽"
          ]
        },
        {
          "hour": "丁",
          "mapped": [
            "乾",
            "艮",
            "巽",
            "坤"
          ]
        },
        {
          "hour": "辛",
          "mapped": [
            "艮",
            "巽",
            "坤",
            "乾"
          ]
        }
      ]
    },
    {
      "month": 4,
      "build": "巳",
      "general": "申",
      "hours": [
        "甲",
        "丙",
        "庚",
        "壬"
      ],
      "same": true,
      "intersectionNext": 0,
      "example": [
        {
          "hour": "甲",
          "mapped": [
            "坤",
            "乾",
            "艮",
            "巽"
          ]
        },
        {
          "hour": "丙",
          "mapped": [
            "乾",
            "艮",
            "巽",
            "坤"
          ]
        },
        {
          "hour": "庚",
          "mapped": [
            "艮",
            "巽",
            "坤",
            "乾"
          ]
        },
        {
          "hour": "壬",
          "mapped": [
            "巽",
            "坤",
            "乾",
            "艮"
          ]
        }
      ]
    },
    {
      "month": 5,
      "build": "午",
      "general": "未",
      "hours": [
        "艮",
        "巽",
        "坤",
        "乾"
      ],
      "same": true,
      "intersectionNext": 0,
      "example": [
        {
          "hour": "艮",
          "mapped": [
            "坤",
            "乾",
            "艮",
            "巽"
          ]
        },
        {
          "hour": "巽",
          "mapped": [
            "乾",
            "艮",
            "巽",
            "坤"
          ]
        },
        {
          "hour": "坤",
          "mapped": [
            "艮",
            "巽",
            "坤",
            "乾"
          ]
        },
        {
          "hour": "乾",
          "mapped": [
            "巽",
            "坤",
            "乾",
            "艮"
          ]
        }
      ]
    },
    {
      "month": 6,
      "build": "未",
      "general": "午",
      "hours": [
        "癸",
        "乙",
        "丁",
        "辛"
      ],
      "same": true,
      "intersectionNext": 0,
      "example": [
        {
          "hour": "癸",
          "mapped": [
            "坤",
            "乾",
            "艮",
            "巽"
          ]
        },
        {
          "hour": "乙",
          "mapped": [
            "乾",
            "艮",
            "巽",
            "坤"
          ]
        },
        {
          "hour": "丁",
          "mapped": [
            "艮",
            "巽",
            "坤",
            "乾"
          ]
        },
        {
          "hour": "辛",
          "mapped": [
            "巽",
            "坤",
            "乾",
            "艮"
          ]
        }
      ]
    },
    {
      "month": 7,
      "build": "申",
      "general": "巳",
      "hours": [
        "甲",
        "丙",
        "庚",
        "壬"
      ],
      "same": true,
      "intersectionNext": 0,
      "example": [
        {
          "hour": "甲",
          "mapped": [
            "乾",
            "艮",
            "巽",
            "坤"
          ]
        },
        {
          "hour": "丙",
          "mapped": [
            "艮",
            "巽",
            "坤",
            "乾"
          ]
        },
        {
          "hour": "庚",
          "mapped": [
            "巽",
            "坤",
            "乾",
            "艮"
          ]
        },
        {
          "hour": "壬",
          "mapped": [
            "坤",
            "乾",
            "艮",
            "巽"
          ]
        }
      ]
    },
    {
      "month": 8,
      "build": "酉",
      "general": "辰",
      "hours": [
        "艮",
        "巽",
        "坤",
        "乾"
      ],
      "same": true,
      "intersectionNext": 0,
      "example": [
        {
          "hour": "艮",
          "mapped": [
            "乾",
            "艮",
            "巽",
            "坤"
          ]
        },
        {
          "hour": "巽",
          "mapped": [
            "艮",
            "巽",
            "坤",
            "乾"
          ]
        },
        {
          "hour": "坤",
          "mapped": [
            "巽",
            "坤",
            "乾",
            "艮"
          ]
        },
        {
          "hour": "乾",
          "mapped": [
            "坤",
            "乾",
            "艮",
            "巽"
          ]
        }
      ]
    },
    {
      "month": 9,
      "build": "戌",
      "general": "卯",
      "hours": [
        "癸",
        "乙",
        "丁",
        "辛"
      ],
      "same": true,
      "intersectionNext": 0,
      "example": [
        {
          "hour": "癸",
          "mapped": [
            "乾",
            "艮",
            "巽",
            "坤"
          ]
        },
        {
          "hour": "乙",
          "mapped": [
            "艮",
            "巽",
            "坤",
            "乾"
          ]
        },
        {
          "hour": "丁",
          "mapped": [
            "巽",
            "坤",
            "乾",
            "艮"
          ]
        },
        {
          "hour": "辛",
          "mapped": [
            "坤",
            "乾",
            "艮",
            "巽"
          ]
        }
      ]
    },
    {
      "month": 10,
      "build": "亥",
      "general": "寅",
      "hours": [
        "甲",
        "丙",
        "庚",
        "壬"
      ],
      "same": true,
      "intersectionNext": 0,
      "example": [
        {
          "hour": "甲",
          "mapped": [
            "艮",
            "巽",
            "坤",
            "乾"
          ]
        },
        {
          "hour": "丙",
          "mapped": [
            "巽",
            "坤",
            "乾",
            "艮"
          ]
        },
        {
          "hour": "庚",
          "mapped": [
            "坤",
            "乾",
            "艮",
            "巽"
          ]
        },
        {
          "hour": "壬",
          "mapped": [
            "乾",
            "艮",
            "巽",
            "坤"
          ]
        }
      ]
    },
    {
      "month": 11,
      "build": "子",
      "general": "丑",
      "hours": [
        "艮",
        "巽",
        "坤",
        "乾"
      ],
      "same": true,
      "intersectionNext": 0,
      "example": [
        {
          "hour": "艮",
          "mapped": [
            "艮",
            "巽",
            "坤",
            "乾"
          ]
        },
        {
          "hour": "巽",
          "mapped": [
            "巽",
            "坤",
            "乾",
            "艮"
          ]
        },
        {
          "hour": "坤",
          "mapped": [
            "坤",
            "乾",
            "艮",
            "巽"
          ]
        },
        {
          "hour": "乾",
          "mapped": [
            "乾",
            "艮",
            "巽",
            "坤"
          ]
        }
      ]
    },
    {
      "month": 12,
      "build": "丑",
      "general": "子",
      "hours": [
        "癸",
        "乙",
        "丁",
        "辛"
      ],
      "same": true,
      "intersectionNext": 0,
      "example": [
        {
          "hour": "癸",
          "mapped": [
            "艮",
            "巽",
            "坤",
            "乾"
          ]
        },
        {
          "hour": "乙",
          "mapped": [
            "巽",
            "坤",
            "乾",
            "艮"
          ]
        },
        {
          "hour": "丁",
          "mapped": [
            "坤",
            "乾",
            "艮",
            "巽"
          ]
        },
        {
          "hour": "辛",
          "mapped": [
            "乾",
            "艮",
            "巽",
            "坤"
          ]
        }
      ]
    }
  ],
  "counts": {
    "n": 288,
    "valid": 48,
    "modRuleMatches": 288,
    "oldFormula": 12,
    "distinctGroups": 3,
    "adjacentDisjoint": 12
  },
  "timing": {
    "A": [
      -1,
      2,
      4,
      5,
      4,
      2,
      3,
      7,
      9,
      7,
      4,
      -1
    ],
    "W": [
      2,
      3,
      5,
      5,
      6,
      3,
      7,
      8,
      10,
      8,
      4,
      1
    ],
    "Z": [
      -1,
      2,
      5,
      5,
      4,
      3,
      3,
      7,
      9,
      7,
      4,
      1
    ],
    "C": [
      null,
      2,
      5,
      5,
      4,
      3,
      4,
      7,
      8,
      8,
      3,
      1
    ],
    "half": 15.218484042553191,
    "oldVsA": {
      "days": 227.62180851063832,
      "fraction": 0.6232054385152435
    },
    "oldVsW": {
      "days": 244.62180851063835,
      "fraction": 0.6697497152876688
    },
    "oldVsZ": {
      "days": 231.62180851063832,
      "fraction": 0.6341570330499318
    },
    "Aw": {
      "n": 12,
      "same": 2,
      "meanAbs": 1.4166666666666667,
      "maxAbs": 4,
      "absSum": 17
    },
    "Az": {
      "n": 12,
      "same": 9,
      "meanAbs": 0.3333333333333333,
      "maxAbs": 2,
      "absSum": 4
    },
    "Ac": {
      "n": 11,
      "same": 4,
      "meanAbs": 0.7272727272727273,
      "maxAbs": 2,
      "absSum": 8
    },
    "annualProxyAvW": 0.046544276772425286,
    "offsets": [
      {
        "q": "雨水",
        "A": -1,
        "W": 2,
        "Z": -1,
        "C": null,
        "group": [
          "甲",
          "丙",
          "庚",
          "壬"
        ]
      },
      {
        "q": "春分",
        "A": 2,
        "W": 3,
        "Z": 2,
        "C": 2,
        "group": [
          "艮",
          "巽",
          "坤",
          "乾"
        ]
      },
      {
        "q": "谷雨",
        "A": 4,
        "W": 5,
        "Z": 5,
        "C": 5,
        "group": [
          "癸",
          "乙",
          "丁",
          "辛"
        ]
      },
      {
        "q": "小满",
        "A": 5,
        "W": 5,
        "Z": 5,
        "C": 5,
        "group": [
          "甲",
          "丙",
          "庚",
          "壬"
        ]
      },
      {
        "q": "夏至",
        "A": 4,
        "W": 6,
        "Z": 4,
        "C": 4,
        "group": [
          "艮",
          "巽",
          "坤",
          "乾"
        ]
      },
      {
        "q": "大暑",
        "A": 2,
        "W": 3,
        "Z": 3,
        "C": 3,
        "group": [
          "癸",
          "乙",
          "丁",
          "辛"
        ]
      },
      {
        "q": "处暑",
        "A": 3,
        "W": 7,
        "Z": 3,
        "C": 4,
        "group": [
          "甲",
          "丙",
          "庚",
          "壬"
        ]
      },
      {
        "q": "秋分",
        "A": 7,
        "W": 8,
        "Z": 7,
        "C": 7,
        "group": [
          "艮",
          "巽",
          "坤",
          "乾"
        ]
      },
      {
        "q": "霜降",
        "A": 9,
        "W": 10,
        "Z": 9,
        "C": 8,
        "group": [
          "癸",
          "乙",
          "丁",
          "辛"
        ]
      },
      {
        "q": "小雪",
        "A": 7,
        "W": 8,
        "Z": 7,
        "C": 8,
        "group": [
          "甲",
          "丙",
          "庚",
          "壬"
        ]
      },
      {
        "q": "冬至",
        "A": 4,
        "W": 4,
        "Z": 4,
        "C": 3,
        "group": [
          "艮",
          "巽",
          "坤",
          "乾"
        ]
      },
      {
        "q": "大寒",
        "A": -1,
        "W": 1,
        "Z": 1,
        "C": 1,
        "group": [
          "癸",
          "乙",
          "丁",
          "辛"
        ]
      }
    ]
  }
}
```
## 状态
E4不升格/E5 OPEN；D→H独立早期实物未新增，原影、古历十二次宿界重建、真实太阳入次复算、1182残片及旧缺口保留。根状态/research-log此前读空未覆盖，状态日志增量合并；CLI/CI/P1–P8 NOT_RUN，main/master冻结。