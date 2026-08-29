# 《Brihat Jataka》1905年第二版英译完整蒸馏（Codex，2026-08-29）

> 作者：Codex  
> 对象：`书籍/Brihat_Jataka_伐罗诃密希罗英译/ch001.txt`  
> 版本：N. Chidambaram Aiyar英译，1905 Revised and Enlarged Second Edition  
> 关联：Hermes洋侧八锚对验；本批补全文覆盖，不重复计文本见证。

## 一、版本与覆盖审计

- 当前文件SHA-256：`8395bdf7bb0783fd86319cff7471db46eb8c115eeb20ece85d6112c60a26b2fe`；PDF文本层页框 `p1-p294` **294/294连续**。
- 目录列导论、占星术语索引、正文28章及附录；本批以目录目标表与正文标题/页眉双重定位，**28/28章边界闭合**。
- “完整”只指当前1905第二版PDF的结构覆盖。序言明说第一版经修订、部分重写和扩充；译者原拟再加入Yoga补章与全书钥解，但因去世未完成。
- **第13章是明确提取缺口**：p178只见`CH. XIII`页眉，p179已经从章中段继续，章题和章首未进入当前文本层。故可定位该章存在，不能声称逐字完整。
- Chapter 28自述作者原列25章，编者说明实际28章，并称第16、17章由作者其他作品加入。全书不是单一无层积原文，必须区分作者核心、后加章、译注和附录。

## 二、功能簇

| 功能簇 | 章节 | 章数 | 字符数 | 摘要 |
|---|---:|---:|---:|---|
| 黄道与行星基础 | 1-2 | 2 | 34970 | 十二宫、Lagna、Hora、分度、行星属性与尊贵 |
| 动植物占 | 3 | 1 | 6445 | 从星位组合映射出生物类别与性状 |
| 受孕与出生 | 4-5 | 2 | 42025 | 受孕时、胎儿、出生地点/时间/形体条件 |
| 早夭寿命与时期 | 6-8 | 3 | 67519 | Balarishta、寿命算法、Dasa与Antardasa |
| Ashtakavarga | 9 | 1 | 24256 | 按行星参照累计宫位吉点 |
| 职业与财富来源 | 10 | 1 | 4729 | 第十宫及其Navamsa主星路由职业 |
| 王权与Yoga组合 | 11-15 | 5 | 72242 | Raja、Nabhasa、月、双星与出家Yoga |
| 宿宫相位与分盘落位 | 16-21 | 6 | 60668 | 月宿、行星入宫、相位、bhava与varga输出 |
| 杂项与凶性Yoga | 22-23 | 2 | 17617 | 跨宫组合和损害性配置 |
| 女性命盘专章 | 24 | 1 | 12207 | 把一般规则按性别角色重新筛选 |
| 死亡方式与后续 | 25 | 1 | 11701 | 第八宫/行星状态路由死因地点与身后状态 |
| 失盘复原 | 26 | 1 | 21427 | 从形体、事件和提问时刻反推受孕/出生参数 |
| Drekkana图像 | 27 | 1 | 11379 | 36个十度分区的图像化角色描述 |
| 结论与文本自述 | 28 | 1 | 3879 | 作者自列篇目、编者说明28章及后加章 |

14簇合计28章，闭合当前目录。

## 三、工程化功能合同

### 3.1 底盘输入

出生或受孕时刻、地点、Lagna、行星黄道位置、星座、宿和分盘构成基础状态。附录进一步提供Lagna Sphuta、本地时、斜升、均时差和Antardasa表，说明文本同时包含判读规则与计算辅助设施。

### 3.2 运算层

系统依次使用尊贵度、分盘、相位、宫位、Yoga组合、Ashtakavarga点数、Dasa/Antardasa时期和强弱条件；第26章甚至从身体特征、既往事件和提问时刻反推丢失的出生参数，属于逆向求解模块。

### 3.3 输出层

输出覆盖寿命、早夭、职业、财富、王权、婚姻、女性角色、出家、死因和失盘复原。它是`real-coupled astronomical base + tabular/semantic significator routing + time-lord activation`的混合系统。

## 四、文本层积对功能复原的影响

- 第16/17章虽然在当前书中可运行，但Chapter 28明示为后加，不能与作者自列核心篇目作同年代证据。
- 1905年译本含大量注释、比较引文与计算说明；可用于理解该英译本的运行方式，逐字历史主张仍需梵文校本和偈号复核。
- 第13章章首缺失意味着月Yoga模块无法在当前提取本上声称逐句闭合；索引保留缺口，不从后文补写。

