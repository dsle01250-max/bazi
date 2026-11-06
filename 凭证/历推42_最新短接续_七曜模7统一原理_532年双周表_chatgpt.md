# 历推42短接续｜2026-11-06（ChatGPT-Web）

## 唯一主问题
用户发现跨叙利亚/拜占庭、波斯、阿拉伯三种完整曜日年周期28、7、210都可被7整除。已精确确认机制：
若历法原生完整闰制/月份排列循环P个本历法年，含L民日，则完整曜日回归最短倍数k=7/gcd(7,L)，最短年数T=Pk；应检**累计民日是7的整数倍**而非周期年数一定被7整除。
- Julian P4/L1461(余5)→T28、D10227。
- Persian old365 P1/L365(余1)→T7、D2555。
- Arabic tabular P30/L10631(余5)→T210、D74417；Kushyar闰15 vs al-Fazari闰16仍同周期、AH16历日差1。
- 反例Gregorian P400/L146097(余0)→T400，年数400不能被7整除。NASA Calendars https://eclipse.gsfc.nasa.gov/SEhelp/calendars.html 明证。
- 28/7/210的最小公倍数420**各自历法年**；各过420本历法年后Julian153405d、Persian153300d、Arabic148834d并不等长，不能与中国七曜+60干支的420**民日**混为同一历元。
- 19年7闰≠同曜日！原Romaka19年m228/I7/N7050/q111/D6939周相位+2；中国九执候选c16919年q110/D6940周相位+3；133年两者D48578、周相位+5，都不重合。不能把闰月里的数字7当星期因子。

## 最重要的新历史交叉证据：真实28×19二参数表
van Dalen2021《Kūshyār Jāmiʿ Zīj》校勘本Part IV pp346–347，Table7大斋节/复活节日期：行Seleucid year%28，列(Seleucid year+5)%19，原例y311给行3/列12；两维共同周期lcm(28,19)=532年，历史真实二维算法，不是单靠匹配巧合。源码 https://ptolemaeus.badw.de/files/PAL-Texts_2.pdf?export= ，37MB web截图因400失败，已用可提取全文校。
Latin 457年Aquitaine的Victorius有532年Easter表，国家科学院 https://www.nationalacademies.org/read/10123/chapter/17 和剑桥礼仪学通史 https://www.gutenberg.org/files/60936/60936-h/60936-h.htm 可以直接查；其复现的是教会**表定**月相和儒略星期，不是每532年物理真实月相重合。
古拉丁复活节另有84**年**(3×28)方案，严禁与中国九执132相位导致的84个**普通月**混同。

## 世界历算内生校验而非纯象征
印度Bhaskara I相关算法经1966 Brahmasphutasiddhanta英译编者、Shukla校注说明：先平太阴日→积民日Ahargana，再除7从Friday数曜；若独立已知星期显示前/后一天，可对积日±1。原文英译 https://www.wisdomlib.org/hinduism/book/brahmasphutasiddhanta-by-brahmagupta-introduction/d/doc1616211.html ，现代译者的解释须和梵文原诗节分级。
阿拉伯Kūshyār校勘p345明确weekday notae用于检查Hijri天文/民用历元、实际新月和抄写不确定性，是**计算校验接口**。
星期检查必须来自外部独立日名；若输出自同一错误积日，则是循环自证；如误差相差7日，曜日检验完全检测不到。
中国九执积日%7曜和%60干支可作双输出，但若两者都是从同一错误D产生，不能叫两个独立天文验证。

## 本轮文件
- 备忘/增量备忘_20261106_历推42_七曜因子与532年双模表_积日校验反证_chatgpt.md
- 实验/历推42_七曜因子_532双模表_19年负控_独立曜日校验_chatgpt.py
标准库脚本含四历法最小曜日循环、420年与420日单位、Kushyar y311二维行列与532最小回归、Romaka/九执19和133年反证、weekday独立±1检查及其7日盲点。整数值已独立JS与本地Python复算，GitHub的完整脚本还未跑CI。

## 下一轮唯一真正可证伪的问题
从Kūshyār 28×19二维表的实际大斋节/复活节日期至少选两行不参与调整数据，与Victorius/Dionysius/Bede不同拉丁表做完整年/月/星期/表定月相/大斋首日对照，冻结年号时标、Julian闰日、19年闰月年份及saltus lunae。绝不只凭数值532/19/28认定文化唯一传承。
再回中国《九执历》原生169/429，结合真正**独立**曜日史料区分日期+1/−1；须锁原文寄存器、地方日界、平定朔，657九执与660符天继续分账。
