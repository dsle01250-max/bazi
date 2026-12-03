# GZ583 应天交总回卷与食限中准双尺度闭合
2026-12-04｜ChatGPT-Web｜SOURCE_REVIEW_ONLY / static diagnostic
## 前驱
4d36fcc2a2f9505930dc4feb5b705f82ba419904；CI47223381916 completed/success/job144671192109。实际回读前后完整CI清单12864跟踪路径、902候选895blob、900同path/blob、1新增1变化0移除，context unresolved0。主接续0e4288bf6472db7b3618bdd4934a58b7c9cf8be8 RELATED，原证522f5750ea422fcf56a472e77477e598890dfd82 REUSE。preflightHash ef8bb121c85396a3d87b7d27461a30355253daf0a7a130231ea8d92ad4856fbb，context fullSha256 7fa5a88a70540170080b6ac9273000d705aaa52188d101d39eaf478fc2f96902（CI刊值未独立重算）。固定902/902非本次提交生产许可，未完成新请求级全库精确查重。
## 实读及检索
宋史69 https://zh.wikisource.org/zh-hans/宋史/卷069 L320–340/393–399：原交总717801秒82、正交363度8283秒7、半交181度9142秒53半、少交90度9521秒26太；初中末准16641/18191/1550，L397度百通分百除。四库电子 https://zh.wikisource.org/zh-hans/宋史_(四庫全書本)/卷069 、柯维骐宋史新编 https://www.shidianguji.com/zh/book/NA03873/chapter/1ktci69ti7fh7 、集成19 https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_026_(1700-1725).djvu/108 检索均为717801，非独立史观测；本轮精确查询七十二万七千八百一未找到可信异文，不声称穷尽。新扫描宋史记 https://upload.wikimedia.org/wikipedia/commons/e/e6/NLC892-412000000972-164141_%E5%AE%8B%E5%8F%B2%E8%A8%98_%E7%AC%AC67%E5%86%8A.pdf L4349–4357机器文字交总717801秒82，其他数有异常；原页截图零基59访问失败，未目校。王应伟原书相关页仍未得。
## 新约束与回卷
D10002，假定半交严格等于正交一半，秒母s，则(2*181−363)D+2*9142−8283+(2*53.5−7)/s=0，D=10001+100/s。D10002下s100闭合，s10000不闭合；此为角度常数内部约束，不证明交总秒母一定相同。中准18191接近100*P/2=18191.407069，初末和严格等中准，现代诊断四舍五入/截尾皆可得18191；非外部独立观测。少交若严格四分之一应为90度9572分26.75秒，原9521保留。
冻结前轮条件解释：u=X*25/467，q=floor(u/C),r=u−qC，F=(5r−.02q)/D（倍总数百收按连续0.02q，历史截尾位置未知）。跨q回卷时F下降(5C+.02)/D，固定偏置不能改变落差；若要同角周P等价，需C*=(DP−.02)/5=727801.81，精确BigInt分子验证。原刊717801.0082残4.999401古度；原整数以百分秒仍差4.998995。仅改十万? 位：准确为万位1→2，保留末秒82但改百分秒727801.82，残−.000004999古度，未证原文。不同候选即使局部回卷近合，积年绝对角仍高敏感：同一q内dF/dC=−5q/D，约−129.64古度/原分；绝对角跨q另有回卷。五候选仅数值诊断，不允许以974日食或18.6年循环择定原字。D换10000/10100负控不解约5度断层。以下实际V8 BigInt取余与精确回卷误差分子/分母输出：
```json
{
  "D": 10002,
  "Pn": 3639009.07,
  "P": 363.8281413717256,
  "X": "3525730299462",
  "rows": [
    {
      "C": 717801.0082,
      "q": "262946",
      "r": 688146.1297379015,
      "seam": 358.82874035192964,
      "error": 4.999401019795982,
      "exactSeamErrorNumerator": "500040090",
      "exactSeamErrorDenominator": 100020000,
      "angle": 343.47847717351607,
      "midpoint100": 17941.437017596483,
      "midpointResidual": -249.5629824035168
    },
    {
      "C": 717801.82,
      "q": "262946",
      "r": 474686.5669379015,
      "seam": 358.8291461707658,
      "error": 4.9989952009598255,
      "exactSeamErrorNumerator": "499999500",
      "exactSeamErrorDenominator": 100020000,
      "angle": 236.77003746145843,
      "midpoint100": 17941.45730853829,
      "midpointResidual": -249.54269146170918
    },
    {
      "C": 727801.0082,
      "q": "259334",
      "r": 45387.74813790149,
      "seam": 363.82774055188963,
      "error": 0.00040081983598838633,
      "exactSeamErrorNumerator": "40090",
      "exactSeamErrorDenominator": 100020000,
      "angle": 22.170771914567833,
      "midpoint100": 18191.387027594483,
      "midpointResidual": 0.3870275944827881
    },
    {
      "C": 727801.81,
      "q": "259333",
      "r": 565255.5569379015,
      "seam": 363.8281413717257,
      "error": -5.684341886080802e-14,
      "exactSeamErrorNumerator": "0",
      "exactSeamErrorDenominator": 100020000,
      "angle": 282.052701928565,
      "midpoint100": 18191.407068586283,
      "midpointResidual": 0.4070685862825485
    },
    {
      "C": 727801.82,
      "q": "259333",
      "r": 562662.2269379015,
      "seam": 363.82814637072585,
      "error": -0.00000499900022532529,
      "exactSeamErrorNumerator": "-500",
      "exactSeamErrorDenominator": 100020000,
      "angle": 280.75629620970875,
      "midpoint100": 18191.407318536294,
      "midpointResidual": 0.40731853629404213
    }
  ],
  "models": [
    {
      "s": 100,
      "P": 363.8281413717257,
      "H": 181.91407068586284,
      "halfResidual": 0,
      "quarterResidual": -0.020395920815836834,
      "impliedD": 10002
    },
    {
      "s": 10000,
      "P": 363.82813444311137,
      "H": 181.9140177314537,
      "halfResidual": -0.00009898020398155543,
      "quarterResidual": -0.02049490101981839,
      "impliedD": 10001.01
    }
  ],
  "midpoint": 18191.407068586283,
  "midpointResidual": 0.4070685862825485,
  "thresholdClosure": 0,
  "quarterExpectedFraction": 9572.267499999958,
  "exactCandidateNumerator": "72780181",
  "exactCandidateDenominator": 100,
  "localSensitivity": 129.64107178564288,
  "phaseDelta": 258.58552429514094,
  "angleCircularDifference": 105.24261707658468,
  "impliedDIfOriginalC": 9864.247909090911,
  "denominatorControl": [
    {
      "d": 10000,
      "printedP": 363.828307,
      "originalSeam": 358.90050610000003,
      "delta": 4.927800899999966
    },
    {
      "d": 10002,
      "printedP": 363.8281413717257,
      "originalSeam": 358.82874035192964,
      "delta": 4.999401019796039
    },
    {
      "d": 10100,
      "printedP": 363.82010594059403,
      "originalSeam": 355.3470357425743,
      "delta": 8.473070198019741
    }
  ]
}
```
下一追L394相对月朔增量与L397百通/百除连接，不借单年绝对锚修表；王书、原刻、真实史例及先前资产仍待核。未启动生产run、不转GZ584，E4无新增/E5 OPEN，L477/508/510与纪元28缺尾OPEN，旧28算子51签名226现代行、根状态日志/main/master冻结。
