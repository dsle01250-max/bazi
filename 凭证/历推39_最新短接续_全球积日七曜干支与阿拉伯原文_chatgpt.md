# 历推39最短接续｜2026-11-06 ChatGPT-Web

## 纠偏：永久纳入全球积日算法比较
用户明确纠正：不要只在中国/日本之间检积日/七曜；必须同时研究印度Ahargaṇa、希腊罗马天文历元与行星七日周、波斯/粟特摩尼教日名、阿拉伯语历算以及中日历法，并以用户已建立的“全球计算驱动可证伪框架”比较。**积日法不是中国独有**；商代六十干支为本土早期连续日序，唐七曜是另一层符号/主日接口。

## 最强原典及数学层级
- 印度《五部历书》Romaka I.8–10：I=floor(7m/228), N=30(m+I)+t, D=N−floor((11N+514)/703)，梵文与译注 https://www.wisdomlib.org/hinduism/book/indian-astronomy-a-source-book/d/doc1621553.html。
- 比鲁尼《印度志》**阿拉伯语原文转录**第349页直接保存原Romaka 7/228、11N+514与703和加减顺序 https://najafdesertlibrary.com/book/%D8%AA%D8%AD%D9%82%D9%8A%D9%82-%D9%85%D8%A7-%D9%84%D9%84%D9%87%D9%86%D8%AF/v/1/p/349 。这是阿拉伯文献对印度算法的**保存与复制**，不能冒充第三套独立观测。
- 同书英译II p46–49明确Ahargaṇa民用积日÷7求星期 https://www.columbia.edu/cu/lweb/digital/collections/cul/texts/ldpd_5949073_002/pages/ldpd_5949073_002_00000055.html。
- 同书英译I p213–214记印度曜日日月火水木金土、穆斯林天文学家行星主时、印度与西亚对夜主星的计算规则差异，并以“太阳至上升点角距离÷15”求主时 https://www.columbia.edu/cu/lweb/digital/collections/cul/texts/ldpd_5949073_001/pages/ldpd_5949073_001_00000269.html 。
- 《宿曜经》七曜直日历品“问胡及波斯并五天竺人”，原文直接包含三种语言名表；**没直接列西欧/阿拉伯为输入译本** https://www.shidianguji.com/zh/book/K1367/chapter/1kkt2w9qr2j2j 。
- 罗马实际七曜周及行星小时链：Cassius Dio 37.18–19 等，学术考据 https://doi.org/10.1017/S0068246217000356 。行星时序土木火日金水月，24 mod7=3，推出日月火水木金土；多文明名字同序具有信息量。
- 托勒密365日埃及历、前747纳波那萨尔历元→天文积日 https://webspace.science.uu.nl/~gent0113/astro/almagestephemeris_main.htm 。现代Julian Day/JDN是以后1583Scaliger加19世纪逐日化的工具，不是古希腊已持有现代JDN零点。
- 伊朗—粟特摩尼教材料也使用七曜周，另祆教365日官方历通常无星期 https://www.iranicaonline.org/articles/hafta-week-history-of-the-weeky-calendar-in-iran-1/ 。
- 商代干支60日早已存在 https://www.cambridge.org/core/books/abs/archaeology-of-measurement/evolution-of-the-calendar-in-shang-china/C6465ACCE5ACC6D6EF27922B8665EAA4 。

## 数学复验与反例
- D固定时曜=(D+p7) mod7、干支=(D+p60) mod60，合并周期lcm(7,60)=420。该结果对全部7×60种相位都成立，**不能当作420日同源历史证据**。
- 固定807-02-14儒略JDN2015859，曜Sunday（日曜），干支壬辰(index28)；以806-01-24丙寅历史锚校干支相位p60=49，420日后必再同标签。
- Romaka505→657八19年章余514→165；九执657原文候选169仍差4/703，绝不可借全球比对把差额消失。中国置闰132、空日余169/429不同于Romaka，受历推33—38原史文条件约束。
- **来源非独立性**：梵文Romaka和比鲁尼的阿拉伯语Romaka是跨语言保留同算法，而非两家独立发明。一般除7求曜日和420联合循环判别力较低；同时出现7/228+11/703+514+算子顺序更强。

## 新文件及下一步唯一实验
- 备忘/增量备忘_20261106_历推39_全球积日法与七曜干支跨文明算法矩阵_chatgpt.md
- 实验/历推39_全球七曜行星时_积日双余数_跨文明负控_chatgpt.py
- 下一轮冻结四文明**原生纪元+日界+小时规则**，在一张表重建印度Romaka/Khanda-khadyaka、托勒密纳波那萨尔埃及历元、波斯阿拉伯Al-arkand、唐《九执历》。用不参与调参的两次独立交食/观测日期先锁，然后同时核算曜、干支、月相及参数中间余数；特别检验比鲁尼所载日主星跨昼夜处理差异。不可用现代JDN直接冒充古历原式，也不可倒置11世纪比鲁尼到8世纪唐朝的输入方向。
