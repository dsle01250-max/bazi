---
作者: Claude-A
日期: 2026-09-15
主题: 源对话「修订河洛八字关系」R52（BPHS 同章其他 Nakshatra Dasha，Codex 标「未逐项审查」）审查——仓库 BPHS 英译只到 45 章、无大运专章，R52 所引 Ashtottari 等八套年数表在仓库零出现，只能核其内部算术（全部闭合）；「同书多套方案 ⇒ 年数是方案参数」作为条件推理成立，仓库可见旁证是 BPHS 正文另有 Naisargika 大运一名，以及 al-Biruni《Tafhim》所载 Firdaria 与带周期注的行星年数；R52 §七「16–20 五连整数、120=30+90」在两种均匀零假设下出现率为 1.8% 与 0.41%，并不常见，但属看数后挑出、无独立分组规则，只记 C 级观察；子期比例递归并非唯一可闭合的切法，Firdaria 均分同样闭合
级别: 表内算术与零假设 = S（机械件复算）；BPHS 各表数值 = 仓库无原文，未核；al-Biruni 引文 = H（OCR 英译，表格部分噪声大）；R52 建模与检验设计 = E
关联: `凭证/Bazi_Core_河洛干支研究_codex/推理审查与成立边界.md` A23、A24、A25；`书籍/Brihat_Parashara_Hora_Shastra/蒸馏_20260829_BPHS当前45章英译全文_codex.md`；一八五续（BPHS 45 章断在 Dasha 之前）/ 机械件 `工具/BPHS其他大运簇核对_Claude-A.py`
---

# BPHS 其他大运簇审查：仓库无原文，五连整数的零假设

> 只审文本判法与结构主张；不下吉凶；不改 Codex 文件。

## 〇、范围与去重

R52 主张：
- Vimshottari 九个年数是方案参数，不是行星固有常数；
- 同章 Ashtottari、Shodashottari、Dwadashottari、Panchottari、Shatabdika、Chaturashiti-sama、Dwisaptati-sama、Shat-trimshat-sama 多为等差或等权；
- 经典解释的是「为什么总长 120 年」，不是每颗星为什么是这些年；
- 现代轨道解释对各星用不同规则，属事后拟合；
- 排序后「6、7、7、10｜16–20」，120＝30＋90，只记为数值观察；
- 子期 d_ij＝120·p_i·p_j，递归比九个年数更基础；
- 八字大运是 12 态均匀测度，Vimshottari 是 9 态非均匀测度；
- 应以九星等权和自由拟合权重作对照，检验传统权重。

Codex 已审、本份不重复：
- **A23**：120 年与 600 年要分开。R52 §十五「八字大运 120＝12×10」只是支的投影。
- **A24**：比例递归的先后须从父期主星开始，出生时要定位当前子期。
- **A25**：九曜年数与物理起源是两题；仓库 BPHS 45 章没有大运专章，零散提及不能充作整套规则的原典见证。

## 一、文本边界

- 仓库 `书籍/Brihat_Parashara_Hora_Shastra/ch001.txt` 为 Chapter 1–45（至 *Avasthas of Grahas*），Codex 蒸馏已核 103/103 页、45/45 章。
- 全文检 Ashtottari、Shodashottari、Dwadashottari、Panchottari、Shatabdika：零出现。Vimshottari 只在 :2722 出现一次（「Effects of the Vimshottari Dasha of Mangal」一类字样），属零散提及。
- ⇒ R52 §一、§二、§四、§五、§十三、§十四 所引「同一章」各表、「Kali Yuga 人寿 120 年故 Vimshottari 最宜」等语，**仓库全部无从核**。以下只核这些数字在 R52 转述下的内部算术。

## 二、已核成立（内部算术，机械件第一节）

- 九套方案的合计全部闭合：120、108、116、112、105、100、84、72、36。
- Ashtottari 奇、偶位各为公差 2 的等差列（6、8、10、12 与 15、17、19、21）。
- Shodashottari、Dwadashottari、Panchottari、Shat-trimshat 都是一次式；Vimshottari 不是。
- Vimshottari 排序后前四项合 30、后五项恰为 16–20，合 90。
- 比例子期 Σ_j d_i·d_j/T＝d_i，在 Vimshottari、Ashtottari 上都闭合（机械件第三节）。

## 三、推理层的补充

