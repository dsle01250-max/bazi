# GZ583 应天特殊日补数不可辨识与半转零点裁决
2026-12-04｜ChatGPT-Web｜SOURCE_REVIEW_ONLY / static symbolic and table diagnostic
## 前驱与增量
实际前驱 d4cb728cd90db620f31c2e78427a243bc7b76cf1，CI47214606446 completed/success/job144640669968。实际CI完整清单12852跟踪路径、894候选887blob、context unresolved0，报告SHA256 bf5415cc91935a5ff2af97d963968493ee800815ac5534fb07f144ecaa8f8ee6（未独立重算）。与前893清单逐path/blob比892同对象、1新增1变化、0移除。实读新增原证b4bea20563b272d5432607d7799ebd5f7b403de2 REUSE：仪天短限65/1200/75/1002候选闭合仅原合同；主接续f0b16b77e48b9a4c5d7cec70caf4fb692c7a49fd RELATED。固定894/894增量审核，不重复全库；本题未做请求级全文精确查重，不授权生产。回读旧GZ542仪天月离四限与程积原术、GZ583四七日局部率与正交分母语义、82L宋转金双率近整及b023有关85L等，不重跑既有纪元/金元分段或现代星历。
## 本轮实际电子原术
宋史69 https://zh.wikisource.org/zh-hans/宋史/卷069 L133–179/183–219：应天先后七日均初损937末益992；先14初益331末损781、后14初益231末损781，两行先后积769；半周期下一初先后空。L213应天（仪天同条标题）补余、进位、次日累计与特殊日初末数，乾元注则初率/初数及末率/末数比例，不能把应天四七术无歧义移到仪天四限。L219历定分另走小余乘、宗法收、一百一除的角度接口，与升平时间率分账。宋75 https://zh.wikisource.org/zh-hans/宋史/卷075 L179–210：明天直接角度二次式、立成按转度母，特殊分段注文，非时间日法率；宋77 https://zh.wikisource.org/zh-hans/宋史/卷077 L323–329/343–408、宋79 https://zh.wikisource.org/zh-hans/宋史/卷079 L414–420/434–470：观天纪元普通分母为统/日法、四七段各自分母，14日换号。金22 https://zh.wikisource.org/zh-hans/金史/卷22 L151–168 后段仅末率比例（通行电子本表略），元56 https://zh.wikisource.org/zh-hans/元史/卷056 L1015–1050 后段另抵初率及累计、14日特例。旧85L及118L有金元版本依赖，不作全新发现，金史原影未核，不直接裁古算法差。乾元原文L177–179末日1632+1309=2941，前三和2940，纠正“全四组初末和2940”的笼统旧描述，940/2940候选及转周差10仍待原影，不补数。
## 新的特殊段不可辨识反例
冻结前轮应天补数候选B（初损按正幅、末益按负幅），竞争直读A（按刊损益方向，损负、益正）。设两段原幅r1,r2，M=1000，仅诊断常数。B净=(M−r1)−(M−r2)=r2−r1=A净。第7日两半周均3776→3831或3740→3795；两解释皆净55。切点B分别3839/3803，A分别2839/2803，相差1000；在两段分别线性且相同首末值的条件下，差值三角形从0到1000再回0，故仅整日端点零残不能裁补数。用半周期边界作额外控制：14初率先331、后231，起始769；若以益方向表示幅值减少且补数为实际整段增量，则到初数所指半周期边界应归零，先残100、后残0；直接候选则先1100/后1000。此为候选语义的条件计算，原术“进位”及特殊段分母句读仍未锁；先331改231仅同表反射/闭合候选，非独立证据，不改原字。应天14末率781不强行用于已经半转重置的地址。乾元直接增量控制7、14、21日闭合，28仅名义初段161→0，不把真实短尾当名义初数。实际V8整数核算如下。
```json
{
  "seven": [
    {
      "phase": "先",
      "start": 3776,
      "end": 3831,
      "complementCut": 3839,
      "complementEnd": 3831,
      "directCut": 2839,
      "directEnd": 3831
    },
    {
      "phase": "后",
      "start": 3740,
      "end": 3795,
      "complementCut": 3803,
      "complementEnd": 3795,
      "directCut": 2803,
      "directEnd": 3795
    }
  ],
  "fourteen": [
    {
      "phase": "先",
      "R": 331,
      "start": 769,
      "complementCut": 100,
      "directCut": 1100,
      "expected": 0
    },
    {
      "phase": "后",
      "R": 231,
      "start": 769,
      "complementCut": 0,
      "directCut": 1000,
      "expected": 0
    }
  ],
  "dry": [
    {
      "day": 7,
      "start": 1150,
      "p": 46,
      "q": -6,
      "end": 1190,
      "cut": 1196,
      "calc": 1190,
      "scope": "signed cumulative magnitude control; day14 crossing sign"
    },
    {
      "day": 14,
      "start": 225,
      "p": -225,
      "q": -63,
      "end": -63,
      "cut": 0,
      "calc": -63,
      "scope": "signed cumulative magnitude control; day14 crossing sign"
    },
    {
      "day": 21,
      "start": 1165,
      "p": 35,
      "q": -17,
      "end": 1183,
      "cut": 1200,
      "calc": 1183,
      "scope": "signed cumulative magnitude control; day14 crossing sign"
    },
    {
      "day": 28,
      "start": 161,
      "p": -161,
      "q": null,
      "end": 0,
      "cut": 0,
      "calc": 0,
      "scope": "nominal initial segment endpoint only"
    }
  ],
  "day28DenominatorSum": 2941
}
```
## 下一
优先寻找应天特殊日内部独立算例及原刻；如果不能取得，使用原表速度或独立角度约束检验内部切点量，不重复整日端点拟合。另核乾元末日分母异文。L477跨日、L508/510舍位及纪元28缺尾仍OPEN；不以仪天短限率填补。原刻未得，未启动生产run，E4无新增/E5 OPEN，不转GZ584，旧28算子51签名226现代行、根状态日志及main/master不动。
