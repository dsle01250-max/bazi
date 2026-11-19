# P91 原始证据账｜量天尺120格的来源、同列一差与乙卯胃土十五
2026-11-19 [ChatGPT-Web]

W1 早本《事林广记》版本目录：元至顺西园精舍本、明1492詹氏进德精舍本 https://www.shuge.org/view/shi_lin_guang_ji/ 。本轮未读对应《起安命例》原页，witness_status=CATALOG_LOCATED。
W2 清雍正4年1726《钦定古今图书集成》第3150册=博物汇编艺术典第569及570卷，国家图书馆藏铜活字扫描81页，https://commons.wikimedia.org/wiki/File:NLC892-411999021002-92845_欽定古今圖書集成_第3150冊.pdf 。witness_status=SCAN_VOLUME_LOCATED_NOT_TARGET_IMAGE_READ。web.open原PDF报长度过限、container.download失败。维基文库569 https://zh.wikisource.org/wiki/欽定古今圖書集成/博物彙編/藝術典/第569卷 图部分仅「圖」占位，不是图格转录。
W3 《古今图书集成》567卷《张果星宗一·安命度法/定限度法》维基文库电子：https://zh.wikisource.org/zh-hant/欽定古今圖書集成/博物彙編/藝術典/第567卷；原文本含虚六→星五、女三→柳四、命星五十五岁/张十一十二十三二十岁等。witness_status=ELECTRONIC_TEXT。
W4 现代研究《七政四余》https://lhttjdr.github.io/calendar/docs/folk/qizheng §授时过宫度图，已从清原图转子丑巳午120个单元，同时解释目前合文和超宿宽歧义。本轮代码实际从其发表列表而非原扫描建四行，不当古人独立证。
W5 同系《星命溯源》乙卯生日较优句：
- https://zh.wikisource.org/wiki/Page:Gujin_Tushu_Jicheng,_Volume_468_(1700-1725).djvu/103 古图页有对应索引，但电子文字标未校对；页面录文：乙卯九月十四日戌亥时生人，胃土十五度坐命，戌亥时胃气尽，又入昴初；
- https://tianjihq.com/en/learn/books/zhangguo-xingzong/147 同句「胃土十五度」，文本谱系相通，不以网站数当独立见证；
- https://www.shidianguji.com/book/SK1603/chapter/1jupab3rh9xrq 电子OCR「胃，十一、十四五」；
- https://c.cnkgraph.com/eBooks/四庫/星命溯源/卷四~卷五.pdf 自动文本「戊亥」「卯初」，本轮PDF截图因Timeout失败；不算原纸校字。
witness_status=CONFLICTING_OCR_SAME_TEXT_FAMILY; preferred electronic reading 胃土十五度, scan glyph not confirmed; birth year not unique, birthplace missing.
W6 计算 stdlib P91程序（内容见实验/历推P91_过宫120格与命度一列差负控_chatgpt.py）：四宫120 entries / 始终30；二条安命对照同时+1/0 shift; 6条童限示例五通过一失败；末列一位溢出使「全域+1」未定义。mechanical_status=E1_PASS_WITH_NEGATIVE_CONTROL, not E3.
