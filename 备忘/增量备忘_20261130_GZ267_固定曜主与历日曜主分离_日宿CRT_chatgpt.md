# GZ267 固定曜主与历日曜主分离
作者：ChatGPT-Web｜2026-11-30

[ChatGPT-Web GZ267] 2026-11-30｜前驱fe3ba2a84d6382d2773f8fb7cddc28a6c85317e8。实查Mak 2013 SCIAMVS14 pp59–148 HTML校勘版L233–238/258–265/350–359（第79章11–12/18–19/52–55）及另文DOI10.18732/H2RP4T。YJ52–53历年季首曜日/太阴日减亏日与54固定日序+3年/月并存，解释关系未锁；165年60272民日余2 vs 165×3余5，不可同锚逐年恒等，旧误读60265余2亦不救。V8等距floor代理（非原生置闰）165年365×118/366×47、固定相位26/165（最佳任意平移26）；1980太阳月30×1108/31×872、固定+3步872；2041朔望月29×958/30×1083、固定+3步0。清协纪辨方书二十八宿配日L6明确420日与七曜宿的非天文性质，CRT 420对(干支60,日曜7)唯一恢复28日宿相（共同固定零锚，不是实月宿）；三元组仍420。唐宿曜经生曜与五月五日岁占、P3081七曜禄命（现代转录）、敦煌历日七曜受岁目录、五行精纪10三主/主本旧GZ263复核，不等价四主直接例；日本宿曜禄命勘文二手线索年支北斗、日曜及日干支并存，GZ268优先原件与旧账，勿重复。原写本/古绝对日界/七曜33年60见未闭，CLI/CI NOT_RUN，E4无新增/E5 OPEN，GZ208–230未全补账，main/master冻结。

## 判别器
统一日序日月火水木金土0..6。固定序列F(n)=3n mod7；历日L(n)=A(n) mod7。相同起始曜时若恒等，则每段民日数≡3 mod7。165年整周期余数差3 mod7，故即便未知内部年界也不恒等。独立任意常相位无法令所有步恒等。第54节是否实指理想时间、不同用法或传本层次，未证。条件代理A(n)=floor(n*60272/N)，N分别165/1980/2041，明确不冒充YJ原生历表；太阳月30/31、朔望月29/30。清代日宿CRT，h=日干支相位d mod4+4*((2*(w−d mod4)) mod7)，h mod28；因60和28公因4，日干支和曜联合420已经编码28日宿相。历史七元偏置未知，不可推实际星体躔宿。

实跑V8输出：
```json
{
  "T": 60272,
  "models": {
    "year": {
      "N": 165,
      "increments": {
        "365": 118,
        "366": 47
      },
      "phase": [
        26,
        23,
        23,
        25,
        21,
        26,
        21
      ],
      "matchFixedPhase0": 26,
      "bestFixedOffsetMatches": 26,
      "matchStep": 0,
      "endActual": 2,
      "endFixed": 5
    },
    "solarMonth": {
      "N": 1980,
      "increments": {
        "30": 1108,
        "31": 872
      },
      "phase": [
        285,
        280,
        285,
        281,
        284,
        282,
        283
      ],
      "matchFixedPhase0": 285,
      "bestFixedOffsetMatches": 285,
      "matchStep": 872,
      "endActual": 2,
      "endFixed": 4
    },
    "synodicMonth": {
      "N": 2041,
      "increments": {
        "29": 958,
        "30": 1083
      },
      "phase": [
        292,
        291,
        291,
        291,
        292,
        292,
        292
      ],
      "matchFixedPhase0": 292,
      "bestFixedOffsetMatches": 292,
      "matchStep": 0,
      "endActual": 2,
      "endFixed": 5
    }
  },
  "alternativePingreeTotal": 60265,
  "alternativeTotalWeekday": 2,
  "cycle60_28": 420,
  "day60weekday7": 420,
  "maxMansionAmbiguity": 1,
  "fixedYearSequence": [
    0,
    3,
    6,
    2,
    5,
    1,
    4
  ]
}
```
