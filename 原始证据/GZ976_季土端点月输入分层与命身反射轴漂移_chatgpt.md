# GZ976 季土端点月输入分层与命身反射轴漂移
2026-12-09｜DIRECT_RESEARCH_EXECUTED / REUSE / CONDITIONAL_E1_E2 / TYPED_MONTH / MODULE_GATE. 前驱053d2280c634176803ab8d02221e2aadd8766cfa CI48124078172 success，固定树15354未截断，定向路径查重。实读GZ500原证2684f1e5de155641e0780fdd0194c8a4e61b4b67及研究稿4e3d6ac85652b8fb4d8a36be8ff7ef454d635d79、GZ935原证1ead58824bf56a8c775847d763392b02b30e8869、P352备忘10f1da7b207433c10e5fd365f287a34b134ac0f6及原证e97351ad5707e2bc2401aea1b8fecf4d21cb3d33、P172原证7e2f63df7896b3f1a91023ffb52b0badd12f9996、P303备忘7f81edb44a139e94e84bdd39e0c03f459191a99f。既有5580组闰月比较、1987主辅月序消融、R5反射及六壬卯上接口均REUSE，不重算1987星历、旧日月历或全盘。
## 本轮电子原证
- 紫微斗数全书卷二 https://zh.wikisource.org/zh/紫微斗數全書/卷二 turn977171view0 L137–147 安身命闰月按后月，L170–173辅弼仅论本生月，L231–235天刑姚及三台八座，L267–271斗君另读取本生月及生时；不能自动将安命身的闰法扩展全部星曜或称斗君等同六壬月将。识典新锓卷三 https://www.shidianguji.com/book/SDZJ0170/chapter/1jvzooy7dkbhh 搜索复核，非独立古刻。
- 太乙金镜式经推六纪月建法 https://www.shidianguji.com/book/SK1615/chapter/1l9lir71opqum turn977171view1 L8–20 明确闰月逐月节气时刻为正，范围为月计，非所有太乙命法。
- 三命通会四库卷2 https://zh.wikisource.org/zh-hans/三命通會_(四庫全書本)/卷02 turn593475view0 L229胎元三百日与有闰无闰，L230–231命宫逆月顺时至卯但所生月口径未裁，L232–233大运以实历节气及零借，并给出闰四月退还前一年十二月初七的例，说明同书模块分别读取积日、历月、节气，不能拿胎/运闰规则补命宫。
- 六壬指南卷1 https://zh.wikisource.org/wiki/六壬指南/1 turn593475view1 L124–128 日辰根本、月将日宿太阳、中气换将及天盘旋转。不得将太乙合神、紫微斗君或三命月码同名即同算子。
## 增量实算
复用GZ354 a2e33454568c29be813699622159b32fc122682e、GZ975 9ff6e0cc59b268537317c6953578c8ece72f4ad2。480端点在同一平气轴冬至起(27+90i,45+90i)归一日，结束取下一节瞬时（点样本，非窗口内部）。nJ为节月序，nQ中气月序，J=-nQ mod12（冬至丑），480点皆nJ=nQ+1；固定12时支诊断5760组，B=4−nJ−h，T(卯)=3+J−h，全同；若把nQ直接输入B则恒+1。此为端点抽样及GZ500前半门控旧定理的下游复装，不声称全月等价。nZ=农历月名+闰位 mod12仅安命身原文，S=nZ+1+h，B+S=5+(nZ−nJ) mod12；本轮精确/民日模型的实际轴分布及跨窗迁移 {"axisExact":{"4":134,"5":346},"axisCivil":{"4":132,"5":348},"effectiveJieExact":346,"effectiveJieCivil":348,"exactStep":{"0":98,"1":142},"civilStep":{"0":98,"1":142},"exactLeapExit":7,"civilLeapExit":7,"exactVsCivilEffective":14,"hours":5760}。闰月进入时原月名未变而后月有效码+1；闰月退出至下一正常月时有效码相同，故不能反解闰位；条件样本与全域构造反例均保存。10 V8实际断言。八字命宫nJ仍竞争假设，未以反射吻合裁原术。1987 P172/352实际立秋与十五/十六差、P303同局遮蔽继续保留。
## 限制
平气经朔模型非明天历实际颁历，独立Node CLI、全仓全文、新原影、新历史命盘未执行，E3–E5不升；正式引擎/runs及main/master冻结。
