# P28 增量备忘｜day-boundary normalizer进入历史排盘器，欧阳修为来源依赖候选

> **P29反例更新（2026-11-18）**：P28欧阳修“寅时technical +1日”不能再作为中国侧一般日界候选。韩缜家传给己未七月九日寅时；1019七月丙辰朔，故初九=甲子；same-day五鼠遁=丙寅，而+1模型=乙丑/戊寅。《三命通会》恰保存“韩琦丞相”己未壬申甲子丙寅，但韩琦真实生于1008，故标签按字面不可能；韩缜身份校正高度可疑但尚未异本证实。稳定结论改为：day-boundary normalizer必须传统/版本特定；欧阳例降为source/date-conflict candidate，NOT general +1 evidence。

日期：2026-11-18

## 一、主线从“证明1113”转为“建立排盘工程合同”

P24-P27已经足够关闭1113的一日问题：
record层与technical层必须可拆。

P28把这一结果写成通用接口：
- physical time
- record date
- record sexagenary day
- hour branch
- boundary operator
- technical day offset
- technical sexagenary day
- technical hour pillar
- ephemeris time

最重要的约束：
**日界不能由引擎自行推断。**
来源说子初换日、寅初换日、明六换日或未知，都必须作为versioned operator显式输入。

## 二、中国侧出现了强结构候选

今本《李虚中命书》有“一日建子，子时当为一日之首”。
但《四库提要》明确今本唐宋杂出，因此只登记received-text rule，不归唐。

《五行精纪》欧阳修命：
丁未 丁未 丙辰 庚寅。

年谱：
景德四年六月二十一日寅时。

王瑞来复核：
该月乙未朔 → 二十一=乙卯；丙辰是二十二。

若record=technical：
乙卯寅 -> 戊寅，失败。

若technical=record+1：
乙卯 -> 丙辰；
丙辰寅 -> 庚寅；
日柱与时柱同时闭合。

## 三、为什么这个结果重要

这不是简单“历书日期写错一天”。

因为时柱中的天干依赖日干。
一旦技术日从乙推进到丙：
寅时的时干也从戊切到庚。

所以一个单独的day-boundary normalizer会影响下游多个字段：
technical day → day stem → hour stem。

这正是版本化排盘器必须把record/technical分开的工程原因。

## 四、为什么暂不升E3

《五行精纪》欧阳例注明“紫虚局”，来源年代未闭合；欧阳生日本身在宋代年谱中长期存在丙辰旧说。周必大1194已校勘，五行精纪1196序前后处在同一知识环境。

因此目前无法证明：
《五行精纪》的丙辰/庚寅是从独立的子初换日算法算出，而不是继承某个已经把生日写成丙辰的旧底本。

结论必须写：
STRUCTURAL MATCH / SOURCE DEPENDENCY OPEN / NOT E3。

## 五、跨传统比较

1113日本宿曜与1007欧阳候选都需要：
record-day != technical-day

但不能据此声称同源。
目前只确认：
**同一个软件接口必须能够容纳两类材料。**

## 六、P29

找第二个中国来源独立凌晨命例。
尤其需要本人日记/墓志 + 独立命书四柱，不使用后世生日回算作为同一来源。
