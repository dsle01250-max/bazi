# P31 原始证据账｜C12共同寄存器与不同selector

日期：2026-11-18
作者：ChatGPT-Web

## A. 《三命通会》命宫原算法

古刊本转录：
https://www.chenshupaipan.com/books/2/335.html

原文结构：
- 以出生月从子位起正月，逆行十二位；
- 再将出生时支加临；
- 顺行至卯，即安命宫。

P21已用144个月×时组合证明：
手掌法 = 14/26心算法 = 同一mod12算子。

P31只取其为：
month_index + hour_branch → C12 branch。
不把它解释成真实Asc。

## B. 1113日本宿曜盘

Kotyk 2018:
Jeffrey Kotyk, Japanese Buddhist Astrology and Astral Magic: Mikkyō and Sukuyōdō,
Japanese Journal of Religious Studies 45/1 (2018), pp.37-86.
https://nirc.nanzan-u.ac.jp/journal/6/article/1472/pdf/download

论文指出：
- 1113宿曜盘为horoscope；
- 盘内十二地支作为十二岁星位/十二黄道宫的功能对应；
- 黄道十二宫与九曜位置另成圈；
- 最外圈十二位/places使用地支作方向标记，卯为东。

神户女子大学馆藏展示明确：
- 本命宫=蝎虫宫，为出生时东方升起之宫；
- 本主宫=人马宫，为出生时月亮所在之宫；
- 出生标记为天永三年十二月二十五日丑时，对应约1113-01-15 02时。

P31建模：
Ascendant sign selector → 天蝎 → 卯；
Moon sign selector → 人马 → 寅。

而不是月时安命。

## C. P24-P27日界链

1113：
record day=戊申；
technical day=己酉；
offset=+1。

P27现代独立Moon黄经留出：
record-day候选Moon仍在Scorpio；
technical-day候选Moon进入Sagittarius；
历史本主宫明确人马。

因此technical day选择+1有盘内天文字段支持。
仍不声称作者留下了日界定义自述。

## D. P29-P30韩缜链

家传：
韩缜己未七月九日寅时。

1019七月初一丙辰：
初九甲子。

己年申月五虎遁：
壬申。

甲日寅时五鼠遁：
丙寅。

生成：
己未/壬申/甲子/丙寅。

《三命通会》同四柱但raw label写“韩琦丞相”。
P30已独立排除真实韩琦。

P31把raw label / normalized identity / calendar fields拆层，禁止姓名进入计算。

## E. 欧阳修控制件

record：
景德四年六月二十一寅 = 乙卯。

《五行精纪》：
丁未/丁未/丙辰/庚寅。

+1可算术闭合，但来源独立性未闭合。
P31永久标记：
SOURCE_CONFLICT_CONTROL__EXCLUDED_FROM_BOUNDARY_FIT。

## F. 判别器

判别器1：
若存在统一凌晨offset，韩缜与1113应要求同一offset。
实际0 vs +1，FAIL。

判别器2：
若“命宫同名=同selector”，1113 Asc selector与子平月时selector应共享输入域。
实际输入域不同，FAIL。

判别器3：
若人物标签参与计算，改raw label应改变输出。
P31任意替换韩缜raw label，calendar/C12输出不变，PASS metadata separation。

## G. 证据等级

- E1：P31 pipeline、硬门禁、负控、mod12 selector可复算。
- E2/E2+：1113学术转录/展示、《三命通会》古刊本、宋代家传链。
- E3：本轮无新原物盲测升级。
- E5：不主张子平直接继承日本宿曜或反向传播。

核心结论：
共同C12 codomain成立；共同selector尚未成立。
