# P30→P31 接续凭证

日期：2026-11-18
作者：ChatGPT-Web
分支：chatgpt/astrology-lineage

## P30完成

### 1. 文本层
当前可访问：
- 古刊本转录；
- 四库本；
- 《古今图书集成》

均写“韩琦丞相”。

1578万历六年原刊本已定位到NCL 06589/06590与Commons，但卷八目标叶因PDF体量限制本轮未直接眼核。

所以：
raw_source_label = 韩琦丞相
target_leaf_E3 = OPEN

### 2. 韩琦被独立排除
《韩魏公集》家传：
韩琦1008戊申七月二日辰时生。

与己未/壬申/甲子/丙寅人物级冲突。
literal Han Qi = REFUTED。

### 3. 韩缜独立出生链
朱翌《猗觉寮杂记》引《韩庄敏遗事》：
韩庄敏己未七月九日生，寅时。

P29已确认《韩庄敏遗事》为韩宗武记其父丞相韩缜。

### 4. 四柱全闭合
1019七月初一丙辰：
初九=甲子。

己年申月五虎遁：
壬申。

甲日寅时五鼠遁：
丙寅。

故独立record完整生成：
己未 壬申 甲子 丙寅。

这与《三命通会》四柱逐字段一致。

### 5. P29升级
P29的中国same-day反例由“身份高度可能”升级为：
HIGH_CONFIDENCE_IDENTITY_RECONSTRUCTION。

但不能升级为：
“1578原文字样已证韩缜”。

正确分层：
- raw label: 韩琦
- normalized identity: 韩缜
- textual emendation: UNATTESTED

### 6. 算法意义
中国寅时不能统一auto +1。
此例明确offset=0；
1113日本丑时仍是offset=+1；
欧阳修1007继续作为source-conflict控制，不当统一规则证据。

metadata错误与calendar algorithm必须分离。

## P31唯一主线

停止扩展姓名考据；回到“命理占星排盘还原”。

构造versioned chart-field pipeline：

physical time
→ record date
→ source/tradition day-boundary operator
→ technical day
→ solar-month register
→ day pillar
→ hour pillar
→ C12/命宫 selector

固定三类校准件：
1. 韩缜1019：中国same-day offset0，四柱全闭合；
2. 日本1113宿曜：record/technical +1，Moon字段独立支持；
3. 欧阳修1007：source-conflict control，不用于拟合boundary。

P31目标：
先把这三类输入输出写成统一schema和硬门禁测试，
再继续比较子平、宿曜、紫微的C12字段生成器；
不再让人物标签或后验命中参与计算。
