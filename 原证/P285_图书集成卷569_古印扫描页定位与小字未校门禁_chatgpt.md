# P285原始书影定位与图格核读审计（2026-11-24）
## 原印书影已经可定位，图格逐字读数仍待校
1. 清内府雍正四年(1726)铜活字本、国图第3150册，图书集成艺术典卷569、570： https://commons.wikimedia.org/wiki/File:NLC892-411999021002-92845_欽定古今圖書集成_第3150冊.pdf 。全册81页23.59 MB，当前web单次PDF报文件过大不可截图；**不可假称已用PDF web screenshot成功**。
2. 另见公共阅览单页 DJVU 第468册卷569扫描页`Page:Gujin Tushu Jicheng, Volume 468 (1700-1725).djvu/45`，**当前已真正在web中打开其1920像素原印缩图并视觉识别到中部密集横列宫度表**，原版书影链接 https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_468_(1700-1725).djvu/45 。前一页44还有星命图，第46页有逐年行度、47页有命度类图；本轮不声称从扫描图中独立准确读出任一120条细字，故`S1_SOURCE_PAGE_LOCATED=1` `S1_FINE_CELL_DOUBLE_READ=0`，`COMPLETE_360_ORIGINAL_CHART=0`。
3. 现代独立研究者公开读图的子/丑/巳/午4宫120格，提供清楚连续列序和存疑字形：https://lhttjdr.github.io/calendar/docs/folk/qizheng#授时过宫度图 。**该120格始终标为SECONDARY_TRANSCRIPTION**，不能因为已经看过整页原书影就自动升级120格S1。
4. 本轮保存360格覆盖CSV：仅4宫120格带“SECONDARY_TRANSCRIPTION_NOT_S1_CELL_CHECKED”，其余8宫240格每个明确填UNKNOWN，不作元史重建预测充作原本。所有30列一度到三十度方向，经转录子宫第1列危11、第30列女2；午宫第1列张14、第30列柳4，列序与升序黄经相反。
5. PDF的唯一web.open尝试因24MB上限失败；由于**直接分析的是Wikimedia的DJVU转出的JPG原页**，而非PDF内容，不得将PDF截图成功写入S1验收。PDF来源及DJVU原页确属不同数字资源，精确原版版本互异尚待核对。
