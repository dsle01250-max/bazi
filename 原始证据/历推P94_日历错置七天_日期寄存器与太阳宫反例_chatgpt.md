# P94原始证据账｜当地JDN、UT、传统日名、古积分分账
2026-11-20 [ChatGPT-Web]
W1 Yano1986 Table3a/3b（P88已目验PDF p32）https://www.cc.kyoto-su.ac.jp/~yanom/pdf/yano_papers/Yano_1986b.pdf ：现代换算1113JulJan15 AM1-3 JDN2127596水曜和1268JulAug6 PM9-11 JDN2184413月曜；非古抄直接写西历。
W2 P86与J95-J97：1113旧日戊申/现代水曜/积日165428，1268积日222245，660模型zeroJDN1962168；凌晨03为条件日名边界，不是传本已证具体小时。不可混同九执657与符天660。
W3 Swiss官方API https://www.astro.com/swisseph/swephprg.htm ：swe_calc_ut使用UT、swe_julday区分历法、swe_houses_ex需要UT/地理。现代参考与古太阳宫算法不等同。本轮Python pyswisseph2.10.03 FLG_MOSEPH。
W4 数值新负控：1113数字1月15日，Julian local JDN2127596、prolepticGregorian2127589差7；同星期但Sun301.30865778/294.20138318相差7.10727460°跨300°候选宫界。1113 Jul 2LMT，东经135.75，JDUT2127595.20625落UT JDN2127595而地方JDN2127596；1268 22LMT则两个JDN同2184413。
W5 P93中文太阳支宫安命有独立书例，但本轮只做条件输入实验；现代太阳角不得在无古宿界和起点来源时自动填历史宿度。P94源SHA3ae04468708af200328d63900777302192f39937。本地17项测试接本地P93镜像API，不称真实仓库P93完整集成环境测试。远程CI未跑，E3-E5未获。