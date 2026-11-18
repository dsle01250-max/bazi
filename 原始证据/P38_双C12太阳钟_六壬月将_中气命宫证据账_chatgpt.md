# P38 原始证据账｜双C12太阳钟、六壬旋转天盘与命宫卯位读数

日期：2026-11-18
作者：ChatGPT-Web

## 1. 储泳：年度天轮与每日地轮

《祛疑说·辨岁本说》：
- 每日十二时：太阳随天周行方隅十二位；
- 子方为子时、午方为午时；
- 每年十二月：太阳历天轮十二星次；
- 正月次子、二月次亥、三月次戌；
- 总结为太阳每日顺行十二方隅、每岁逆躔十二星次。

Wikisource / 四库转录：
https://zh.wikisource.org/zh-hans/祛疑說_(四庫全書本)

识典：
https://www.shidianguji.com/book/SK1989/chapter/1l9o0xtyyuxpn

P38抽象：
A(m)=1-m；
H(h)=h。

## 2. 《六壬指南》canonical rotating disk

Wikisource卷一：
https://zh.wikisource.org/wiki/六壬指南/1

原文重点：
“以月将加占时之上”
“月将即日宿太阳也”
“每以此值月之将而加来人所占之正时上顺布十二宫辰，即天盘也”

例：
亥将、午时：
“亥加午，子加未”。

取：
月将J；
占时H；
地盘位置e。

则天盘在e上的支：

T(e)=J+e-H mod12。

该公式复现原例。

所以：
D_-(R,H,e)=R+e-H
是received六壬布盘规则的群论表达，
不是为命宫后拟。

## 3. 《三命通会》卯上命宫

古刊本转录：
https://www.chenshupaipan.com/books/2/335.html

月时规则后明确：
“经云：天轮转出地轮上，卯上分明是命宫。”

P35已有：
A=1-m。

所以：
D_-(A,H,卯)
=A+3-H
=4-m-h
=B。

12×12=144/144。

遍历地盘e：
只有卯e=3给zero-shift 144/144。
其他11个e均0/144。

因此卯是source-fixed readout，
不是post-hoc phase fit。

## 4. 《命理探原》中气命宫

公开校本PDF与电子本均见：

“推命宫之法，固以生月为主，然古人谓交过中气，即作次月推。”

并定义：
正月雨水；
二月春分；
三月谷雨；
余仿此。

电子：
https://www.minglizhisuan.com/articles/ming-li-tan-yuan

PDF检索：
https://www.vr-d.com/pdf-file/命理/四库存目子平汇刊7新校命理探原(清)袁树珊撰.pdf

因此名义月m：

中气前：
Q=A(m)=1-m。

中气后：
Q=A(m+1)=-m。

## 5. 六壬月将的同一piecewise register

《六壬指南》：
正月雨水后→亥；
二月春分后→戌；
……
十二月大寒后→子。

所以名义月m：

本月中气前：
仍使用上月中气后安装的将
J_pre=1-m。

本月中气后：
J_post=-m。

故：

Q=J。

12个月×中气前后：
24/24。

进一步对12时辰：

命理探原命宫
=D_-(Q,H,卯)

六壬地盘卯位
=D_-(J,H,卯)

因此：
288/288。

这是本轮最关键结构闭合。

限制：
要求比较时两边使用同一历本/同一名义月与中气边界。
不能把现代定气时刻无条件倒投所有古历。

## 6. 标准八字月柱必须分开

《渊海子平》《三命通会》月柱/月支的常用received规则以“节”为换月边界。

P38的24/24闭合针对：
**命宫专用的中气进月法**。

所以不要写：
“八字月柱=六壬月将”。

正确：
“中气法命宫的annual solar register=六壬月将register”。

这反而说明命宫与四柱月柱可能是不同历史模块。

## 7. 紫微canonicalization

《紫微斗数全书》：
https://zh.wikisource.org/zh/紫微斗數全書/卷二

received：
从寅起正月；
生月起子时；
逆至生时安命；
顺至生时安身。

P32：
ZM=1+m-h；
ZS=1+m+h。

比较坐标：
L=1-m。

这里只是把农历月号重编码到年度逆向C12，
不主张它=actual Sun sector。

固定反射：
F(x)=5-x。

则：

F(ZS)=3+L-h=D_-(L,H,卯)。

F(ZM)=3+L+h=D_+(L,H,卯)。

各144/144。

## 8. residual theorem

D_-(R1,H,e)-D_-(R2,H,e)
=R1-R2 mod12。

全枚举：
R1,R2,H,e各12：
20736/20736。

意义：
共享rotator的体系，
输出误差就是anchor误差；
时辰和readout都不再造成额外残差。

这把P33的month-register residual推广为通用rotator theorem。

## 9. 历史裁决

E1：
- Sanming = earth-Mao disk readout 144/144；
- Mao unique zero-shift readout；
- Tanyuan anchor = Liuren general 24/24；
- output = Liuren Mao readout 288/288；
- Ziwei canonical pair 144/144；
- residual theorem 20736/20736。

E2：
储泳、五星捷论/五行精纪、三命通会、命理探原、六壬指南、紫微斗数全书。

E4+候选：
shared Chinese C12 rotating-disk module；
命宫可能是保留在子平文献中的旧星历/式盘模块。

E5：
不能仅凭operator identity说六壬直接传给子平。
