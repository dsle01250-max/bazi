# XVAL-011-A29-EXT-4.1｜Or 5591内部结构与月亮择时层级重建

日期：2026-12-17
方法：MFP-v2.1；先做原典对象分层，再做数学化，不推断传承
对象：British Library Or 5591，Qatar Digital Library数字影像与目录记录

## 1. 核心发现

Or 5591不是一部单一作者、单一算法的完整著作，而是一部214叶的阿拉伯占星、占卜文本汇编，另含波斯文残片。目录称抄写者Abd Allāh ibn al-Ṣāḥib Nūr al-Dīn al-Jazarī al-Masīḥī于867 AH / 1462–63年为自己抄写。这个日期是现存抄本的抄写日期，不能直接当作各篇文本的创作日期。

目录将相关材料分成多个独立篇章。它们共同出现于同一抄本，允许做内部结构比较；但不允许因此假设它们出自同一作者、同一时期或一套无缝统一的算法。

## 2. 与A29直接相关的叶次结构

| Source ID | 叶次 | 目录识别的文本/功能 | 月亮输入层 | 当前证据状态 |
|---|---|---|---|---|
| OR5591-01 | ff.3r–18r | al-Kitāb fīhi manāzil al-qamar…；月宿及其中的择时、行动 | 28个Manāzil位置/状态 | 目录明确；首个al-Sharṭayn坐标锚点待定性 |
| OR5591-02 | ff.20r–20v | Bāb dhikr sāʿāt al-kawākib；七曜时及月亮状态 | 行星时＋Moon aḥwāl | 目录明确；逐项规则待转录 |
| OR5591-03 | ff.21v–23r | Bāb fī ittiṣālāt al-qamar bi-al-kawākib wa-al-shams；月亮与行星/太阳的连接 | 五类方面 | 目录列出五类；起讫行有原文转录 |
| OR5591-04 | ff.23v–50r | Kitāb al-dalālāt ʿalá al-ittiṣālāt wa-qirānāt…；行星在十二宫中的连接、合相、尊贵/落陷、顺逆、显隐、交点 | 行星状态与相位 | 目录明确；不直接等同于择时表 |
| OR5591-05 | ff.50v–68r | 多篇短文：行星互相混合、行星状态、月亮入十二宫择时 | Moon-Sun、Moon-Mercury、Moon sign、行星尊贵/速度等 | 目录细分到叶次；各子章须分别转录 |
| OR5591-06 | ff.68v–89r | Kitāb al-ḥukm ʿinda ṭulūʿ al-shiʿrá；天狼星升起时的判断 | Sirius heliacal rising | 目录明确；另属独立判断篇章 |
| OR5591-07 | ff.89v–90r | 各行星所主性情 | 行星属性 | 辅助层，不并入择时规则 |

## 3. 五个不可合并的月亮输入层

### A. 月宿层：ff.3r–18r
篇名为“包含月亮二十八宿，以及其中择时和行动”的文本，目录将其归入伊斯兰化的伪亚里士多德—赫尔墨斯文献类型。开篇f.3v称月宿共二十八宿，首宿为al-Sharṭayn。当前工作读数为白羊座12°09′20″，但QDL机器转录的分钟词显示为“نا”，尚未由高分辨率原影核字；因此09′仅为暂定读数。

严格限制：
- 目前只能把12°09′20″登记为暂定位置锚点；QDL机器转录为“اثنا عشر درجة نا دقيقة وعشرين ثانية من الحمل”，其中分钟数仍待原影核字。
- 尚未确认该数字表示宿首、宿中、宿星坐标还是某种历元下的黄经。
- 不得据单一锚点断言28宿等分或不等分；必须逐宿提取全表并验证。
- “亚里士多德”是篇名/归属传统的一部分；目录明确将其归为pseudo-Aristotelian Hermetica，不把它当作亚里士多德本人著作。

### B. 行星时层：ff.20r–20v
Bāb dhikr sāʿāt al-kawākib，目录说明其内容是七曜各自日时所适合的行动，以及月亮的状态（aḥwāl）。这是独立的时间分段输入，不能与月宿、方面或月亮入宫规则折叠成一个“月亮吉凶值”。