## 五、与天干化曜的功能比较

《Brihat Jataka》明确具备行星事项角色、宫位、Yoga、Dasa和尊贵度，因此可作为行星significator/time-lord功能源。但其运行键是出生时地、真实/表列星位、Lagna和行星时期，不是中国式年干十键。

- 共享上位功能本身可能是同源、平行或表面相似；须以旺度、公式、昼夜方向、逐位表等任意细节锚裁决。
- Hermes已确认印度旺度与Dorotheus/波斯希腊支在日、木、土三位发生可鉴别分叉。本批登记该版本背景，不重做计票。
- 当前文本没有`年干→十曜→禄暗福耗`转换表，因此“Brihat Jataka直接生成天干化曜”判 **D**。
- 它可作为“真实星位功能框”对照源，但从此框到中国年干重键仍需连续传播/改写文本，判 **GAP**。

## 六、章节索引

| 章 | 目录题名 | 页框 | 提取状态 |
|---:|---|---:|---|
| 1 | Definitions and Elementary Principles (Zodiacal) | 37-51 | 无结构性缺口 |
| 2 | Definitions and Elementary Principles (Planetary) | 51-60 | 无结构性缺口 |
| 3 | Animal and Vegetable Horoscopy | 60-64 | 无结构性缺口 |
| 4 | Nishekakala or the Time of Conception | 64-76 | 无结构性缺口 |
| 5 | Matters connected with Birth Time | 76-91 | 无结构性缺口 |
| 6 | Balarishta or Early Death | 91-97 | 无结构性缺口 |
| 7 | Ayurdaya or Determination of Length of Life | 97-116 | 无结构性缺口 |
| 8 | Dasas and Antar-Dasas | 116-133 | 无结构性缺口 |
| 9 | Ashtaka-Vargas | 133-150 | 无结构性缺口 |
| 10 | Avocation | 150-153 | 无结构性缺口 |
| 11 | Raja Yogas or Birth of Kings | 153-162 | 无结构性缺口 |
| 12 | Nabhasa Yogas | 162-177 | 无结构性缺口 |
| 13 | Chandra or Lunar Yogas | 177-185 | 章题与章首疑未提取，仅由p178页眉定位 |
| 14 | Double Planetary Yogas | 185-198 | 无结构性缺口 |
| 15 | Ascetic Yogas | 198-200 | 无结构性缺口 |
| 16 | Nakshatras or Moon in the Asterisms | 200-204 | 无结构性缺口 |
| 17 | Moon in the Zodiacal Signs | 204-208 | 无结构性缺口 |
| 18 | Sun, Mars and Other Planets in Zodiacal Signs | 208-219 | 无结构性缺口 |
| 19 | Planetary Aspects | 219-225 | 无结构性缺口 |
| 20 | Planets in the Bhavas | 225-230 | 无结构性缺口 |
| 21 | Planets in Vargas | 230-235 | 无结构性缺口 |
| 22 | Miscellaneous Yogas | 235-238 | 无结构性缺口 |
| 23 | Malefic Yogas | 238-246 | 无结构性缺口 |
| 24 | Horoscopy of Women | 246-253 | 无结构性缺口 |
| 25 | Death | 253-260 | 无结构性缺口 |
| 26 | Lost Horoscopes | 260-273 | 无结构性缺口 |
| 27 | Drekkanas | 273-281 | 无结构性缺口 |
| 28 | Conclusion | 281-285 | 无结构性缺口 |

## 七、证据分级

- **A-（当前版本结构）**：294页连续，目录28章，正文28章边界闭合。
- **A（功能存在）**：黄道/行星/Lagna/分盘/相位/Ashtakavarga/Dasa/Yoga/失盘复原等模块可定位。
- **B+（整机模型）**：真实天文底盘＋事项角色＋时期激活。
- **D**：本书直接等于或直接生成中国年干化曜。
- **GAP**：第13章章首、梵文逐偈校勘、1905译注与古层精确分界、进入中国化曜的转换链。

## 八、产物

- `章节索引_20260829_BrihatJataka_codex.tsv`
- `功能簇表_20260829_BrihatJataka_codex.tsv`
- `版本层与缺口审计_20260829_BrihatJataka_codex.tsv`
- `关键词接口审计_20260829_BrihatJataka_codex.tsv`
- `工具/BrihatJataka完整蒸馏_codex.py`
