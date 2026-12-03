# GZ583 开宝七年双史朔日约束与外部校勘识别
2026-12-04｜ChatGPT-Web｜SOURCE_REVIEW_ONLY / static diagnostic
## 前驱与审核
6cec826b09497ca36831fb9d5601b0c2bd84fb5d，CI47219423798 completed/success/job144657420620。实际完整CI清单12860跟踪路径、899候选892blob，897同path/blob、1新增1变化0移除、context unresolved0；主接续0ade5585161d8c8fe7c298dc53c9f0c895338efd RELATED，原证a075c9585b9783a65e79f20675d100b0bc655786 REUSE。preflightHash 323c8605674a2d784a1beb3c96f8779f529e7a8f4262ec76c519deff143852c4，context fullSha256 a993c92018c305e15636c5fa421974edfb8181839083141f42bbfa3f9541d321（CI刊值未独立重算）。固定899/899非新提交生产许可，未完成新请求级全文查重。
## 来源
中科院科学史所出版目录 https://www.ihns.ac.cn/yjcg/xszz/zzcb/index_8.html 确认王应伟《中国古历通解》辽宁教育出版社1998年12月，书510–531未得。外部 https://lhttjdr.github.io/calendar/docs/calendar/historical L280,300；https://lhttjdr.github.io/calendar/docs/calendar/compendium L715：纯按术66/68、245/247；史载例外后67/68、246/247。974五月作者报17.85时及同季矛盾，不等于实测。外部CSV媒体URL https://media.githubusercontent.com/media/lhttjdr/calendar/9ea4f82dd53b64169e59e68ae043428b290e21d6/data/calendar/song_early_check.csv 本次web访问失败，前驱已知LFS指针。未重新计算作者历日统计。
宋史3 https://zh.wikisource.org/zh-hans/宋史/卷003 L190/196；长编15 https://www.shidianguji.com/book/SK0753/chapter/1kfesr8ioly5h L38/64。974二月庚辰朔、五月戊申朔、八月丙子朔（长编），五月同一李莹事件可能同源，不计独立双观测。宋史3 L207记后段闰月、长编L88明闰十月；中段无闰及每月29/30为明确约束，干支序0甲子=[16,44,12]，两个三月跨度同余28模60，只能88天。六个月各三月有一大二小，64枚举9解，不推出唯一月序；尚未查本项目是否已有八月朔用例，不能称独立留出或历史新发现。
宋69 https://zh.wikisource.org/zh-hans/宋史/卷069 L149–176；集成19 https://www.shidianguji.com/book/GJTS03/chapter/1lpslir30v3m1 L649,704–708 仍作288，积1853/3574识读异常，非校订278的直接依据。旧前驱已知外部278校；本轮明确识别条件：固定先3/4/5积1852/2574/3135，差722/561，补数要求278/439；仅固定首末，允许第4率429同时内锚2564，端点同样闭合（该组合为本次新代数负控），不能直接裁定278历史原字。
## 974进朔门槛条件
冻结外部报值17.85h（非实测、可能四舍五入）及外部二分晨分2350，D=10002；B限=18−12|C−2350|/D；D限=18−24(C−2350)/D。按达到限即进，若不进须t<限，B严格区间2224.975<C<2475.025，D C<2412.5125。未计算当月晨分或定朔，不将阈值诊断说成历日复算。实际V8静态完整输出：
```json
{
  "bounds": {
    "B": {
      "lo": 2224.9750000000013,
      "hi": 2475.0249999999987
    },
    "D": {
      "hi": 2412.5124999999994
    },
    "t": 17.85,
    "marginMinutes": 8.999999999999915
  },
  "seqs": [
    [
      30,
      29,
      29,
      30,
      29,
      29
    ],
    [
      29,
      30,
      29,
      30,
      29,
      29
    ],
    [
      29,
      29,
      30,
      30,
      29,
      29
    ],
    [
      30,
      29,
      29,
      29,
      30,
      29
    ],
    [
      29,
      30,
      29,
      29,
      30,
      29
    ],
    [
      29,
      29,
      30,
      29,
      30,
      29
    ],
    [
      30,
      29,
      29,
      29,
      29,
      30
    ],
    [
      29,
      30,
      29,
      29,
      29,
      30
    ],
    [
      29,
      29,
      30,
      29,
      29,
      30
    ]
  ],
  "blocks": {
    "rawThird": 722,
    "rawFourth": 561,
    "rawBlock": 1283,
    "modelRaw": 1273,
    "modelExternal": 1283,
    "singleRate3": 278,
    "singleRate4": 429
  },
  "gz": [
    16,
    44,
    12
  ],
  "gzdiff": [
    28,
    28
  ]
}
```
下一先检索既有974/长编8月研究资产，避免重复；取王书原页及版本校勘，按真实晨分与原定朔地址区分进朔阈值，保留例外不得训练后充验证。未启动新生产run、不转GZ584，E4无新增/E5 OPEN，L477/508/510与纪元28缺尾OPEN，旧28算子51签名226现代行不动，根状态日志与main/master冻结。