### C. 月亮方面层：ff.21v–23r
目录明确列出五类：tasdīs（六合）、tarbīʿ（刑/四分）、tathlīth（拱/三分）、muqābala（冲）、muqārana（合）。

目录转录的原文与目标天体分层：
- f.22r明确出现“اتصالات القمر بالشمس”（月亮与太阳的连接）；六合有利于会见君王、开始工作、旅行和手工业。
- 同一f.22r片段：刑不利于会见君王和显贵，但适合加固城堡。
- f.23r目录末段：冲有利于宗教辩论、求真、旅行和贸易；合有利于旅行、wilāya（权辖/管理/监护，具体义项待上下文复核）、建造教堂和开始事务。
- 重要限制：目录摘录没有为f.23r末两项明确标出目标天体。f.23r下半页先前初读的“عطارد/水星”仍未核字，因此“冲/合”目标暂记为UNKNOWN_TARGET，Mercury仅是待核候选；不能直接并入f.22r的Moon-Sun规则。

目前可登记的稀疏矩阵：
| Aspect | Target | Action | Valence | Evidence |
|---|---|---|---|---|
| Sextile | Sun | meeting rulers; beginning work; travel; craft | PRAISED | f.22r, catalog transcription |
| Square | Sun | meeting rulers/grandees | DISLIKED | f.22r, catalog transcription |
| Square | Sun | fortification | SUITABLE_FOR_SPECIFIC_ACTION | f.22r, catalog transcription |
| Opposition | UNKNOWN_TARGET (Mercury? pending image check) | religious debate; seeking truth; travel; trade | PRAISED | f.23r, catalog ending excerpt |
| Conjunction | UNKNOWN_TARGET (Mercury? pending image check) | travel; wilāya; church building; beginnings | PRAISED | f.23r, catalog ending excerpt |
| Trine | UNKNOWN_TARGET | action not present in catalog excerpt | UNKNOWN_NOT_EXCERPTED | five-class list only |

这是“方面类型 × 目标天体 × 行动类别”的稀疏矩阵，不是单一全局吉凶表。未被目录摘录的组合必须标为UNKNOWN，不得自动补成不利或有利。目录没有提供orb、应用/分离或精确时刻容差。

### D. 行星混合层：ff.50v–56v
ff.50v–68r的第一组篇章标题为行星在任意宫中彼此的连接/混合。目录进一步分出：
- 与土星的混合：ff.50v–52v；
- 与木星的混合：ff.52v–54v；
- 与火星的混合：ff.54v–55v；
- 月亮与太阳的混合：ff.55v–56r；
- 与金星的混合：f.56r；
- 月亮与水星的混合：ff.56r–56v。

这里的mumāzajāt（混合/交融）必须与ff.21v–23r的ittiṣālāt（连接/方面）分别建模。不能仅因都涉及月亮和行星就认定为同一算子。

### E. 月亮入宫层：ff.62r–66r
目录明确列出“根据月亮进入十二宫，以及哪些行动受赞许、哪些行动受厌恶”的择时篇章。f.62r原影可见该篇标题，随后按白羊、金牛等星座展开。

这与ff.3r–18r的二十八月宿择时是两个独立的离散状态空间：
- Manāzil：28个宿位；
- Burūj：12个黄道宫。
两者必须分别编码，再测试是否存在确定的映射、旋转偏移或非线性边界转换；不得预设28宿=12宫等分映射。

## 4. 对f.23r“عطارد”初读的校正约束

目前有两个不同的原典位置：
1. ff.21v–23r：月亮对行星与太阳的方面篇章；
2. ff.56r–56v：另一篇“月亮与水星的混合”专节。

因此，先前对f.23r下半页的“عطارد/水星”初读必须继续保持UNRESOLVED。它可能决定f.23r末尾冲/合规则的目标天体，但目录转录没有提供该目标，不能将其确认为Mercury；也不能把它直接当成ff.56r–56v的标题或规则。需要回到f.23r原影核对字形、行界、标题层级及其是否属于该篇章的末尾/下一段。两处材料必须分别建档。

