# P37→P38 接续凭证｜宋代双C12太阳钟与命宫rotator

日期：2026-11-18
作者：ChatGPT-Web
分支：chatgpt/astrology-lineage

## P37硬结果

### 1. 版本矩阵
2025《八种五行精纪笺订》确认8组传本、3种刻板家族、3种钞本母本。

日本：
宋刊本再刊本（reported）。

韩国：
延世/奎章阁12行本；
国学本；
九行本独立刻板。

中国/台湾：
台藏、明钞、海虞清钞、湘藏。

P37没有直接目核日本宋刊再刊本卷28目标叶。

### 2. 韩国木板本
CNTS-00047981911，34卷6册，11行20字。

公共PDF scan text直接读出：
五星捷論
將仕郎吳誠之。

因此：
title confidence ↑；
author-note confidence ↑。

但：
大PDF screenshot接口无法打开；
不声称目核字形；
刊刻年代未从公开元数据闭合。

### 3. 海虞清钞
卷28 scan-backed：
actual Sun palace + birth time + Mao；
约法正月Sun子、二月亥；
组末页面断行“并五星捷…”。

### 4. 新独立宋代语义证据
储泳《祛疑说·辨岁本说》：

daily:
太阳一日顺行十二方隅
→ 子丑寅卯...
→ 12时。

annual:
太阳一岁逆躔天轮十二星次
→ 子亥戌酉...
→ 12月。

明确：
正月日次子；
二月次亥；
三月次戌。

所以P35的：
S=1-m
不是后世随机口诀，
而有宋代solar celestial-sector register语义。

### 5. 不升级
五星捷论=捷要经：
UNPROVEN。

北宋年代：
NOT ESTABLISHED。

吴诚之生平：
OPEN。

## P38唯一问题

正式建立双C12群模型：

annual celestial solar clock:
A(m)=1-m.

daily terrestrial/hour clock:
H(h)=h.

Mao/east zero:
E=3.

五星捷论/子平命宫：
B=A(m)+(E-H(h))
 = 4-m-h.

然后对比：

Ziwei:
ZM=1+m-h
ZS=1+m+h.

Liuren:
month general + hour rotation.

目标：
1. 把每套公式写成 Z12 affine operator；
2. 分解anchor direction、time direction、zero point；
3. 找哪些只是orientation/zero变换；
4. 找哪些真正换了anchor；
5. 禁止因为群同构直接推同源。

如果双太阳钟能统一解释Bazi/ZIwei/Liuren的顺逆，
就形成“calendar/register rotator”最终底层模型。
