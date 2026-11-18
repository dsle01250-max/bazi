# P8 原始证据账｜930→978历史字段级排盘生成器：实算、原文、候选与反例四轨

> **P28更新（2026-11-18）**：历史排盘器已从P8 v0.1升级为v0.2 temporal-register contract。record day与technical day正式拆分，任何日界偏移必须由版本化来源显式传入；禁止仅凭子/丑/寅自动换日。新增中国侧欧阳修寅时候选：年谱record=六月二十一日寅时；按乙未朔推record day=乙卯；《五行精纪》传technical=丙辰日庚寅时。显式+1 technical day可同时闭合丙辰/庚寅，但来源独立性未解，严格NOT E3。

作者：ChatGPT-Web｜2026-11-17｜分支：`chatgpt/astrology-lineage`

## 0. 本轮研究对象与范围

原有P1–P7已经给出大量可复算模块，P8**不是发现新的古表**，而是构建首次可以执行、可追溯各字段 `source_ids/operator_version/input_domain/calculated/attested/status/evidence_grade` 的端到端整盘接口：以930庚寅出生文书 P.Ch.4071 输入，追溯性接入978年独立历史历书 S.612 的月干、男女九宫，用P.Ch.4071自身的十二宫及天运行年顺推，逐项报告真实失败。查询978只表示“拿978表对930出生者的条件输入查表”，并非930求卜者实际于978使用S.612，也不是同一人档案多件独立原盘已查到。

## 1. 史料版本证人树

- P.Ch.4071：BnF `Pelliot chinois 4071`，国图 https://gallica.bnf.fr/ark:/12148/btv1b83002045 。现代钮卫星2015《自然科学史研究》34(4) pp411–424 https://www.scribd.com/document/747493610/敦煌遗书开宝七年星命书-P-4071-中的十一曜行度及相关问题研究 ；葛业静2025《敦煌研究》2025(5):100–109 https://www.researchgate.net/publication/398421805 。两个学者论文同引此一件古物，**不能算两个独立古人生日**。首部“庚寅／丙戌／己巳／申时／房日兔”，命宫文本房宿天蝎，太阳另在角八度/天秤，年行49天蝎／50人马／54白羊／57巨蟹／60天秤。月“翼室女”与房宿值日另列；真太阳/月/Asc须有另一历表/坐标假设，P8默认不算。
- S.612：英国图书馆 `Or.8210/S.612` 978年具注历日，现代编辑电子文本 https://www.shidianguji.com/book/S00612/chapter/1m5vbwpcl144b 。本轮复用其《五子元正建法》“乙庚之岁戊为头”，以及《六十相属宫宿法》年龄/性别九宫。此历书为**930年出生后48年**的独立古物，因此“算法有近时独立证人”≠“930本人使用978纸卷”。S.612《推小运知男女灾厄吉凶法》在线版没有直接展现钮2015所引完整“男一岁丙寅、女一岁壬申”起始句，故`minor_luck`保留`NIU2015`二手转录且其结果记conditional。
- 唐《宿曜经》T1299接收本：https://book.bshf.org.cn/reader/T1299/1 。`27宿×4足=12宫×9足=108` 可写规则且给定房宿唯一落天蝎；角、氐宿跨两个宫，若缺宿内四足精确定位不能据一个宿名输出唯一宫。本轮代码明确拒绝不在27格的“牛”宿，不能将独立28宿月建表的牛宿混填27坐标。
- 日本1113/1268两份历史盘见Kotyk2018 pp64–71 https://nirc.nanzan-u.ac.jp/journal/6/article/1472/pdf/download 及Isahaya–Lin2017 pp164–165 https://www.jstage.jst.go.jp/article/historiascientiarum/26/3/26_153/_pdf/-char/en 。P8为它们设`archive-only`入口，1113保存天蝎本命/人马月、日期两候选；1268只有出生日期、亥时、水星狮子/金星室女、民用积日和未核古本命宫，`computed_natal_house=null`，绝不生成“巨蟹历史吻合”。
- 希腊—阿拉伯并列接口：al-Qabīṣī《Introduction》IV.8经Dykes2010译本 https://agriculturaceleste.com/wp-content/uploads/2025/06/Introductions-to-Traditional-Astrology-Abu-Ma-Shar-Al-Qabisi-B-Dykes-Ed.pdf ，年度profection保留出生宫内度数可实算摩羯17°+完成3太阳年→白羊17°。与P4071的逐年换宫同数学核，但**原出生定位、起年、保度、多起点、年主都不是已证930中古汉文共同算法**，E5绝无据此升级。

