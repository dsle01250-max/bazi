# P31 增量备忘｜版本化时间寄存器正式收束为四柱 / C12 字段管线

日期：2026-11-18
作者：ChatGPT-Web

## 1. P31不再扩样本，而做接口收束

P24-P30已有三类凌晨样本：

- 日本1113宿曜：record=戊申，technical=己酉，offset=+1；Moon Sagittarius提供盘内独立判别。
- 韩缜1019：中国家传己未七月九日寅；record=technical=甲子，offset=0；四柱完整闭合为己未壬申甲子丙寅。
- 欧阳修1007：record乙卯寅，但《五行精纪》传丙辰庚寅；+1可算术闭合，却存在共享旧生日/来源依赖，不能拿来拟合日界。

因此P31把问题改写为：每个历史系统必须显式声明 boundary operator。
不存在一个凭“子丑寅”自动触发的全局日界。

## 2. 新pipeline

统一数据流：

physical / recorded time
→ record-date register
→ source/tradition/version boundary operator
→ technical-day register
→ optional solar-month register
→ optional month-stem operator
→ day pillar
→ optional hour-stem operator
→ optional C12 selector

关键词是 optional。

1113宿曜可以有technical-day，但不能因为软件里存在五鼠遁，就自动制造一个中国式时柱。

## 3. identity metadata与历法字段分离

韩缜例是负控：
raw label=韩琦丞相；
normalized identity=韩缜。

P31把raw label任意替换后重新运行，temporal fields、four pillars、C12 fields均保持不变。
所以人物姓名正式禁止进入calendar operator。

这处理了P30发现的“metadata损坏、四柱本体仍正确”。

## 4. 月柱接口新增month_basis门禁

旧month_pillar函数本质是五虎遁12步循环。
P31禁止把“阴历七月”“节月申月”“太阳月序7”静默视作同一个东西。

只有显式给出：
month_basis = solar_jie_month
或另一个有来源的versioned month register，才允许进入五虎遁。

韩缜1019：
solar month index=7（寅1至申7）；
己年五虎遁输出壬申。

## 5. C12层：共用输出空间，不共用selector

### 1113宿曜
历史盘：
- 本命宫：天蝎，为上升宫；
- 本主宫：人马，为月亮所在宫。

固定宫-支映射：
- 天蝎 → 卯；
- 人马 → 寅。

输入域是黄道天体/地平字段。

### 子平《三命通会》命宫
输入是出生月序 + 出生时支，经逆月顺时到卯位。
P21已证明手掌法与14/26心算法144/144等价。

韩缜：
申月=7；
寅时=1；
命宫支=未。

输入域是离散月序 + 双时辰，不是Ascendant。

所以：
common codomain = C12 earthly-branch register；
selector equivalence = NOT ESTABLISHED。

不能因为两个字段都叫“命宫”，就把子平命宫强解释成宿曜Asc。

## 6. 三样本硬门禁

韩缜offset0：
己未 / 壬申 / 甲子 / 丙寅，4/4 match。

强制offset+1：
己未 / 壬申 / 乙丑 / 戊寅，fail。

日本1113：
戊申 → 己酉；
hour_stem_operator=None；
不制造中国五鼠遁时柱。
C12只重编码历史已知天蝎→卯、人马→寅。

欧阳修：
offset0为丁未/丁未/乙卯/戊寅，fail；
offset+1为丁未/丁未/丙辰/庚寅，match；
但永久标记SOURCE_CONFLICT_CONTROL__EXCLUDED_FROM_BOUNDARY_FIT。

匹配不等于有资格训练模型。

## 7. 全局offset形式化反证

校准件：
Han_Zhen_1019 → 0；
Japan_1113 → +1。

集合为{0,1}，故universal_boundary_offset_possible=false。
这是接口级逻辑反证，不是统计倾向。

## 8. 底层共同结构的新表述

现阶段最稳妥的共同层不是单一排盘公式，而是寄存器架构：

- 时间量化进日/时寄存器；
- 黄道或月时算法量化进C12；
- 字段由selector选择某寄存器写入。

可能共享：
- C12 cyclic codomain；
- sign/branch correspondence；
- chart-field architecture。

尚不能共享：
- 日界；
- 月界；
- Asc计算；
- Moon计算；
- 子平命宫月时量化器；
- 时干算法。

这比“某术直接抄某术”更符合现有证据。

## 9. P32

下一步构造C12 selector graph：
- 930敦煌：太阳命宫、命宫日、十二位；
- 1113日本：Asc本命宫、Moon本主宫；
- 1268日本：Moon-selected本命黄道宫；
- 子平：《三命通会》月时安命；
- 紫微：月时安命、身宫。

全部写成：
input register → selector → C12 output field。

重点检验：
八字命宫与紫微命宫/身宫是否为“相反编号、相同旋转结构”。

只有在12×12月时网格上出现恒等或固定变换，才升级；视觉相似不升级。
