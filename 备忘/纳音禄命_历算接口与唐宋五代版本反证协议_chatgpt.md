# 纳音与禄命研究子模块：从历算输入到唐宋命理编码的可证伪协议
作者：ChatGPT-Web｜2026-11-11｜长期归档工作项 NAYIN-LM｜随历法主线推进，不抢J27主实验

## 历史优先顺序（不要把宋规则回填为唐事实）
T1 唐《唐六典》卷十四（唐代官方术语层）：六义「祿、命、驛馬、納音、〔第五项异文待校〕、月之宿」。证明当时“纳音”和“月宿”同属禄命领域，但不能据此确认月宿计算方法。
T2 唐韩愈《殿中侍御史李君墓志铭》：年、月、日、日辰支干、王相衰生等，证明唐人出生时刻相关术数输入；不是完整四柱现代排法证明。
T3 948年敦煌P.Ch.3175《納音甲子占人姓行法》：六十甲子对应五行、同项取象和性行占语；与宋本有版本异文，不要只复制通行歌诀。
T4 南宋《五行精紀》卷一：六十干支30对＋象名、六甲纳音法；卷十：年/月与日/时两套主本引用。该书本身汇集前书，引用年代需逐条校。
T5 英藏敦煌S.1815V1与P.Ch.3175不同用途分类（国家社科2015整理）—纳音纯表/性行法/五合五离择日三种需要分成三个子数据表；不能把择日“六曜”自动当占星天宫。

## 数据模型（历史版本敏感）
\`\`\`text
CalendarInput:
  time_scale: JD(UT/TT)/local_civil/apparent_solar/tithi
  calendar: Julian/Gregorian/historic_chinese
  epoch_id, leap_rule, day_boundary, month_boundary, year_boundary
StemBranch:
  year_ganzhi, month_ganzhi, day_ganzhi, hour_ganzhi
  month_stem_rule_from_year, hour_stem_rule_from_day
Nayin:
  sexagenary_pair_index 0..29
  element_one_of: 金木水火土
  image_name_by_source: {P3175_948, WUXINGJINGJI_SOUTH_SONG, ...}
  manuscript_witness_id, text_gap_or_variant
Luming:
  唐六典六义: 禄,命,驿马,纳音,第5异文,月之宿
  interpretive_rule_by_text (not assumed cross-text)
LunarLodge:
  astronomical_Jiuzhi_27_equal_sector (true lunar longitude; 800 arcminutes each)
  named_28_day_lodge (daycounter %28; NOT actual longitude)
  LiuDian_month_lodge (UNDECIDED; needs falsifier)
\`\`\`

## 测试与反证矩阵
A. 唯一输入标签：固定某一个干支C，宋表的纳音名称60天复位；若跨60天的天文月度不同也不应改变纳音表值。H“纳音名是独立天文观测数据”被此基础数据模型反驳；不能反推“纳音五行本身不含任何天文文化背景”。
B. 古今二证人：P3175甲子乙丑「石中金」与宋《五行精紀》「海中金」；丙寅丁卯「申宿火」vs「炉中火」；戊辰己巳「卧生木」vs「大林木」。元素类一致而描述名不同；一定保留影像待校标志；不将“五行相同”冒充具体规则同源。
C. 年干→月干、日干→时干：只固定函数依赖；应记录节气月、朔月、太阳时、换日界四项选择分别对实际排盘公式的影响；当前不能用现代固定派生规则覆盖所有唐宋禄命文本。
D. 唐六典“月之宿”：先找带日期／宿／月名／日曜的历史样本，跑J22天文月黄经与J23日宿直两类前向预言；得正例仍需反向控制“420日后周期复位而月宿不复位”。若文章只称月宿不列时间/术式，停C级。
E. 音律和五行：纳音五音/宫商角徵羽与五行及七政、28宿的“同数5”不构成传承证明。若要论传播方向必须提供独立文献年代、移植前后具体参数、可否复制算法算例；否则只是形式相似。

## 仍待核的硬史料
- P3175彩色原叶及英藏S.1815V1原刻，尤其“壬辰癸酉”等电子录文非规范字；不能自行改正后充原文。
- 唐六典第五义「迸河／湴河／泄河」版本链及“月之宿”原例。
- 五行精纪“论六甲纳音法”复原是否可在不查30对名称的前提下，以十干/十二支独立生成五行。
- 敦煌P.3081 七曜日生福禄刑推、P.2675v 七星人命属法，能否对照28宿直／七曜而不是“名字中有七”就接链。
- 唐宋辽金夏元日本诸版本：年命为主、日为本的相对权重变化，需源证而不能用假托李虚中书归唐年代。