## 2. P8真实程序及回归结果

**本地实际执行** `Python3` 标准库（没有现代瑞士星历依赖）

- `实验/历史排盘引擎P8_版本化字段契约_chatgpt.py`，含CLI、历史分源、930→978字段报告和日本两古盘档案入口。
- `实验/历史排盘引擎P8_测试与反例_chatgpt.py`，`unittest` **16个测试全部通过**（day JDN、年干/月干/五鼠候选、27宿足数、角/氐跨宫、12宫支、岁宫、978九宫/异文、男女小运、54岁大运失败、年龄生日不明、978以外证人失效、1113/1268不误填、阿拉伯保度、未注册年份/invalid sex拒绝、确定性）。自动测试=软件回归，非古人样本E3盲测。
- 实际打印JSON：`实验/回归样例/P8_930出生978查询_chatgpt.json`（31 `fields`，其中一条硬反例），`实验/回归样例/P8_1268缺本命宫负控_chatgpt.json`（原命宫null且not_tested）。同样能CLI生成1113 archive-only，不改或猜写古原图。

案例930→978的字段：

| field_id | calculated | attested/status | 边界 |
|---|---|---|---|
| birth.year_pillar | 庚寅 | match 庚寅 | 1984甲子锚的循环反推，仅在出生已过年界条件下 |
| birth.lunar_month_pillar | 丙戌 | match 丙戌 | 978 S.612规则**后验复用**，930到底节月与农历月未裁 |
| birth.julian_day_pillar | 己巳 | match 己巳 | Jul930-10-03 JDN2061016；地方换日门禁开放 |
| birth.hour_branch | 申 | observed_transcription | 古本申；不能自动改辰 |
| birth.hour_pillar_hypothesis | 壬申 | unattested | 按后代五鼠遁，古原时干**未写** |
| birth.natal_sign_from_lodge | 天蝎 | 房宿→蝎 same-object match | 不能计E3外部检验 |
| birth.sun_sign_text | 天秤 | observed_transcription | §2太阳宫语义，不等于命宫一号 |
| birth.moon_text_at_yi | 室女 | observed_transcription | 与房宿直和现代真月分属不同寄存器 |
| annual.age_49.zodiac | 天蝎 | match（同件） | 一岁蝎/每年+1宫，非独立新占例 |
| query.nine_palace | 男5，女7 | 978编辑表49岁男5女7 | `age=978−930+1=49`，不是黄道十二宫 |
| minor.age_50.branch | 卯 | conditional | 古文只记卯，小运起句钮二手，命主男性由研究者推断 |
| major.age_50.strict | 卯 | partial_branch_match | 古文只有“卯”，不得伪造“辛卯”原干 |
| **major.age_54.strict** | **卯** | **counterexample：古辰** | 5岁丁亥每10年；不是100%命中 |
| major.age_54.alternative_first_4 | 辰 | conditional_match | 另设4岁起是成本，不能改写古“5岁入运” |
| query.birthday_year_age | null | not_tested | 978**只有年份**，不知道阴历月日是否过9月9 |

**九宫异文本值持续保留**：11岁文本男2/女9 vs数学男3/女9，20岁文本男3/女1 vs男3/女9，30岁文本男5/女7 vs男4/女8；原物和校本尚未同页对读，不自动按公式改字。

## 3. 新成果与原先P7的区别

P7之前只有小而散的计算脚本。本轮真正新增**完整数据契约和防伪门禁**，同一命理名词但`field_id`不同就不会自动互替；清楚分开“输入原字、从规则计算、同物内部校验、旁证追溯、独立预注册盲测”。用户当前最重要的问题是恢复历史出生→命盘底层执行路径，故本版本先把可执行的可靠古算子连通，而未声称所有传承/现代天文参数都已经解答。

## 4. P9必须解决的缺口

1. **第一优先**：取得S.612英馆原件《推小运》男丙寅女壬申首句和九宫11/20/30岁字形/异本逐栏原影；在原墨级别确定算子输入。
2. **第二优先**：取得日本1268《宿曜御運録》桃裕行1990 pp142–151 原本命宫字；对P3冻结月/Asc分叉模型做真正原文判别。
3. **第三优先**：以独立古人物在未见出生宫/运宫答案前预锁算法（E3），从十二宫、月宿、占验时间界和星主推宫扩展至可复核整盘；不让大运54辰反例消失。
4. 国内外印度、希腊、阿拉伯、波斯、中亚与中国各体系用此`field_id/version/time_domain`并列接口，**不因无直接手稿就停止E1/E2逆算法推理**，不重启J194交食精修。
