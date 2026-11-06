# 历推41最短接续｜2026-11-06（ChatGPT-Web）

## 本轮只新增可检验的阿拉伯—拉丁实际星期原表
主线从历推39/40的印度/希腊罗马/波斯/阿拉伯/唐共同积日轴向前推进，没有重复上一轮1031案例。

1. **van Dalen2021《Kūshyār Jāmiʿ Zīj》校勘本**原表：Part II printed p93 Table5（AH年/月曜日notae），印刷p344–346释算。7曜码0=Saturday，1=Sunday，2=Monday，3=Tuesday，4=Wednesday，5=Thursday，6=Friday。AH1年码5、AH16码1、AH22码6、AH31码3、AH211/421码5，月Ramadan码5。AH22 Ramadan初一=(6+5)mod7=4=Wednesday；以Julian622-07-15 Thu天文元校算为Julian643-07-23 Wed。官方PDF https://ptolemaeus.badw.de/files/PAL-Texts_2.pdf?export= （web PDF screenshot因37MB拒，网站文字提取可校多个数位，不是古手稿高清影印）。
2. **第15年闰 vs 第16年闰可证一日差**：Kūshyār 30yr11闰年序2,5,7,10,13,15,18,21,24,26,29；另一al-Fazārī型把15换16（NodaTime 历史方案说明 https://nodatime.org/unstable/api/NodaTime.CalendarSystem.html ）。均30×354+11=10631d，但同天文元AH16 Muharram1在K为Julian637-02-02 Sunday（曜码1），另一为637-02-01 Saturday（码0）；AH15同是636-02-13 Tue，AH17同是638-01-22 Thu。差只在每个30年中的第16年，不能由永久历元+1解释。
3. **三套曜日年循环单位各异**：Julian 28年整周期10227d→同曜；Persian365d年7年2555d→同曜；Arabic30yr11闰10631 mod7=5，要210yr74417d才同曜。中国七曜+干支合420**天**不等于这些**年**周期。
4. **波斯5岁余在阿拉伯真实曜表有专属数位**：van Dalen同书Table6 Persian year1 month9 Ādhar旧方案码3/新方案5、month12 Isfand旧码2/新码4，实际是第8月后插5日vs第12月后插5日。表码差2≠实际日期差2；5 mod7=-2，强制按日界/原始月编号核。
5. **拉丁版本等价换元有明确文本，不只是抽象假设**：Nothaft2023*Graeco-Arabic Astronomy for Twelfth-Century Latin Readers* Appendix MS Cambridge Fitzwilliam McClean165 C fol78v–79r的Toledan Hijri weekday table，比别本将月份notae一律-1、年（expanded years）notae一律+1，而总W=(Y+M)%7不变。具体拉丁图版未见、根据校勘者文字描述，不虚称已独立影像校页。出版文献在线 https://dokumen.pub/graeco-arabic-astronomy-for-twelfth-century-latin-readers-ptolomeus-et-multi-sapientum-abraham-ibn-ezra-latinus-robert-of-chester-liber-canonum-and-studies-12-english-and-latin-edition-bilingualnbsped-9004526919-9789004526914.html 。
6. **中国169↔429绝对不能抄这种纯加法抵消法**：固定同N时q429-q169=1当且仅当r169≥443，整个703残余周期恰260次差1、443次差0，故一个固定的后置-1不能普遍补偿；N0 q差0而N25差1即反例。此前历推36的合法共轭是**同步位移84普通月/2580平太阴日**、11×2580+169=40×703+429，使商恒差40/余数完全相同；历史上是否确有84月换元仍未证。
7. **真实传播链的独立原文路径**：Aguiar Aguilar2022分析1392开罗El Escorial Arabic ms918/14 f87v星期表，提出al-Khwārizmī→al-Zarqālī→al-Marrākushī→Mamluk Cairo的技术文献路径，并指出阿语madkhal/ʿalāma ≈ 拉丁nota/feria。这是阿语与拉丁真实表的载体，不等于证明唐《九执历》从该13/14世纪路径吸入。https://www.scielo.cl/scielo.php?pid=S0719-689X2022000200008&script=sci_arttext
8. **独立复算完成**：本轮JS与本地Python已核年16的1日差、年22 Ramadan Wednesday、210/28/7循环、波斯5日与模7不同码、拉丁全组合Y+1/M-1抵消、中国703残余260/443。提交标准库脚本，尚未通过CI。
9. **未决与下轮唯一任务**：获取Kūshyār/Latin C真实手稿表或可信校录中至少另一个前后月的行，检验闰15 vs16、纯年/月±1与sāvana日商进位，优先找独立于校勘书的历史伊斯兰第16年月份/曜记述；若未获得真正独立月牙记录，仅认版本内精确复算E1/E2、不是独立E3。严格保留唐九执657/符天660、原Romaka165与九执169差4及中国429算位问题。

## 文件
- 备忘/增量备忘_20261106_历推41_库什雅尔210年曜日_闰15与16_拉丁补偿换元_chatgpt.md
- 实验/历推41_阿拉伯210年曜日_闰15_16_波斯岁余_拉丁补偿_九执进位_chatgpt.py
