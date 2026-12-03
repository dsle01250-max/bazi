# GZ583 应天返减进位与补数解码插值非交换
2026-12-04｜ChatGPT-Web｜SOURCE_REVIEW_ONLY / static diagnostic
## 前驱
1f045710ae981373f1c03c97290427bd4bd33a1a；CI47216241379 completed/success/job144646402144。完整前后CI清单回读，12855跟踪路径、896候选889blob、894同path/blob、1新1变0移除、context unresolved0；preflightHash 87ac826dac56f6ca63ad284094786b29117cafbea4ad874b0d0ecb03ffba430c，context fullSha256 970dfe22495ff3bf48f4df293cd4c6c35bb1ad6f8000b1e019eab097e05e28e5（刊值未独立重算）。新原证db92d71e60f9c5de76676fcd1cfbf997344d7d2c REUSE（速度反演条件），主接续3eaaf339783c63edec7cf40459b989031db8f16c RELATED；另读未入清单状态增量cf3e220e09d6afeb685037a496ca1709520c6152 RELATED。固定896/896非提交后运行许可，未新请求级全文精确查重。
## 来源
实读宋史69 https://zh.wikisource.org/zh-hans/宋史/卷069 L149–179、213–215；四库电子本 https://zh.wikisource.org/zh-hans/宋史_(四庫全書本)/卷069 检索段；识典宋史 https://www.shidianguji.com/book/LS0020/chapter/LS0020_139 与宋史新编 https://www.shidianguji.com/book/HY2120/chapter/1mbcpgrk9bd4b 检索段。共同文字「余进位」「次日下先后积」「各满末数为分」，乾元注有本日阴阳差及初、末数分母分别使用；非独立史例，不裁原刻。上一轮原证引用的宋史新编识典链接本轮未重新验证，现用实际搜索所得HY2120。应天先后日反向锚候选，原术分支可能省略进位或切点中间量；不能直接把乾元正向比例或两段各自分母当应天定法。
## 新条件反证
R与R−1000同模1000，设局部剩余x、段长L，两个线性反向插值值分别Rx/L与(R−1000)x/L，相差1000x/L；中点差500。以Math.floor（向负无穷取整，非向零截断）及非负模1000作诊断，不声称古历舍位。冻结六行R和L，端点含入。实际V8输出：
```json
{
  "rows": [
    {
      "name": "7初",
      "L": 8888,
      "R": 937,
      "midpoint": {
        "a": 468.5,
        "b": -31.5,
        "delta": 500
      },
      "matches": [
        0,
        8888
      ],
      "max": 500
    },
    {
      "name": "7末",
      "L": 1114,
      "R": 992,
      "midpoint": {
        "a": 496,
        "b": -4,
        "delta": 500
      },
      "matches": [
        0,
        1114
      ],
      "max": 500
    },
    {
      "name": "14初先",
      "L": 7774,
      "R": 331,
      "midpoint": {
        "a": 165.5,
        "b": -334.5,
        "delta": 500
      },
      "matches": [
        0,
        7774
      ],
      "max": 500
    },
    {
      "name": "14初后",
      "L": 7774,
      "R": 231,
      "midpoint": {
        "a": 115.5,
        "b": -384.5,
        "delta": 500
      },
      "matches": [
        0,
        7774
      ],
      "max": 500
    },
    {
      "name": "14末",
      "L": 2228,
      "R": 781,
      "midpoint": {
        "a": 390.5,
        "b": -109.5,
        "delta": 500
      },
      "matches": [
        0,
        2228
      ],
      "max": 500
    },
    {
      "name": "普通先1",
      "L": 10002,
      "R": 12,
      "midpoint": {
        "a": 6,
        "b": -494,
        "delta": 500
      },
      "matches": [
        0,
        10002
      ],
      "max": 500
    }
  ],
  "total": 37786,
  "equal": 12
}
```
段均速度上一轮不重跑。独立连续性约束：七日B的首末正向增量63/−8，以C_end=3831或3795为次日锚，逆向末段于切点C_end+8，首段如无尾段修正而直接以C_end为锚则在切点取C_end，与末段相差8。正确的连续候选是首段独立切点锚C_end+8或显式尾段偏置，不能凭一句「次日下先后积」宣称两段都直接共锚。十四日半转跨号另账，不强加末段修正。此为合成合同反例而非历史误差。
下一追同历进位词义、原刻及独立算例；原术「各满末数」是否两段同分母仍未裁，进位倍率、补数千位及量化顺序未证。未启动生产run，不转GZ584，E4无新增/E5 OPEN，旧28算子51签名226现代行不变，根状态日志/main/master冻结。
