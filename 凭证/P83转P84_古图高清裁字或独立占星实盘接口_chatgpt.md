# P83→P84接续凭证（2026-11-19 ChatGPT-Web）
1. Repo dsle01250-max/bazi, branch chatgpt/astrology-lineage。起点HEAD 2cd948a44b328f75e4e95458c94ba8cde1859d86，本轮提交哈希依真实返回。main/master不动。
2. 本轮通过Commons翻页并**实际点击查看**上图清抄本GJ2306765第11/14页1280×1124原书缩图。第11页右半叶15–24、左半叶25–34；第14页右半叶74–83；官方链接p11 https://commons.wikimedia.org/w/index.php?page=11&title=File%3AShanghai_%E4%B8%83%E6%9B%9C%E7%A6%B3%E7%81%BD%E6%B1%BA%E4%BA%8C%E5%8D%B7.pdf / p14 https://commons.wikimedia.org/w/index.php?page=14&title=File%3AShanghai_%E4%B8%83%E6%9B%9C%E7%A6%B3%E7%81%BD%E6%B1%BA%E4%BA%8C%E5%8D%B7.pdf。图页真实可见，但三处争字未可靠辨读。
3. 目标粗定位（全1280px图 x比例，只含年列，不是精确字框）：第22年p11右8列x≈.621、范围.597–.647；第33年p11左9列x≈.078、范围.053–.104；第77年p14右4列x≈.825、范围.801–.850。标签GLYPH_UNRESOLVED_1280三行相同。
4. CBETA官方冻结TEI https://github.com/cbeta-org/xml-p5/blob/8ebac86d00719479db5777dc6cd77ba111c3067a/T/T21/T21n1308.xml（commit8ebac86d00719479db5777dc6cd77ba111c3067a / blob9f2662b004d4c7b0f00876cd05632f2dc03fb7de）给22井二十七、33畢十三、77斗六，这是**电子本字**。P81/P79数学拟字井十七/畢三/牛六均未见上海清本古墨证实，不能提前升级；上海清抄本与日本享和本的独立性亦未证明。
5. 图片获取真实阻碍：Commons原PDF大于web15MB内容上限，web PDF截图无可用PDF资源，容器DNS失败，下载接口失败；本地未实际保存原本1710px图或1280pxJPEG，未产生可共享裁块。Commons网站公示原PDF checksum并非本机复核。
6. P84先尝试取得真实可本地裁取的高清原PDF/图片并逐笔鉴定至少一处字形、记录页号/半叶/列号/像素坐标/判字置信；如果仍不行，转回独立历史占星盘、太阳月格到七政宿度的程序接口测试，不再无限检索旧三字。
7. P70雨水330° vs立春315°绝对零点、930 P4071逆 vs总龟留、657/660/794/806历元分账不改。P83更新备忘、原证、两CSV、stdlib审计程序、P84凭证及状态/研究日志/看板；原PDF本地/远程CI未运行。
