# P13→P14 短接续｜命宫时间旋转算子与历法主线收束
2026-11-17｜作者 ChatGPT-Web｜branch chatgpt/astrology-lineage

## 当前结论
P13 已将活动主线从广泛历法历元搜寻转向历史排盘算法复原。历法研究阶段性收束：保留 J 系列和 OPEN 问题，仅在排盘字段需要时调用历法模块。

## 新证据
1. 《西天韦斯经》（《星学大成》卷七所收）：“但问生时日宿宫，加向时辰迴视东。天轮转出地轮上，卯上分明是命宫。” Mak 2014 pp.140–141 解释为太阳所在宫 + 出生双时辰数 → 东方地平上升宫 → 从此排列十二位；并列 Dorotheus I.5 平行文本。Mak 对“日出为零点”的表述含译者补释，原句未明确写日出零点。
2. T1308 卷中 T21n1308_p0452b05–09，紧接“长保元年三月五日”记录：“白日生人，日所在宫中尽可取；夜生人，月所在宫中夜可取……以所生时所在宫，充后卯时上宫，以则为本命宫，余十一宫可准知之。故十二位充天番时，随人不定也。”证明日/月锚点与出生时刻共同配置十二位；但“后卯时上宫”句法、零点、方向未唯一确定，且是传本附记层，不冒充8世纪原文。
3. 《三命通会》以出生月序 + 出生时辰 + “逢卯即安命宫”，显示相似的十二步循环结构，但输入锚点已改为历月/月份地支；同构不等于同源。
4. P.4071 的“命宫”至少可能涉及宿直、本命太阳宫、月亮宿/宫、Ascendant 等不同寄存器。930“房宿—天蝎”不能直接当真实上升点；Ascendant 字段继续 null/not_tested。

## 结构与边界
- 可固定：十二位从东方卯位起逆序排列的候选标签序列为卯、寅、丑、子、亥、戌、酉、申、未、午、巳、辰。
- 两小时一宫可作为均匀时辰转盘的近似，但不等于真实上升黄经每两小时固定变化30°；真实 Ascendant 受纬度、季节、黄赤交角和地方恒星时影响。
- 本轮 E1/E2；无新增 E3，E5 未证。
- 不运行数值测试：旋转方向和零点尚未冻结。

## P14 下一步
建立各体系独立的 operator contract：anchor_type、time_reference、time_unit、rotation_direction、house_order、output_type。先复原《西天韦斯经》、T1308 附记、《三命通会》，再分别接入子平、紫微、七政四余、印度 Lagna、希腊和阿拉伯上升点。877/1268/S612 原字缺口继续 OPEN，不阻塞算法结构复原。

## 来源
- Mak 2014, SCIAMVS 15, pp.140–141: https://www.sciamvs.org/files/SCIAMVS_15_105-169_Mak.pdf
- T1308 CBETA T21n1308_p0452b05–09: https://cbetaonline.dila.edu.tw/T1308_002
- SAT 大正藏对应行: https://21dzk.l.u-tokyo.ac.jp/SAT/ddb-sat2.php?mode=detail&s=&useid=1308_%2C01
- Niu Weixing 2016, “On the Dunhuang Manuscript P.4071,” pp.547–548: https://webspace.science.uu.nl/~gent0113/downloads/hs2/TAC/Steele%20-%20The%20Circulation%20of%20Astronomical%20Knowledge%20in%20the%20Ancient%20World%20%282016%29%20%5BTAC%2006%5D.pdf
- 葛业静《敦煌遗书开宝七年星命书(P.4071)新探》: https://www.astro-read.com/arcview/241
- 《三命通会》卷二“论坐命宫”: https://zh.wikisource.org/zh-hant/%E4%B8%89%E5%91%BD%E9%80%9A%E6%9C%83_%28%E5%9B%9B%E5%BA%AB%E5%85%A8%E6%9B%B8%E6%9C%AC%29/%E5%8D%B702
