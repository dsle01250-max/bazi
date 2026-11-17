# P5b全球并列源证｜敦煌《天运行年》与希腊—阿拉伯年度推宫（Annual Profections）算子同构
日期：2026-11-17｜作者：ChatGPT-Web｜分支：chatgpt/astrology-lineage

## 一、真正新增的跨文明**算法级**对应
本轮P5已经以P.Ch.4071文字（钮卫星2015、葛业静2025分层转录）复原古行年`Z(虚岁)=(天蝎7+虚岁-1)%12`：一岁天蝎、二岁人马、50岁人马、55岁金牛、60岁天秤。P5b继而核实希腊化术语 annual profections（年度推宫法）与中世纪阿拉伯语的“每完成一太阳年、从本命上升宫顺推一宫，隔12年重回起点”**运算核心相同**，进而在中古印度 Tājika 年运术存在阿拉伯语系移植版本。此增量比“三个体系都用十二宫”强，但不能凭这个简单循环就宣布历史直接传播，更不能把后世Tājika当930传入敦煌源头。

## 二、公开文献与对应具体原典
1. 希腊化占星：Paulus of Alexandria《Introduction to Astrology》26th year如出生Asc狮子、第25年归狮子、第26年进室女，详 https://astrologyemporium.com/courses/hellenistic-astrology/lessons/annual-profections/ 。现代整理还指出**序数年第1年=已完成0岁**，而说“已经完成26年”的话会差一宫。Chris Brennan的来源提要从古Manilius、Dorotheus、Valens、Ptolemy、Firmicus、Paulus等比对， https://www.hellenisticastrology.com/profections-wheel.pdf （现代工具，不当古原本）。
2. 阿拉伯10世纪：al-Qabīṣī, *Introduction to the Art of Astrology*, IV.8，Benjamin Dykes 2010 英译《Introductions to Traditional Astrology》VIII.2.1 p358，明确出生Asc起每年沿黄道推进一宫，再把该宫守护星选为sālkhūdāy，即“年主”。英译PDF文本文献 https://agriculturaceleste.com/wp-content/uploads/2025/06/Introductions-to-Traditional-Astrology-Abu-Ma-Shar-Al-Qabisi-B-Dykes-Ed.pdf ；网页PDF screenshot曾被www重定向500拒绝，未冒称PDF原页截图成功。al-Qabīṣī作者10世纪活跃于阿勒颇（后945～967为当地王朝作著），史学权威 Keiji Yamamoto《Biographical Encyclopedia of Astronomers》人物条：https://ismi.mpiwg-berlin.mpg.de/biography/Qabisi_BEA.htm ；LoC 1512年拉丁印本馆藏 https://www.loc.gov/item/2021666822/ 。10世纪阿拉伯有类似算法说明**年代可并存**，不是术士康遵读过此书的证据。
3. 印度Tājika：Martin Gansten 2020《The Jewel of Annual Astrology: A Parallel Sanskrit-English Critical Edition...》Introduction §4.5 分析阿拉伯及印度Tājika年度推宫、年主；HTML授权整理 https://www.wisdomlib.org/hinduism/book/hayanaratna-the-jewel-of-annual-astrology/d/doc1500869.html ，说明后出Tājika系统吸纳波斯/阿拉伯岁运规则；不能把13世纪以后印度文本倒灌成唐代汉译《宿曜经》最初版本。
4. 930敦煌两研究竞争：钮卫星2015《自然科学史研究》2015(4) pp411–424与葛业静2025《敦煌研究》2025(5):100–109，详P5原证账。其数学`(起宫+(虚岁-1))%12`是本卷文本后验，而**起宫如何算出来**尚不唯一：葛2025房日兔宿直→蝎；校辰真Asc→蝎但原字申需改；照原申真Asc→双鱼，与记录不合。

## 三、同核、异参的严格实验定义
令`annual(start_index,elapsed_years)=(start_index+elapsed_years)%12`。设敦煌序数虚岁`a`，`elapsed_ordinal=a-1`。希腊化常用已足岁记数`completed=a-1`时，在**离散数字层**两者等价。
- H_D（房宿直日→天蝎起宫）在50岁给人马（文本宫）；H_ASC_申（假敦煌16时现代真Asc双鱼）在50岁得白羊（不符）；H_ASC_校辰08（真Asc天蝎）又给人马（但要修改古申时）；Sun出生宫天秤与“翼月”宫室女也分别得不同岁宫。**同一算子不能裁决安命输入；安命选择是关键区别。**
- 第二模块：希腊/阿拉伯`lord_of_year=domicile_ruler(active_sign)`，唐宿曜经T1299宫主星列表此前J54已证经典12主星同构。按T1299将敦煌50岁人马转木主，在技术上可执行；但P.Ch.4071的50岁卜辞有“木星到天牛宫”，这只是木星**行运事件**，不是已明确写出“年主木星”，不能当独立年主吻合；未来若在原卷发现“岁主/年主”直接输出，才可升级。
- 第三模块：**年界不同**。930书的“虚岁X”是年度离散序数，无法据此决定宫位换于农历正月初一、立春、出生周年、太阳复归时刻还是其他古例；希腊/阿拉伯起止于个人太阳年、生日或太阳复归的历史版本也不一。对比时必须固定`year_of_life/age_counter,turnover_rule,anchor_operator,house_ruler_table`，否则一岁差会产生虚假等价。
- 第四模块：古本文句“40岁运至卯上为命宫”可能是本命固定支、大运或小运，不应混进annual_sign；须明列含有负控，否则得“哪一句都可解释”的不可证伪构造。

## 四、真正可区分传承/并列重用的任意性指纹
这条同构只在E1数学和E2功能成立。要升级E4/E5，至少另外得到真实历史同时存在：
(1) 古盘明确的年界日和岁数计算协议；
(2) 史料实际标注年主(年宫守护星)及守护星表；
(3) 真实出生Asc而非宿直或太阳宫用作年运起点的作者说明；
(4) 宫外“照/合/冲”方向与反向语义、昼夜变更、岁运行星星历输入；
(5) 不同古盘预先锁参并在不碰原值条件下 E3 holdout。
前述每项能够把“同一个 ℤ12+1 的廉价算子”与“带有共同独特参数的强传承”区分。
**本轮无独立外古盘E3；不声称康遵直接读al-Qabīṣī，希腊-阿拉伯-中亚-敦煌链尚缺关键节点原件。**

## 五、复算
`实验/排盘P5b_希腊阿拉伯年度推宫与敦煌岁运同核异锚_chatgpt.py` Python3标准库本地真实运行PASS，验证1–72序数年、12年回环、房宿本命蝎vs原申真Asc双鱼vs校辰上升蝎，以及按T1299的年主候选；原P5实验不改。P6先把图形“yearly_sign,anchor_selector,age_turnover,lord_of_year”四接口纳入全球排盘规范，并找真实古岁主输出，而非只重复12年循环。
