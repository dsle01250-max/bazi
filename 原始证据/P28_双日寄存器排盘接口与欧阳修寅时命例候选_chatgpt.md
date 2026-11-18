# P28 原始证据｜双日寄存器排盘接口与欧阳修寅时命例候选

> **P29反例更新（2026-11-18）**：P28欧阳修“寅时technical +1日”不能再作为中国侧一般日界候选。韩缜家传给己未七月九日寅时；1019七月丙辰朔，故初九=甲子；same-day五鼠遁=丙寅，而+1模型=乙丑/戊寅。《三命通会》恰保存“韩琦丞相”己未壬申甲子丙寅，但韩琦真实生于1008，故标签按字面不可能；韩缜身份校正高度可疑但尚未异本证实。稳定结论改为：day-boundary normalizer必须传统/版本特定；欧阳例降为source/date-conflict candidate，NOT general +1 evidence。

日期：2026-11-18
目标：把P24–P27的日本宿曜双日界结果抽象成通用历史排盘接口，并寻找中国宋代凌晨命例作为独立留出候选。
证据等级：E1算术/接口；E2宋代传本文本与现代考辨；尚未达到E3独立盲测。

## 1. P28工程命题

历史出生资料不应被压成唯一的现代datetime后再自动生成全部命盘字段。

至少拆为：

physical_time
→ record_date_register
→ day_boundary_normalizer
→ technical_day_register
→ sexagenary / weekday / accumulated-day registers
→ ephemeris
→ C12 selector
→ semantic field

其中record_date_register与technical_day_register必须允许不同；day-boundary_normalizer必须是“来源版本化算子”，不能凭现代习惯自动猜。

P24–P27的1113已给强正控：
- record = 十二月廿五 / 戊申 / 丑时；
- technical = 己酉 / 水曜 / N165428 / Moon Sagittarius；
- Moon-sign盘内留出选择technical后一日。

## 2. 中国侧规则文本：今本《李虚中命书》

仓库《李虚中命书》ch003及四库本公开转录有句：

“建子之月一阳生焉，是为岁首，则一日建子，子时当为一日之首。”

这是非常明确的“技术日以子时为首”表述。

但版本归属必须降级：
《四库全书总目》对今本指出：
- 唐书艺文志不著录今本；
- 宋代著录书名卷数互异；
- 今本前半不及生时干支，后半多称四柱；
- 后半又见宋代职官语汇；
- 因而判断唐本与宋人阑入杂出。

所以：
- “子时为一日之首”可登记为received-text technical rule；
- 不得写成“唐李虚中已证明采用子初换日”。

P28接口故意把此规则登记为版本化候选，而不是全局默认。

## 3. 中国侧凌晨命例：欧阳修

《五行精纪》卷十六“上清飞马食禄格”记：

欧阳永叔：
丁未年、丁未月、丙辰日、庚寅时。
条下注来源“紫虚局”。

这是一个非常适合日界检验的例子，因为出生时辰是寅时，恰处古代凌晨日界争议窗口附近。

## 4. 欧阳修记事日期的独立史料链

《欧阳修年谱》记：
景德四年丁未，“六月二十一日寅时，公生”。

王瑞来《欧阳脩生日考辨》进一步追查宋代周必大书信、欧阳修《于役志》、胡柯年谱等材料：
- 周必大根据欧阳修自记生日把生日校为六月二十一日；
- 但景德四年六月实际为乙未朔；
- 从乙未朔顺推，六月二十一日应为乙卯；
- 丙辰是六月二十二日，正好晚一天。

因此出现：

record layer:
六月二十一日寅时 → 乙卯

transmitted technical chart:
丙辰日庚寅时

## 5. P28最重要的算术锁：时干也跟着后一日闭合

若技术日不推进：
- record day = 乙卯；
- 乙日寅时按五鼠遁 = 戊寅。

这与《五行精纪》的“庚寅时”不符。

若technical day显式+1：
- 乙卯 + 1 = 丙辰；
- 丙日寅时 = 庚寅。

于是：

record day      = 乙卯
record hour     = 寅
technical day   = 丙辰
technical hour  = 庚寅

与《五行精纪》四柱后两柱：

丙辰日、庚寅时

同时闭合。

这比只看到“日期差一天”更强，因为日干变化被时干算子继续传播。

## 6. 为什么仍不能把欧阳修升级为E3

欧阳修例虽然结构上非常漂亮，但来源独立性未闭合：

1. 《五行精纪》是南宋汇编，欧阳命例注明“紫虚局”，该局具体年代和底本独立性尚未查清。
2. 宋代本来就存在欧阳修生日“二十六日丙辰 / 二十一日丙辰”等旧说和年谱校勘争议。
3. 周必大在1194年已讨论并校正欧阳生日；《五行精纪》周必大序为1196年，因此不能排除命例吸收同一旧日期传统，而非独立应用day-boundary rule。
4. 今本《李虚中命书》的“子时为日首”本身也是复合传本，不能作为唐代规则硬锚。

因此P28只能裁为：

- functional interface requirement：PASS；
- Chinese source-dependent dawn candidate：PASS；
- independent historical blind validation：NOT YET。

## 7. 与1113日本宿曜的关系

二者出现同构：

1113：
record 戊申/丑 → technical 己酉/水曜/Moon Sagittarius

1007欧阳候选：
record 乙卯/寅 → technical 丙辰/庚寅

共同结构是：
record-day与technical-day允许分离，technical day一旦变动，下游日干、时干或天文寄存器必须一致更新。

但这只证明“接口同构有必要”，不证明：
- 日本宿曜规则直接传入子平；
- 中国禄命直接借自日本；
- 两边使用完全相同的日界时刻。

## 8. 引擎v0.2改动

更新：
实验/历史排盘引擎P8_版本化字段契约_chatgpt.py

新增：
- shift_stem_branch()
- technical_hour_pillar()
- temporal_registers()
- sexagenary_from_month_start()
- song_ouyang_probe()
- CLI --case ouyang1007

关键安全门：
- technical_day_offset只能显式传入；
- 目前只允许-1/0/+1；
- 引擎绝不根据“子/丑/寅”自动决定换日；
- 每个输出必须保留boundary_operator/status/notes。

1113 archive probe同步升级：
- recorded_sexagenary_day=戊申
- technical_sexagenary_day=己酉
- technical_day_offset_from_record=+1
- day_boundary_status=STRONGLY_SUPPORTED_BY_INTERNAL_ASTRONOMICAL_FIELD_NOT_AUTHOR_SELF_DESCRIPTION

## 9. 回归门禁

P8测试新增4项：
17. explicit temporal register offset only
18. 1113 record/technical split
19. 欧阳+1日传播到庚寅时
20. 欧阳不得升级为E3

P28独立算术已核：
- 乙未朔+20日=乙卯；
- 乙卯+1=丙辰；
- 乙日寅=戊寅；
- 丙日寅=庚寅。

本轮GitHub连接环境不能直接执行仓库Python，因此不冒称“20项全套repo unittest已实际运行”；只登记新增算术断言独立PASS，完整回归待CI/可执行环境确认。

## 10. P29唯一主问题

寻找第二个真正来源独立的中国凌晨实盘，优先级：
1. 宋代本人日记/墓志给出生月日时；
2. 独立命书给日柱+时柱；
3. 两来源彼此不互引，且能先锁record date再看命盘答案；
4. 优先子/丑/寅时。

只有出现第二个来源独立样本，才能判：
- 子初换日；
- 丑/寅换日；
- 或不同文本版本并存。

在此之前，不把欧阳例写成“中国子平已证双日界”。
