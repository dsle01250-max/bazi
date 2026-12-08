# 《景祐六壬神定经》十卷影本与文字平行见证

作者：Codex，2026-12-08。立项于 `chatgpt/astrology-lineage@1c55a81d345f5f1f0a43e7cc69a2e6ca4746707a`（GZ904）；工作独立于 GZ905。此目录不替换旧二卷 [目录](../_目录.md)、`ch002.txt`、`ch003.txt` 或 Hermes 蒸馏。

## 版本报告

- **影本 `ms-29fc7660`**：321 个 PDF 页、25,284,875 字节，无可提取文字层。第一页正题及宋仁宗御序，非独立现代封面；p004 起卷一目录。卷一至卷十的目录及正文起处均定位；p321 明题「六壬神定經卷之十終」。卷帙齐全，不等于逐叶无缺。p108/p155/p244/p290/p321 有结束题记或卷端；其余以最后正文页及后继卷题定位，不假称均见「終」。p001 底色重，p321 左半大面积污损；p269 图首裁缺，p270 是相关局部补摄。图像流精确重复检查见进度 JSON，不能由无同哈希推出无同页、无脱乱。
- **王颉内证**：影本 p156 左至 p157 右题《景祐六壬神定經下篇敘》；称旧十卷「分為上下二篇仍十卷」，下篇五至十卷「共一百四十六占」，末署嘉靖十二年癸巳秋九月四日、王頡。可以说此影本保存了王颉的抄录叙文，不可以说此件一定是王颉亲笔、或一定就是上海图书馆所藏的那一件。[2015 校订本书讯](https://www.xinyi.hk/goods-7071.html)称取上图王颉本；[书格讨论](https://www.shuge.org/meet/topic/32655/)对所分享影本提出非上图及可能浙图等异说，未对得本附件与其文件字节或馆藏图版。[袁明嶸2011，印173](https://nclfile.ncl.edu.tw/files/201511/4af40c23-131f-454d-b132-6108833152dd.pdf#page=14)转载1935十卷明抄书志，不能指认这件。须拿馆方记录、叙文笔迹、藏印、卷端及p061次客序列对页，不凭文件名或同署名定藏所。
- **文字 `ty-1b12eda0`**：14 页、266,707 字节，WPS 文字层齐，开头「六壬神定经 上卷」，仅相当于影本卷一、二正文的一部分；末尽内外战段，无卷三至十。元数据标题误作《大六壬苗公射覆鬼撮脚》，正文不是此书；该误题与同名合刻题名相容，不能据此指认底本。[CiNii 1939目录](https://ci.nii.ac.jp/ncid/BA62756950?l=en)确分神定经二卷和另书，GZ900既核赵系/商务读法。文字版次客枚举较接近GZ900所核二卷线，仍只作系统候选，不认定具体印本，不认定是本附件影录。文字遗漏与疑字（如 `□`、`祟天历`）保留在原始层。

## 存储、定位与查找

- [源文件哈希与元数据](manifest.json)。原附件不提交，机器上的校验副本在 `C:\Users\lida\Documents\ChatGPT\命理研究\external-assets\bazi\shendingjing-20261208`。在别的设备按哈希指定自己的 `--asset-root`，Git 的文件不能替代 PDF。`ms-29fc7660:p257:L` 指影本PDF第257页左半，`ty-1b12eda0:p013:l001` 指文字版PDF第13页提取文本首行。`box_1000` 为渲染图左上原点、宽高千分位；原书题记没有核到的叶码在 [页表](page-map.jsonl) 留 `null`。
- [十卷卷帙、精选篇目、引书、算法、图表、原例、异文与粗对照](anchors.json) 是可追加的人工索引；`body` 和 `toc` 是扫描页闭区间，可以同页左右分栏。上篇、下篇编号彼此独立，不把 146 占当成已核146个自然人实占或全部算例。原图可从 PDF 加区域定位；另附 [卷九局部式图](witness-S08.png)、[卷八关键字样](witness-S09.png)，都只是衍生切块。
- [文字版分篇坐标](typed-sections.json)及 `typed-pages/`、`typed-sections/`、`typed-volumes/` 分开。页是 PDF 直接提取；分篇按识别出的标题派生、不能代替原页，`parallel-vXX` 是影本分卷对照标签，不是文字版自称的卷序。`manuscript-ocr.jsonl` 是独立 OCR：每页有引擎读出的列及千分位，竖排图表、小注、卷名和干支均可能误读。**OCR可用于找页，不可作原文、版本或“未出现”的证据。** `search-normalized.jsonl` 只供检索，去空白并作小表字形归并；人工释读和异文另放 `anchors.json`/原始证据，不反写上述层。
- [词汇索引](term-index.json)和 [导入时进度基线](progress.json)。**十卷未逐篇精读，整页全文校勘仍为零**，也未完成全书算法、人名/引书或算例索引。空 OCR 命中不作负证。

## 逐篇核读进度

- **SJ-V01-A**：[影本校录](逐篇核读/v01-a/影本校录.md)｜[精读与三见证校勘](逐篇核读/v01-a/精读与校勘.md)｜[机器证据、异文和进度](逐篇核读/v01-a/证据索引.json)｜[实跑](逐篇核读/v01-a/actual-output.json)。卷一前六篇读毕；卷二只取局部〈造式〉〈用式〉验证取址，不计精读。1939 排印参校件与两份用户源件同目录外存；其哈希和公开来源见本批机器证据。
- **SJ-V01-B**：[校录](逐篇核读/v01-b/影本校录.md)｜[精读与校勘](逐篇核读/v01-b/精读与校勘.md)｜[机器证据、异文和进度](逐篇核读/v01-b/证据索引.json)｜[实跑](逐篇核读/v01-b/actual-output.json)。卷一第七、八篇已读；卷十 p315 射覆用神旺衰取色，另见直接配干色与冬木反例。后卷均为位点核查，不计逐卷精读。
- **SJ-V01-C**：[校录及跨卷摘窗](逐篇核读/v01-c/影本校录.md)｜[精读与校勘](逐篇核读/v01-c/精读与校勘.md)｜[机器证据、异文与进度](逐篇核读/v01-c/证据索引.json)｜[实跑](逐篇核读/v01-c/actual-output.json)。卷一第九、十篇已读，复装五性与卷三三条教学例，卷三两例四课和三传与明列相合。
- **SJ-V01-D**：[校录](逐篇核读/v01-d/影本校录.md)｜[精读与校勘](逐篇核读/v01-d/精读与校勘.md)｜[机器证据、异文与进度](逐篇核读/v01-d/证据索引.json)｜[实跑](逐篇核读/v01-d/actual-output.json)。卷一第十一、十二篇已读；六情保留支级差别，卷六三宫酒条按四仲归组，不能仅凭玉堂确定味道。
- **SJ-V01-E**：[校录](逐篇核读/v01-e/影本校录.md)｜[精读与校勘](逐篇核读/v01-e/精读与校勘.md)｜[机器证据、异文与进度](逐篇核读/v01-e/证据索引.json)｜[实跑](逐篇核读/v01-e/actual-output.json)。卷一第十三、十四篇已读；四门同方异文，分开人体朝暮、地盘四隅与两盘对齐。复用占宅例反证把转身当成换正时。
- **SJ-V01-F**：[校录](逐篇核读/v01-f/影本校录.md)｜[精读与校勘](逐篇核读/v01-f/精读与校勘.md)｜[机器证据、异文与进度](逐篇核读/v01-f/证据索引.json)｜[实跑](逐篇核读/v01-f/actual-output.json)。读毕〈釋德〉；同盘两个加临锁定偏移，原例发用申不变，德改伤害判断，保留影本卯乙异读。
- 下批从影本 p029:R〈釋刑第十六〉开始。接续见 [SJ-V01-F 凭证](../../../凭证/神定经释德与卯乙取址接续_20261208_codex.md)。

检索示例（项目根目录；Python 3.10+，仅重建时需要 `pypdf`，OCR 另需 Poppler、Pillow 和模型）：

```powershell
$book = '书籍/景祐六壬神定经/十卷影本_codex'
python -X utf8 工具/shendingjing_intake_codex.py check $book
python -X utf8 工具/shendingjing_intake_codex.py search $book '逐歲推進' --field functions
python -X utf8 工具/shendingjing_intake_codex.py search $book '靈轄經'
python -X utf8 实验/神定经刚柔取址与脱申负控_codex.py "$book/逐篇核读/v01-a/证据索引.json"
python -X utf8 实验/神定经五色与旺衰取色_codex.py "$book/逐篇核读/v01-b/证据索引.json"
python -X utf8 实验/神定经五性原例四课复装_codex.py "$book/逐篇核读/v01-c/证据索引.json"
python -X utf8 实验/神定经六情与三宫酒味_codex.py "$book/逐篇核读/v01-d/证据索引.json"
python -X utf8 实验/神定经四门坐标与朝暮负控_codex.py "$book/逐篇核读/v01-e/证据索引.json"
python -X utf8 实验/神定经德神后置与卯乙取址_codex.py "$book/逐篇核读/v01-f/证据索引.json"
python -X utf8 工具/shendingjing_intake_codex.py build --asset-root $env:BAZI_SHENDINGJING_ROOT --ocr "$book/manuscript-ocr.jsonl" --anchors "$book/anchors.json" --out $book
```

复建 OCR 可使用 `工具/shendingjing_ocr_codex.py`，模型为 [Tesseract 官方繁体竖排 fast 模型](https://github.com/tesseract-ocr/tessdata_fast/blob/main/chi_tra_vert.traineddata)，实际模型哈希、引擎版本见输出首行。较差字样须重看原图，不因提高 OCR 覆盖率提高证据等级。

旧研究复用：GZ900 行年与十二客相对坐标，GZ901 日本《神枢灵辖》及《金匮》异读，GZ902 七舍与七爻层级，GZ903 海曲九舍，GZ904 北大〈节〉双锚；另参 P39/P40/P41 宋月将宿度，GZ469 敦煌男性小运以及旧二卷蒸馏。此次新增的页码、原句、两次实算及续读位置见 [接续凭证](../../../凭证/神定经十卷影本接续_20261208_codex.md)。
