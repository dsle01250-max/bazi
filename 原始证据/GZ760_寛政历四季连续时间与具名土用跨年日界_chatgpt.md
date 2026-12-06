# GZ760_寛政历四季连续时间与具名土用跨年日界
作者：ChatGPT｜2026-12-06｜MAGIC_72_18_MAINLINE / CROSS_LAYER_TRANSFORM / DIRECT_RESEARCH_EXECUTED / CONDITIONAL_E1_E2
前驱 23025168fa883a90643b3b52e4220708fe7202a8 CI47652289860 success。定向查主接续文政五年/1822/長沢/榊原/J1003267/天保六年/天保７年/202207article_2/辰四刻，未见相关旧算；复用GZ754 1a5fc39f0c9df011be1212d7ca0ab644ecfc6384、GZ759 d3f6bc8a839f1b4b8364f66e5cdf88739bf68c23。旧GZ694/712、文政9–11 NDL资料不重跑。
## 证据
- 国立天文台消長法 L12–17 https://eco.mtk.nao.ac.jp/koyomi/wiki/BEC3C4B9CBA1.html ：寛政平均岁周公式365.241622615342+0.00000043537*(西历年-133)，十年平均块；本轮用指定年值近似，不声称已恢复原十年常数表。杂节L26–48 https://eco.mtk.nao.ac.jp/koyomi/wiki/B5A8C0E12FBBA8C0E1A4C8A4CFA1A9.html 明确360名义日、四季末18、没日、天保定气节气加岁周/30、明治二年改真黄经。原年1838 NAOJ9361页面仅JS https://library.nao.ac.jp/kichou/archive/9361/kmview.html；东东北大学狩野文库 https://touda.tohoku.ac.jp/collection/database/library/10010000023313 L55–59含天保9，123图，manifest已定位未读；宫城县目录58922两本天保9未取原影；未冒原历页。
- 1822四季节气/土用/下节电子转录 https://9rakugo-fan.seesaa.net/article/202207article_2.html L47–71、120–125；原文列春二月大16申7→28戌8→三月17寅1，夏五月小20子5→六月3寅6→21巳7，秋八月大23辰2→九月5午3→23酉4，冬十一月大25申初→十二月7戌1→26丑2。刻制100刻/日，12辰/日；二手转录非原历书，文章本身亦已推测岁周/30，不能称独立发现或原生确认。NDL参考答复 https://crd.ndl.go.jp/reference/entry/index.php?id=1000098750&page=ref_view L87–95 为1997现代万年历抽查文政9–11，第13或14日，非古历原页。
- 1835-07-20 天保6六月25癸丑《榊原藩日记（江戸）》新收日本地震史料4 p712，未校订电子L33–41 https://materials.utkozisin.org/articles/detail?id=J1003267 ：“廿五日癸丑曇辰四刻土用入”。《長沢村災異記》补遗831 L33–41 https://materials.utkozisin.org/articles/detail?id=J2204848 记廿五日入；《雫石歳代日記》p710 L37有五月（ママ）异文，排除作精确月锚。塩釜市史p710同日及土用明语境，仅检索，未得结束具名日。
- 1836-07-19 天保7六月6午，鹿儿岛县黎明馆刊印翻刻p385，PDF零基51实际截图，确认六月六日标题与“今日八ツ後より土用入候由ニ而、馬乗は今朝迄ニ而候事”同条；电子抽取标题错序，已由图裁。https://www.pref.kagoshima.jp/ab23/reimeikan/siroyu/documents/6756_20221202154232-1.pdf 。现代历日对照 https://reki.gozaaru.com/seireki/1836/7/14 。非日记原件，八ツ后属日用时法，未强换精确时刻，不与江户定时刻混用。1838复用GZ759，未重复原证。福井市史PDF零基59/60截图失败，电子L1416与1418段顺序错置，未纳入样本。
## 实算
{
  "scope": "1822 secondary transcription, not original calendar. 1835 uncorrected electronic diary, 1836 printed transcription screenshot, 1838 frozen date. Fixed-Y model uses NAOJ approximate age formula and two conditional hour origins; not full Kansei reconstruction or historical time-zone conversion. 1836 八ツ後 is not scored as precise hour.",
  "checks": [
    "four source intervals have 12 civil-day start offset",
    "all entry offsets equal 12+2/12+1/100",
    "continuous scaled model fits within one 0.01-day mark",
    "unscaled nominal 12 and 18 fail all four continuous offsets",
    "civil total differs from continuous and nominal",
    "day pillar and 1838 anchor agree with frozen outputs",
    "1835 conditional time anchor predicts both later civil dates",
    "360 and 365 fail 1838 while 365.25 survives"
  ],
  "year1822": 365.242357955272,
  "year1835": 365.242363615082,
  "rows": [
    {
      "season": "春",
      "source": [
        16,
        28,
        17,
        30,
        [
          8,
          7
        ],
        [
          10,
          8
        ],
        [
          2,
          1
        ]
      ],
      "startDelta": 12,
      "endDelta": 19,
      "before": 12.176666666666668,
      "soil": 18.263333333333332,
      "month": 30.439999999999998,
      "errorBeforeMinutes": 2.766818146945127,
      "errorSoilMinutes": 1.7502272204160363,
      "errorMonthMinutes": 4.517045367358605
    },
    {
      "season": "夏",
      "source": [
        20,
        3,
        21,
        29,
        [
          0,
          5
        ],
        [
          2,
          6
        ],
        [
          5,
          7
        ]
      ],
      "startDelta": 12,
      "endDelta": 18,
      "before": 12.176666666666666,
      "soil": 18.26,
      "month": 30.436666666666667,
      "errorBeforeMinutes": 2.766818146942569,
      "errorSoilMinutes": -3.049772779579598,
      "errorMonthMinutes": -0.28295463263702914
    },
    {
      "season": "秋",
      "source": [
        23,
        5,
        23,
        30,
        [
          4,
          2
        ],
        [
          6,
          3
        ],
        [
          9,
          4
        ]
      ],
      "startDelta": 12,
      "endDelta": 18,
      "before": 12.176666666666666,
      "soil": 18.259999999999998,
      "month": 30.436666666666664,
      "errorBeforeMinutes": 2.766818146942569,
      "errorSoilMinutes": -3.049772779584714,
      "errorMonthMinutes": -0.28295463264214504
    },
    {
      "season": "冬",
      "source": [
        25,
        7,
        26,
        30,
        [
          8,
          0
        ],
        [
          10,
          1
        ],
        [
          1,
          2
        ]
      ],
      "startDelta": 12,
      "endDelta": 19,
      "before": 12.176666666666668,
      "soil": 18.259999999999998,
      "month": 30.436666666666667,
      "errorBeforeMinutes": 2.766818146945127,
      "errorSoilMinutes": -3.049772779584714,
      "errorMonthMinutes": -0.28295463263702914
    }
  ],
  "totals": {
    "civil": 74,
    "continuous": 73.04333333333332,
    "scaled": 73.0484715910544,
    "nominal": 72
  },
  "dated": [
    {
      "date": "1835-07-20",
      "pillar": "癸丑",
      "time": "辰四刻",
      "jdn": 2391480,
      "addr": 49,
      "derived": "癸丑",
      "n": 9,
      "element": "木",
      "dayOffset": 0,
      "modelOffset": 0.33166666666666667,
      "modelCivilOffset": 0,
      "modelHour": 7.959999999999997,
      "alternateModelHour": 8.959999999999999,
      "alternateCivilOffset": 0
    },
    {
      "date": "1836-07-19",
      "pillar": "戊午",
      "time": "八ツ後",
      "jdn": 2391845,
      "addr": 54,
      "derived": "戊午",
      "n": 3,
      "element": "火",
      "dayOffset": 365,
      "modelOffset": 365.57403028174866,
      "modelCivilOffset": 365,
      "modelHour": 13.776726761967893,
      "alternateModelHour": 14.776726761968348,
      "alternateCivilOffset": 365
    },
    {
      "date": "1838-07-20",
      "pillar": "己巳",
      "time": "date only",
      "jdn": 2392576,
      "addr": 5,
      "derived": "己巳",
      "n": 9,
      "element": "木",
      "dayOffset": 1096,
      "modelOffset": 1096.0587575119127,
      "modelCivilOffset": 1096,
      "modelHour": 1.4101802859058807,
      "alternateModelHour": 2.4101802859076997,
      "alternateCivilOffset": 1096
    }
  ],
  "rivals": [
    {
      "Y": 360,
      "days": [
        0,
        360,
        1080
      ],
      "match": 1
    },
    {
      "Y": 365,
      "days": [
        0,
        365,
        1095
      ],
      "match": 2
    },
    {
      "Y": 365.25,
      "days": [
        0,
        365,
        1096
      ],
      "match": 3
    },
    {
      "Y": 365.242363615082,
      "days": [
        0,
        365,
        1096
      ],
      "match": 3
    }
  ]
}
四季1822前节→土用均12+2/12+1/100=12.1766667日，土用→立节春18.263333、夏秋冬18.26日；四季整数日标签19/18/18/19=74，连续和73.043333日，岁周/5约73.04847日，名义72不能直接当物理日。二手转录上年尺度预测差均低于一刻14.4min；无独立原历页，不能升级历史原术。1835辰四刻条件按辰初07:00+4刻，另测辰初08:00；岁周模型预测1836/1838民日均对，两小时原点均可，1836八ツ后不作精确钟时判据；365.25同样全合，不能识别消長微差。360/365固定岁长失败；这仅为两留出日期对年尺度的条件反证，不含地域经度或日界时差。纳音非季土已旧证，不重复相位负控。
未独立Node/共享CLI、全库语义查重、原寛政历页/原时法及土用明日未得，E3/E4/E5不升，中央九筹→时间仍BLOCKED，不改引擎/runs，main/master冻结。
