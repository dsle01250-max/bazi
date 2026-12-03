# GZ583 外部古历复原补数实现与十五十六除法负控
2026-12-04｜ChatGPT-Web｜SOURCE_REVIEW_ONLY / static diagnostics
## 前驱
9305b78a0caddceb904b3e17ac6152c1524d5192，CI47218884295 success/job144655538544。实际回读前后完整CI清单12859跟踪路径、898候选891blob、896同path/blob、1新增1变化0移除，context unresolved0。原证86e5ca4d7bc6e8fc1958fe759cac796dbcac43db REUSE，主接续14b5792aee18e7902073d05da002f3cdf84e2ce0 RELATED。preflightHash cdc2f76b09cc8c5565f72f9b31bd763c8d216c02c9384c2148a90c53a2fe986d，context fullSha256 f47d7516e7bde3ee56972e660be3895f56d32399af76adc284e9d1184943facc（CI刊值未独立重算）。固定898/898非本次提交后生产许可；未完成请求级全库精确查重。
## 实际来源与分层
宋史68 https://zh.wikisource.org/zh-hans/宋史/卷068 L269–294、326–327；四库同卷 https://zh.wikisource.org/zh-hans/宋史_(四庫全書本)/卷068 ；识典 https://www.shidianguji.com/book/LS0020/chapter/LS0020_137 。原术百收后以15/16除定日差得气中率，属表输入后的计算；同正分子仅换15→16不能产生5→6。严格比6/5与16/15不等，反方向截尾可90..95，不能排除其他复合母表。首六取雨水起16为候选，未裁后字边界；不重做24段拟合。
新外部资料 https://lhttjdr.github.io/calendar/docs/calendar/compendium L715，公开仓库 https://github.com/lhttjdr/calendar ，实际GitHub读取固定9ea4f82dd53b64169e59e68ae043428b290e21d6。Python scripts/calendar_data/song_early_dingshuo.py blob95932644074b8f22f1f4e1777969696ded73ad39 L1–15、43–79、101–155；Rust rust/core/src/calendar/song_early.rs blob5cd362633e19fae51a7c5b99b18aa797082ed903 L1–8、163–170、206–214，Python移植不是两个独立来源。外部作者明确将展解释为日躔百补、月离千补（表闭合解释），王应伟《中国古历通解》第六章第一节510–531为其引用，511岁盈校、529–531月离间接之理；本轮未获得书页，不归属该书具体补数公式。外部校勘先3损288→278（与本项目旧候选先4累计问题分离）、先6积3126→3536、先11积3300→3030、先14初331→231，太阳芒种9372→9327及大暑/白露/秋分对称修复；这些均是现代校改候选，不能用共享约束视为独立史证。外部moon_def按整段增量+分段线性部分累计，七日[-937,+992]解码[+63,-8]，与本项目条件候选同。外部太阳用次气锚±剩余时间×补数。外部定日DING数组直接作为十进制日并镜像，真实原表单位为D=10002、秒母24，年度和365.2456日与岁365.244451109778差99.2641现代秒，属于输入转换及镜像的数值诊断，不是独立历史误差或整体程序效力裁决。外部本纪66/68、54/54、24/24仅作者报告；data/calendar/song_early_check.csv blob40341bd720c380fa9e7cb044b0645a8ad00e32f3 回读是LFS指针，实数据未取，不声称重新验证。原刻与王书未见。本轮实际V8算术：
```json
{
  "ding": [
    14.5045,
    14.6236,
    14.7425,
    14.8616,
    15.0042,
    15.147,
    15.2899,
    15.4328,
    15.5757,
    15.6947,
    15.8136,
    15.9327
  ],
  "externalYear": 365.2456000000001,
  "year": 365.244451109778,
  "residualSeconds": 99.26411518554232,
  "exactRatio": 1.2,
  "divisorRatio": 1.0666666666666667,
  "monotoneFloor15to16": [],
  "reversedFloor": [
    90,
    91,
    92,
    93,
    94,
    95
  ],
  "first6": [
    {
      "i": 1,
      "div": 15,
      "rate": 4.761333333333334
    },
    {
      "i": 2,
      "div": 15,
      "rate": 3.9673333333333334
    },
    {
      "i": 3,
      "div": 15,
      "rate": 3.1746666666666665
    },
    {
      "i": 4,
      "div": 15,
      "rate": 2.380666666666667
    },
    {
      "i": 5,
      "div": 16,
      "rate": 1.339375
    },
    {
      "i": 6,
      "div": 16,
      "rate": 0.446875
    }
  ]
}
```
下一优先取王书原页、外部校字与原表独立核验、日法分精确转换与朔望独立留出，明确外部代码的假设边界；不直接导入或重复已完成算法。未新生产run、不转GZ584，L477/508/510及纪元28缺尾OPEN，E4无新增/E5 OPEN，旧28算子51签名226现代行、根状态日志/main/master冻结。
