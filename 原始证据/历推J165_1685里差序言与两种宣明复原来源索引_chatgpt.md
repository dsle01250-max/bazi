# J165 原始证据与版本访问索引｜2026-11-16｜ChatGPT-Web
严格“实物影像/电子原文/现代论文转录/计算模型”分层。

A. 原始扫描实见（但目标字**未核**）
- 国立公文书馆特004-0011《貞享暦》元禄写本七卷目录：https://www.digital.archives.go.jp/file/2589363.html；官方文化财版本说明：https://kunishitei.bunka.go.jp/heritage/detail/201/10215 ；Commons所有七分册：https://commons.wikimedia.org/wiki/Category:%E8%B2%9E%E4%BA%AB%E6%9A%A6
- 序・目・巻一，61页，直接 PDF screenshot index20 见推冬至文：https://upload.wikimedia.org/wikipedia/commons/7/72/NAJDA-%E7%89%B9004-0011_%E8%B2%9E%E4%BA%AB%E6%9A%A6_%E5%BA%8F%E3%83%BB%E7%9B%AE%E3%83%BB%E5%B7%BB%E4%B8%80.pdf ； index45 screenshot timeout。
- 巻ニ，66页，直接PDF screenshot index0册封、index15正文：https://upload.wikimedia.org/wikipedia/commons/a/a1/NAJDA-%E7%89%B9004-0011_%E8%B2%9E%E4%BA%AB%E6%9A%A6_%E5%B7%BB%E3%83%8B.pdf。
- 国天藏《貞享暦》viewer page76 https://library.nao.ac.jp/kichou/archive/0186/kmview.html?page=76 暂无法访问；**与特004-0011是否同一原版本/页码顺序未核**；上述实见影页均没有登记“七刻”原字，不算命中目标。
B. 1685序文现代转录（未见原刊页）
- 小林龍彦《中根元圭の研究(Ⅱ)》，京大B50印刷pp78–80: https://www.kurims.kyoto-u.ac.jp/~kenkyubu/bessatsu/open/B50/pdf/B50_005.pdf 。1685《新撰古暦便覧》蘆濟屯序内“本邦ト中華ト地球数千里ヲ隔ル”“直ニ中華ノ暦応ヲ用ルトキハ”；不是当年官方文书、不是1018源。纸上1685及1687序有差异，书志刊月OPEN。
C. 宣明与近世版系
- 小川清彦1942《宣明暦行用時代に於ける推算と暦日(II)》PDF index1(p93)、index2(p94)直接原PDF截图：https://www.asj.or.jp/geppou/archive_open/1942/pdf/194208.pdf。1018十月f=.743，秋后限6300/8400；(I) 1942/07整期 https://www.asj.or.jp/geppou/archive_open/1942/pdf/194207.pdf 过12MB未能从web取全文；计算口径/地理时标OPEN。
- 相马充(NAOJ)《宣明暦の計算（二十四気損益・朓朒積の計算の誤り）》PDF https://www2.nao.ac.jp/~mitsurusoma/gendai4/soma.pdf，网络文本直接读（原PDF截图访问404，未伪称截图），近世1644/1654数表可能与《新唐书》不同，且确有错误；没有单独重算1018差值。
- 藤井康生《安藤有益著『再考長慶宣明暦算法』について》，京都大学2005，PDF index0影页亲见（印p89），全文电子文本 http(s) https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/1444-9.pdf ；提供安藤1663序和1644数表传播线，史料版本本身待追影页。
- 日本国立天文台官方歷日表 https://eco.mtk.nao.ac.jp/koyomi/wiki/C2C0B1A2C2C0CDDBCEF12FC6FCCBDCA4CECEF1C6FCA5C7A1BCA5BFA5D9A1BCA5B9.html 1018月首己丑→庚寅，但只是近代行政史整理，非源朔小余。
D. 算法锁参和可复算文件
- J126: 实验/历推J126_1942小余双样与四大反事实固定模型_chatgpt.py。1018 y1018 k12, 同1942差13.4074268542min；自身说明14日简化/53古月术未实现。
- J127: 实验/历推J127_符天660雨水历元独立定朔计算器及七史例_chatgpt.py。1018 y1018 k10, f≈.8437899167。该表为现代重构，不是唐符天月速原表。
- 本轮J165脚本只import原J126/J127，不覆盖源码/历元，比较f、阈T与舍入限，并输出J126现有太阳/月球校正分量供J166对小川(I)做差量分配。
