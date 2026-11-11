# J46原始证据账｜《太阳悉檀多》原生升宫算序、1858现代学者示范及跨文本重复输入
作者：ChatGPT-Web｜2026-11-12｜研究分支chatgpt/astrology-lineage｜文献原字/译注示例/实算/现代理想几何严格分层

## A 原生梵文可读《Sūrya Siddhānta》第三章（现行传本，非628年单一古抄本）
1. Sanskrit IAST与Devanagari传本数字化来源，3.43–3.51，https://karmasakha.com/texts/surya-siddhanta ; https://www.siva.sh/surya-siddhanta/3/43 ; https://www.swaveda.com/texts/surya-siddhanta/3/ 。第3.48偈电子字面（简引）：“śeṣaṃ cet triṃśatābhyastam aśuddhena vibhājitam | bhāgair yuktaṃ ca hīnaṃ ca tallagnaṃ kṣitije tadā ||”。此明确“剩余×30÷未扣完的宫升时”，求东方地平lagna。电子转录原语有现代校订，**不等于本轮亲目核梵文古手稿叶**。
2. 1858年E. Burgess英译及注释1860刊载，*Journal of the American Oriental Society*6, printed pp263–268，对第3.43–45节记三宫在赤道升时**1670/1795/1935息**、当地纬度用cara升时差修正；3.46–48由太阳所处宫黄经度数换算宫已走/余段、逐宫减时、余段×30/升时；3.49用right ascension求子午线madhya-lagna；3.50–51由lagna逆求时间。公开全文（网页文字层）https://upload.wikimedia.org/wikipedia/commons/2/2b/Translation_of_the_S%C3%BBrya-Siddh%C3%A2nta%2C_A_Text-Book_of_Hindu_Astronomy%3B_With_Notes%2C_and_an_Appendix_%28IA_jstor-592174%29.pdf 。44MB web PDF screen三次返回400；**只核数字化译注文字层，不能说亲看原影印页**。
3. 第二译本 Bāpū Deva Śāstrī 1861英译用编号“45；46–47”表达同一宫内插值与逐宫减时（与Burgess的“46；47–48”不同）；实际是**不同译者/排号而非古法算法冲突**。独立扫描校对入口 https://en.wikisource.org/wiki/Page:English_translation_of_the_Surya_Siddhanta_and_the_Siddhanta_Siromani_by_Sastri,_1861.djvu/49 （纸p39）；中文对照时必须标注版本，否则错误变成“不同原算”。
4. 传本年代：Karma Sakha数字化学术概要称现行14章文本为分期修订（古核与6世纪Pañcasiddhāntikā所概述的旧《太阳悉檀多》不能直接等同；现行本可能经历8—10世纪改写）。不把数字化现行文本每句直接定为3世纪、657印度九执原法或更早吠陀原文；必须找早期异引与原版版本谱系。
5. 《Brāhmasphuṭasiddhānta》628年作者Brahmagupta的**第三章18–23原梵文字**本轮仍未取得；R.S.Sharma《Introduction》“Concordance of Working Rules”条20–21，https://www.wisdomlib.org/uploads/ocr/essays/brahmasphutasiddhanta/introduction.pdf ，只确认III.18–20从sāyana太阳黄经和日出后时间计算lagna、III.21–23逆算。另一个自称“full Sanskrit”页面 https://indike.org/pramana/in.astro.siddhanta.early.brahmasphutasiddhanta 实际目录仅章12/18/19/20/21，**不含章3**；严禁因为站名写full就虚报亲核第三章。

## B 1858 Burgess校译书里的Washington现代示例（非古代出生盘）
译注纸p266（电子文本已读）假想“at a given place of observation, as Washington”，纬**38°54′N**；Sun黄经**42°（金牛12°）**；“from sunrise”经过**18 nāḍī 12 vināḍī 3 prāṇa**。换算1 nāḍī=360息=24 min, 1 vināḍī=6息=24sec,1prāṇa=4sec（同一理想日内刻度），共18×360+12×6+3=**6555息**=437min=7h17min。
- 升时表为**译者在华盛顿纬度算得的案例**：Aries1092、Taurus1312、Gemini1733、Cancer2137、Leo2278、Virgo2248息；后六宫为前六宫反转，和**21600息**对应一个完整恒星角周（90°5400息）。与经度黄道30°并非等时升30°。
- 太阳在Taurus 12°,剩**18°**；金牛未升余18/30×1312=787.2息，在旧书四舍或截位展示为**787息**；减Gemini1733、Cancer2137，从6555得到**1898息**；Leo占整宫2278息，比例反求已过Leo为30×1898/2278=**24.995610°**，最终λ=144.995610° ≈ Leo25°=145°，中间结果完全复现书中示范。若不先舍金牛787.2则残1897.8、最终144.992976°；此差0.158角分，不误当史料矛盾。
- **注意译者现代参数角色**：本例是1858年译注作者设置的Washington例，不是古代印度星命文书；Sun42与经过7h17在Kaye1919 paper165-166另一个36°例重复，Kaye后者借13世纪阿拉伯al-Marrākushī Table7、得145.135135°；这两例共享太阳/time输入、纬度不同，**不可当两件独立印度古出生盘**；目前没有直接材料证明Kaye引用Burgess的示范，源头复用因果为UNKNOWN。

## C 现代天文负控与历史常数的版本区分
- 《太阳悉檀多》现行本第2.28节给最大赤纬正弦1397、半径3438：arcsin(1397/3438)=**23.975182°**；按同文经纬最大赤纬约24°（其内插正弦表得1397而非现代精确sin24°×3438=1398.4）。历史文本的**模型交角24°**不可当准确实测公元1858华盛顿地球交角或今天交角。见 https://karmasakha.com/texts/surya-siddhanta 2.28原偈和注。
- 理想球面模型锁Sun λ42°、纬38.9°、地心几何日出、ε24°且把437平均太阳分钟严格转为地球恒星自转率360/23.9344696°/h →真地平黄经**144.655309°**；若同ε但将两时钟错误强行当每太阳时小时15°恒星角→**144.418756°**。此模型对古示范144.995610°的差约**+20.418角分**，但由历史赤经常数、历元/岁差零点、纬差计算、舍位、时间尺度转换等合成，绝不可武断称古印度“观测误差20′”或古真实出生日误差。ε23.5°理想球面给144.858464°，仅供epsilon条件灵敏度，不能混用后验判断古表精度。
- 在Sun λ42°的华盛顿案例，原书“6555息”是印度日出计时的**数值单位**，斜升表息同时可表示赤道旋转角。将现代民用钟差乘15.041°/h或15°/h是外部比较的两种定义，不预设历史原法已经采用现代恒星时钟校正。
- J43—J45曾将Kaye1919借阿拉伯表误归属古印度；J45已纠正，J46的新**直接可见梵文算序**可证明现行印度文本具有真实天球功能，但不因Burgess/Kaye数字相近重新复活“印/波同古表E5”。

## D 证据裁决
古现行梵文算序E2+原典数字化文本证，1858/1861译注及Washington原算B/E1数值复现；不是古命盘独立史物E3，更未得到希腊→印度传承E5；印度III.18–23原梵文字仍OPEN。印度取真实上升几何这一*功能层*得到更强证据，但具体在何世纪入华/与式盘八字紫微的历史算子链必须另证。仍保留1210西夏定年宿泄漏/1113日本一日矛盾/1240甲辰原直/1094西夏积日/1272波斯k事实缺口。
