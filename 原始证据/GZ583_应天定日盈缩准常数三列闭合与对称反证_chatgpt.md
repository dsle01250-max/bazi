# GZ583 应天定日盈缩准常数三列闭合与对称反证
2026-12-04｜ChatGPT-Web｜SOURCE_REVIEW_ONLY / exact integer static table diagnostic
## 前驱审计
0a4c3fc0f4ce4fbc70d1febc0bb305fad13a8ebb，CI47217735564 completed/success/job144651579744。实际回读前后完整CI日志清单，12857跟踪路径、896候选889blob、895同path/blob、1变化0新增0移除，context unresolved0；主接续f523a8b54c9f25fa6184c6af0974d1bb1838278d RELATED。preflightHash 6c5e8c12563fde9092a39f3f06bb13ba799b10a563339888a13a70d1b8b84eb8，context fullSha256 4d8b7897fc51fc98ea71addb8da037eb7bf8f9e95962900b9ff98978cf8e8199（CI刊值未独立重算）。额外读旧关键词未命中原证d40c1d462c852de73a66abfa5326d23c51280943 REUSE，不重跑百补数与月离试验。固定896/896非本次提交后运行许可，未完成新请求级全库精确查重。
## 来源与假设
实读宋史68 https://zh.wikisource.org/zh-hans/宋史/卷068 L269–294、326–327；四库同卷 https://zh.wikisource.org/zh-hans/宋史_(四庫全書本)/卷068 电子术文；识典宋史 https://www.shidianguji.com/book/LS0020/chapter/LS0020_137 搜索转录，亦见中华文库。非独立原刻目校，未证原字。原术区分气中率、合差、初末率、日差、累计与次气反向锚。以L为定日区段、A为盈缩准累计、B为常数累计提出竞争约束；时间按24秒/分、10002分/日，半=12、太=18、空与省略秒=0为暂定读法。尤其A大暑「六百二十九九」暂取620分9秒，B秋分刊51秒按字面不擅改，A霜降221日、A小寒19日、B白露258日、B寒露204日、B谷雨6668分等保留，B小暑太取18秒、B寒露半取12秒。识典小寒常数三十四千三百七十一、立春六十八千七百四十二半的黏连写法不当独立校字；A/B并非全经原刻核定。
## 新证据
以整数刻度T(d,f,s)=24*(d*10002+f)+s，Q=B1，24Q=岁365日2445分严格成立；逐行A与sum(L)及B与iQ有大量疑点（同表相关约束非独立观测）。刊定日sum(L)比岁多28581刻度=0.11906368726254749日。镜像j=25−i仅为候选；15大暑刊8136分15秒，10立夏6947分15秒。只替15以10，残45刻度=16.19676065秒；替15/18/19残1044刻度=375.76485秒；全后半镜像残2160刻度=777.44451秒。因此强制全表镜像不是解决。若冻结其他23段而要求年闭合，15需6945.75分（6945分18秒）；A15−A14（按上述A暂读）要求6938分15秒；镜像6947分15秒，三者不一致，均不改刊值。单处近消不证明只有一处讹误。实际整数静态输出下列；误差秒为现代等比例换算非历史时刻误差。百补数仍待定日输入校核，下一追原刻/校本及气中率生成，避免以修表拟合冒史法。
```json
{
  "D": 10002,
  "den": 240048,
  "lRaw": [
    [
      14,
      5045,
      15
    ],
    [
      14,
      6236,
      15
    ],
    [
      14,
      7425,
      15
    ],
    [
      14,
      8616,
      15
    ],
    [
      15,
      42,
      15
    ],
    [
      15,
      1470,
      15
    ],
    [
      15,
      2899,
      15
    ],
    [
      15,
      4328,
      15
    ],
    [
      15,
      5757,
      15
    ],
    [
      15,
      6947,
      15
    ],
    [
      15,
      8136,
      15
    ],
    [
      15,
      9372,
      15
    ],
    [
      15,
      9327,
      15
    ],
    [
      15,
      8136,
      15
    ],
    [
      15,
      8136,
      15
    ],
    [
      15,
      5756,
      15
    ],
    [
      15,
      4328,
      15
    ],
    [
      15,
      4328,
      15
    ],
    [
      15,
      0,
      0
    ],
    [
      15,
      42,
      15
    ],
    [
      14,
      8616,
      3
    ],
    [
      14,
      7425,
      15
    ],
    [
      14,
      6236,
      15
    ],
    [
      14,
      5045,
      15
    ]
  ],
  "aRaw": [
    [
      14,
      5045,
      15
    ],
    [
      19,
      1286,
      0
    ],
    [
      43,
      8705,
      21
    ],
    [
      58,
      7320,
      12
    ],
    [
      73,
      7363,
      0
    ],
    [
      88,
      8834,
      18
    ],
    [
      104,
      1333,
      9
    ],
    [
      119,
      6061,
      0
    ],
    [
      135,
      1815,
      15
    ],
    [
      150,
      8765,
      6
    ],
    [
      166,
      8897,
      21
    ],
    [
      182,
      6223,
      12
    ],
    [
      198,
      5549,
      3
    ],
    [
      214,
      3683,
      18
    ],
    [
      230,
      620,
      9
    ],
    [
      245,
      6386,
      0
    ],
    [
      261,
      712,
      15
    ],
    [
      276,
      3612,
      6
    ],
    [
      291,
      5083,
      21
    ],
    [
      306,
      5126,
      12
    ],
    [
      221,
      3441,
      3
    ],
    [
      336,
      1664,
      16
    ],
    [
      350,
      7419,
      0
    ],
    [
      365,
      2445,
      0
    ]
  ],
  "bRaw": [
    [
      15,
      2185,
      15
    ],
    [
      30,
      4371,
      0
    ],
    [
      45,
      6556,
      21
    ],
    [
      60,
      8742,
      12
    ],
    [
      76,
      926,
      0
    ],
    [
      91,
      3111,
      18
    ],
    [
      106,
      5297,
      9
    ],
    [
      121,
      7483,
      0
    ],
    [
      136,
      6668,
      15
    ],
    [
      152,
      1852,
      6
    ],
    [
      167,
      4031,
      20
    ],
    [
      182,
      6233,
      12
    ],
    [
      197,
      8409,
      3
    ],
    [
      213,
      592,
      18
    ],
    [
      228,
      2778,
      9
    ],
    [
      243,
      4964,
      0
    ],
    [
      258,
      7249,
      15
    ],
    [
      258,
      7149,
      15
    ],
    [
      289,
      7518,
      51
    ],
    [
      204,
      3704,
      12
    ],
    [
      319,
      5890,
      3
    ],
    [
      334,
      8075,
      18
    ],
    [
      350,
      399,
      15
    ],
    [
      365,
      2445,
      0
    ]
  ],
  "Q": 15.218518796240751,
  "annualSum": 365.3635147970406,
  "annualExpected": 365.244451109778,
  "annualResidualTicks": 28581,
  "annualResidualDays": 0.11906368726254749,
  "meanAnnualResidualTicks": 0,
  "rows": [
    {
      "i": 1,
      "interval": 14.504461607678465,
      "acc": 14.504461607678465,
      "accResidualTicks": 0,
      "localResidualTicks": 0,
      "meanResidualTicks": 0
    },
    {
      "i": 2,
      "interval": 14.623537792441512,
      "acc": 29.127999400119975,
      "accResidualTicks": 2400342,
      "localResidualTicks": 2400342,
      "meanResidualTicks": 6
    },
    {
      "i": 3,
      "interval": 14.74241401719656,
      "acc": 43.870413417316534,
      "accResidualTicks": 0,
      "localResidualTicks": -2400342,
      "meanResidualTicks": 0
    },
    {
      "i": 4,
      "interval": 14.861490201959608,
      "acc": 58.731903619276146,
      "accResidualTicks": 0,
      "localResidualTicks": 0,
      "meanResidualTicks": 0
    },
    {
      "i": 5,
      "interval": 15.004261647670466,
      "acc": 73.73616526694661,
      "accResidualTicks": 3,
      "localResidualTicks": 3,
      "meanResidualTicks": 3
    },
    {
      "i": 6,
      "interval": 15.147033093381324,
      "acc": 88.88319836032794,
      "accResidualTicks": -24,
      "localResidualTicks": -27,
      "meanResidualTicks": 0
    },
    {
      "i": 7,
      "interval": 15.289904519096181,
      "acc": 104.17310287942412,
      "accResidualTicks": 9552,
      "localResidualTicks": 9576,
      "meanResidualTicks": 0
    },
    {
      "i": 8,
      "interval": 15.432775944811038,
      "acc": 119.60587882423515,
      "accResidualTicks": -24,
      "localResidualTicks": -9576,
      "meanResidualTicks": 0
    },
    {
      "i": 9,
      "interval": 15.575647370525894,
      "acc": 135.18152619476103,
      "accResidualTicks": 0,
      "localResidualTicks": 24,
      "meanResidualTicks": 72000
    },
    {
      "i": 10,
      "interval": 15.694623575284943,
      "acc": 150.876149770046,
      "accResidualTicks": -48,
      "localResidualTicks": -48,
      "meanResidualTicks": 0
    },
    {
      "i": 11,
      "interval": 15.813499800039992,
      "acc": 166.68964957008598,
      "accResidualTicks": -48000,
      "localResidualTicks": -47952,
      "meanResidualTicks": 145
    },
    {
      "i": 12,
      "interval": 15.937075084983004,
      "acc": 182.62672465506898,
      "accResidualTicks": 1080,
      "localResidualTicks": 49080,
      "meanResidualTicks": -240
    },
    {
      "i": 13,
      "interval": 15.932575984803039,
      "acc": 198.55930063987202,
      "accResidualTicks": 1080,
      "localResidualTicks": 0,
      "meanResidualTicks": 0
    },
    {
      "i": 14,
      "interval": 15.813499800039992,
      "acc": 214.37280043991203,
      "accResidualTicks": 1080,
      "localResidualTicks": 0,
      "meanResidualTicks": 0
    },
    {
      "i": 15,
      "interval": 15.813499800039992,
      "acc": 230.186300239952,
      "accResidualTicks": 29832,
      "localResidualTicks": 28752,
      "meanResidualTicks": 0
    },
    {
      "i": 16,
      "interval": 15.575547390521896,
      "acc": 245.7618476304739,
      "accResidualTicks": 29616,
      "localResidualTicks": -216,
      "meanResidualTicks": 0
    },
    {
      "i": 17,
      "interval": 15.432775944811038,
      "acc": 261.19462357528494,
      "accResidualTicks": 29616,
      "localResidualTicks": 0,
      "meanResidualTicks": -2400
    },
    {
      "i": 18,
      "interval": 15.432775944811038,
      "acc": 276.627399520096,
      "accResidualTicks": 63912,
      "localResidualTicks": 34296,
      "meanResidualTicks": 3653175
    },
    {
      "i": 19,
      "interval": 15,
      "acc": 291.627399520096,
      "accResidualTicks": 28593,
      "localResidualTicks": -35319,
      "meanResidualTicks": -144030
    },
    {
      "i": 20,
      "interval": 15.004261647670466,
      "acc": 306.6316611677664,
      "accResidualTicks": 28593,
      "localResidualTicks": 0,
      "meanResidualTicks": 24004800
    },
    {
      "i": 21,
      "interval": 14.861440211957609,
      "acc": 321.49310137972407,
      "accResidualTicks": 24040581,
      "localResidualTicks": 24011988,
      "meanResidualTicks": 0
    },
    {
      "i": 22,
      "interval": 14.74241401719656,
      "acc": 336.2355153969206,
      "accResidualTicks": 16583,
      "localResidualTicks": -24023998,
      "meanResidualTicks": 0
    },
    {
      "i": 23,
      "interval": 14.623537792441512,
      "acc": 350.8590531893621,
      "accResidualTicks": 28158,
      "localResidualTicks": 11575,
      "meanResidualTicks": -3366
    },
    {
      "i": 24,
      "interval": 14.504461607678465,
      "acc": 365.3635147970406,
      "accResidualTicks": 28581,
      "localResidualTicks": 423,
      "meanResidualTicks": 0
    }
  ],
  "candidates": [
    {
      "indices": [],
      "residualTicks": 28581,
      "residualSeconds": 10287.102579484103
    },
    {
      "indices": [
        15
      ],
      "residualTicks": 45,
      "residualSeconds": 16.196760647870427
    },
    {
      "indices": [
        15,
        18,
        19
      ],
      "residualTicks": 1044,
      "residualSeconds": 375.7648470305939
    },
    {
      "indices": [
        13,
        15,
        16,
        18,
        19,
        21
      ],
      "residualTicks": 2160,
      "residualSeconds": 777.4445110977804
    }
  ],
  "annualSingle15Target": {
    "day": 15,
    "frac": 6945.75
  },
  "local15Target": {
    "day": 15,
    "frac": 6938.625
  },
  "mirror15": 15.694623575284943
}
```
不启动生产run，不转GZ584，L477/508/510与纪元28缺尾OPEN，E4无新增/E5 OPEN，旧28算子51签名226现代行不动，根状态日志与main/master冻结。