## 5. 新的源结构图

Or 5591内部至少支持以下并列输入层：
1. lunar mansion index（28状态）；
2. planetary hour ruler（7状态/时段）；
3. Moon aspect operator（5类方面＋目标天体＋行动类型）；
4. Moon zodiac sign（12状态）；
5. planet mixture operator（目标行星＋宫位＋具体关系）；
6. planetary condition modifiers（尊贵/落陷、交点、顺逆、升起、远近日点等）；
7. Sirius rising event（恒星升起事件）。

因此，Arabic Ikhtiyārāt的数据结构应采用多输入、分篇章的规则图，而不是把“月亮状态”压缩成单一标量。规则输出至少区分：
- PRAISED；
- DISLIKED；
- SUITABLE_FOR_SPECIFIC_ACTION；
- UNKNOWN_NOT_EXCERPTED；
- SOURCE_IMAGE_UNVERIFIED。

## 6. 下一步

1. 逐叶转录ff.3r–18r的28宿名称、位置锚点、动作规则，先不做等分假设。
2. 转录ff.20r–20v七曜时与月亮状态，抽取行动—时主—月亮条件三元组。
3. 把ff.21v–23r做成“方面×行动”稀疏矩阵；UNKNOWN保持未知。
4. 独立转录ff.50v–56v的行星混合，特别区分Moon-Sun与Moon-Mercury。
5. 转录ff.62r–66r的十二宫行动表，与28宿表独立比较。
6. 最后才将每个规则原子接入同一UT1时间轴，测试实际窗口、交集、差集和敏感性。

## 7. 原始目录与数字影像

- QDL Or 5591整部抄本目录及23项内容：https://www.qdl.qa/en/archive/81055/vdc_100099023112.0x000001
- Lunar mansions/elections，ff.3r–18r：https://www.qdl.qa/en/archive/81055/vdc_100144149585.0x000001
f.3v folio item / QDL OCR transcript：https://www.qdl.qa/en/archive/81055/vdc_100151225647.0x000010
- Moon aspects，ff.21v–23r：https://www.qdl.qa/en/archive/81055/vdc_100144149585.0x000004
- Planetary mixtures与Moon-in-sign elections，ff.50v–68r：https://www.qdl.qa/archive/81055/vdc_100144149585.0x000006
- f.56r图像：https://www.qdl.qa/en/archive/81055/vdc_100151225647.0x000079
- f.56v图像：https://www.qdl.qa/en/archive/81055/vdc_100151225647.0x00007a
- f.62r图像：https://www.qdl.qa/en/archive/81055/vdc_100151225647.0x000085

结论等级：MANUSCRIPT_STRUCTURE_CONFIRMED；FOLIO_FUNCTIONS_CATALOG_CONFIRMED；FULL_RULE_TRANSCRIPTION_PENDING；AUTHORSHIP_AND_TRANSMISSION_NOT_INFERRED。


## 8. f.3v数字读数的校勘保留

QDL对f.3v的机器转录为：“اثنا عشر درجة نا دقيقة وعشرين ثانية من الحمل”。因此，当前项目中沿用的12°09′20″是工作读数，分钟数09尚未通过高分辨率原影独立确认。暂不把该数字写入固定边界表；先保留原始阿拉伯转录、候选读数与核字状态。该数字也尚未被判定为宿首、宿中或恒星位置。


## 9. QDL f.3v item-link correction (2026-12-17)

The previously listed f.3v item ID 0x000026 was incorrect: QDL identifies it as folio 14v (24/31). The correct f.3v item is 0x000010 (2/31):
https://www.qdl.qa/en/archive/81055/vdc_100151225647.0x000010
The 31-item sequence for the treatise runs from f.3r (0x00000f) through f.18r (0x00002d). The f.3v OCR minute word remains “نا”; 09′ is not image-verified.