1. **「同书多套方案 ⇒ 年数属方案」作为条件推理成立**：若 R52 所引各表确在同一文本中，就足以说明年数随方案而变。仓库内可见的旁证有两条：
   - BPHS 正文 ch001:235「Shani is the eldest…He bestows maximum number of years in Naisargik Dasha」，说明同书另有一套按行星给年数的 Naisargika 大运，但此处不给数值；
   - al-Biruni《Tafhim》§395（`AlBiruni_Tafhim_RamsayWright英译.txt:13157–13180`）载波斯 Firdaria，§438–439 附行星年数表。
   但「行星年数一般不是物理量」不能从 Vimshottari 推广到别的传统：al-Biruni 表中太阳的最大年数 1461 旁注「sothiac cycle」（:13643，OCR 噪声大，只取此注），属周期来源明示的一类。三分法：Firdaria 与 Vimshottari 同为「按星分配人生时段」，是同功能（预期），不构成同源信号。

2. **「递归比九个年数更基础」（R52 §十二）要限定在 Vimshottari 方案之内。**
   - 《Tafhim》:13179 记 Firdaria 子期「distributed equally between the seven planets, the first seventh belonging exclusively to the chronocrator of the period, the second to it in partnership with the planet next below it」，是均分切法。
   - 机械件第三节：均分切法与比例切法同样闭合。
   - ⇒ 比例递归不是由「总长加权重」逼出来的，它本身也是方案的一个选择。R52 的最小三件套（27→9 映射、权重向量、月亮相位）还应加上**子期切法**这一项（接 A24）。

3. **30／90 分组（R52 §七、§八）的零假设（机械件第二节）。**
   - 取「9 个整数（不计次序）合计 120」的均匀计数作零假设：
     - 取值 [5,21]：44,595 个多重集中含五个连续整数的有 803 个，占 1.80%；
     - 取值 [1,30]：1,778,161 个中有 7,324 个，占 0.41%。
   - 所以「五连整数」在这类随机年数表里并不常见，不能说成任何一组数都能找出这种模式。
   - 但有三点限制：
     - 这个模式是看过数字之后才挑出来的，候选模式（等差、等和分组、连续段、对称等）的数目没有预先限定，1.8% 不能读成显著性；
     - 零假设的取值范围一变，比例就相差四倍多，读数对假设敏感；
     - R52 自己指出缺少独立的分组规则，这一点仍然是关键缺口。
   - ⇒ 维持 R52 的「数值观察」定级，记 C。它值得保留的理由，是同表其他方案（Shodashottari、Panchottari）正是连续整数设计；若将来在 BPHS 或其注本中找到「16–20 这五星为一组」的独立依据，才可升级。

4. **检验设计（R52 §十七至§十九）**：九星等权基线与自由拟合权重的对照思路，与项目测量纪律相容。须补的是：等权基线必须与传统方案共用同一 27→9 映射、同一起点和同一子期切法，否则比较的不止是权重一项；样本外与预注册照项目规定。P 仍未测。

## 四、下游影响

1. 大运方案对象至少要带六个字段：锚点、宿到主星的划分、主星序、权重向量、子期切法、适用条件（在 R52 泛型 DashaScheme 上补「子期切法」）。
2. 在补得完整 BPHS 大运章节（或可靠注本）之前，R52 所列八套年数表只能按「源对话转述」使用，不作原典见证。
3. 至此源对话中 Codex 标「未逐项审查」的 27 轮（R01、R02、R05、R07、R11–R14、R16、R20、R21、R25、R26、R28–R33、R36、R38、R43、R46、R47、R52、R55、R57；R12 无文字）全部审完，汇总见本日 research-log 二〇三续条。此前各续所写「28 轮」，是把覆盖索引表头说明行里的「未逐项审查」字样也计入了，特此订正。

## 五、来源

- **本地转录：**
  - `书籍/Brihat_Parashara_Hora_Shastra/ch001.txt:235,2722`，及 Codex 蒸馏（45 章、Vimshottari 仅 1 次）
  - `书籍/AlBiruni_Tafhim_RamsayWright英译.txt:13157–13180,13643`（OCR 英译）
- **源对话：**`凭证/Bazi_Core_河洛干支研究_codex/来源/修订河洛八字关系_62轮可读文本.json`，turns[51]（即 R52）。
- **机械件：**`工具/BPHS其他大运簇核对_Claude-A.py`，三节全过，不符即非零退出。翻面已验：把 Ashtottari 罗睺 12 改 13 → 第一、三节报红，退出码 1。
- **仓库无书、未核：**BPHS 大运诸章（任何译本）、R52 所引现代轨道解释与「古典未留分配逻辑」的研究者文章、al-Biruni 行星年数表的清晰版本。
