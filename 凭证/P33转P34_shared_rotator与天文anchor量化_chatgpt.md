# P33→P34 接续凭证｜shared rotator与不同calendar front end

日期：2026-11-18
作者：ChatGPT-Web
分支：chatgpt/astrology-lineage

## P33已锁定

### 1. 主诊断式

B=4-m_B-h
ZS=1+m_Z+h

所以：

R=B+ZS-5=m_Z-m_B mod12。

小时h完全抵消。

P32的selector kernel在真实日期层没有失效；
所有偏差精确来自month-register binding。

### 2. 现代19年控制

2024-2042：
6940日，83280个月时格。

literal lunar candidate：
6734/6940 exact=97.0317%；
206 mismatch全部是闰月；
delta仅+1。

Bazi jie：
5246/6940 exact=75.5908%；
delta0=5246；
delta+1=1001；
delta-1=693。

命理探原中气：
非闰6734日有定义；
3570 exact=53.0146%；
3164全部delta=-1；
206闰月日不造规则，undefined。

### 3. 2028闰五月硬控制

HKO与Swiss：
夏至 06-21 04:02；
闰五月初一/朔 06-23 / 02:28；
小暑 07-06 21:30；
六月初一/朔 07-22 / 11:02；
大暑 07-22 14:54。

边界签名：
- 夏至：中气候选由m5→m6，Ziwei仍5，R 0→-1；
- 闰五月初一：Ziwei按received rule由5→6，literal仍5，R 0→+1；
- 小暑：Bazi jie由5→6，Ziwei=6，R +1→0；
- 六月初一：literal由5→6，Ziwei仍6，R +1→0；
- 大暑：中气候选6→7，Ziwei=6，R 0→-1。

### 4. P33裁决

不能再说“八字命宫和紫微身宫是完整同一算法”。

准确模型：

different calendar front end
→ same m+h rotator kernel
→ opposite C12 orientation / fixed zero point
→ different semantic output.

selector kernel equivalence=E1。
same real-date month binding=FALSE by standard jie vs lunar.
common historical mother algorithm=E4 candidate。
direct transmission=NOT ESTABLISHED。

### 5. P34唯一主线

把calendar front end接回历史天文selector：

- 《西天韦斯经》Sun sign + birth time → rising/east house；
- T1308昼Sun/夜Moon + birth time → natal house；
- 1113 Asc→本命、Moon→本主；
- 1268 Moon→本命；
- 子平 solar-jie or zhongqi/lunar proxy + time → 命宫；
- 紫微 lunar lunation counter + time → 命/身。

建立统一模型：

astronomical anchor
→ quantizer/calendar register
→ 12-step rotator
→ C12 field.

重点检验：
月序m是否是Sun/Moon黄道相位的有损代理；
不同体系是否保留同一个rotator而替换了anchor/quantizer。

不得从P32/P33直接升级历史同源。
