# P28→P29 接续凭证

> **P29反例更新（2026-11-18）**：P28欧阳修“寅时technical +1日”不能再作为中国侧一般日界候选。韩缜家传给己未七月九日寅时；1019七月丙辰朔，故初九=甲子；same-day五鼠遁=丙寅，而+1模型=乙丑/戊寅。《三命通会》恰保存“韩琦丞相”己未壬申甲子丙寅，但韩琦真实生于1008，故标签按字面不可能；韩缜身份校正高度可疑但尚未异本证实。稳定结论改为：day-boundary normalizer必须传统/版本特定；欧阳例降为source/date-conflict candidate，NOT general +1 evidence。

日期：2026-11-18
分支：chatgpt/astrology-lineage

## P28完成

### A. 历史排盘器v0.2
更新P8主引擎，正式加入：
- record_date_register
- explicit day_boundary_operator
- technical_day_offset
- technical_day_register
- technical_hour_pillar

新增函数：
shift_stem_branch / technical_hour_pillar / temporal_registers / sexagenary_from_month_start / song_ouyang_probe。

硬门禁：
引擎不得仅凭子/丑/寅自动换日；technical_day_offset必须由具体来源版本或预注册实验显式给出。

1113档案现正式保存：
record 戊申，technical 己酉，offset +1；
P27 Moon Sagittarius为盘内天文留出支持，但仍无作者自述日界。

### B. 中国规则候选
今本《李虚中命书》：
“一日建子，子时当为一日之首”。

但四库提要指出今本前后层次矛盾、后半四柱及宋代职官显示宋人阑入。
所以只登记received-text technical rule，不归唐李虚中。

### C. 欧阳修1007寅时候选
《欧阳修年谱》：景德四年六月二十一日寅时。
王瑞来复核：该月乙未朔，因此二十一=乙卯；丙辰为二十二。
《五行精纪》卷十六（紫虚局）：丁未 丁未 丙辰 庚寅。

模型：
- same-day：乙卯寅 -> 戊寅，失败；
- technical +1：乙卯 -> 丙辰；丙日寅 -> 庚寅，日柱/时柱同时吻合。

### D. 证据纪律
此例只标：
STRUCTURAL MATCH / SOURCE DEPENDENCY OPEN / NOT E3。

原因：
- 五行精纪的“紫虚局”具体年代/独立性未闭合；
- 欧阳生日自宋代已有丙辰旧说；
- 周必大1194已校勘，五行精纪1196序处于相邻知识环境；
- 不能证明命例是独立执行day-boundary规则，而非继承旧生日底本。

### E. P29唯一任务
寻找第二个真正来源独立的中国凌晨实盘：
1. 本人日记/墓志/早年谱给月日时；
2. 独立命书给日柱+时柱；
3. 两来源不互引；
4. 优先子/丑/寅；
5. 先锁record date，后看命盘答案。

判别目标：
- 子初换日；
- 丑/寅换日；
- 还是各文本版本并存。

禁止：
- 不把欧阳例升级为中国子平双日界已证；
- 不把日本宿曜规则倒灌为中国默认；
- 不把received李虚中规则强归唐代；
- 不修改main/master。
