# P34 原始证据账｜西天韦斯—星学大成—三命通会命宫文本桥与太阳季节代理

日期：2026-11-18
作者：ChatGPT-Web

## 1. 《西天韦斯经》

Bill M. Mak 2014, SCIAMVS 15, p.140。

原文核心：
“但问生时日宿宫，加向时辰回视东。
天轮转出地轮上，卯上分明是命宫。”

Mak解释：
- 日宿宫 = birth-time Sun-dwelling zodiac sign；
- 天轮 / 地轮 = ecliptic / horizon；
- 东方卯位为Ascendant；
- 十二places从东方起，以地支逆序表示；
- 内容与Dorotheus高度平行。

Mak英文中的“from sunrise”带解释性补充；中文原句没有直接写“日出为零点”。
因此P34只固定anchor+time+East结构，不锁死精确time zero。

来源：
https://www.sciamvs.org/files/SCIAMVS_15_105-169_Mak.pdf

## 2. 《三命通会》卷二

Wikisource / 古刊转录均见：

先以出生月逆排，再把出生时加临，顺行至卯安命宫。

紧接：
“经云：天轮转出地轮上，卯上分明是命宫。”

来源：
https://zh.wikisource.org/zh-hant/%E4%B8%89%E5%91%BD%E9%80%9A%E6%9C%83/%E5%8D%B7%E4%BA%8C

重要：
三命通会不是现代研究者替它解释成Asc传统；
文本自己引用天轮/地轮/卯命宫公式。

## 3. 《星学大成》的双重证据

同为万民英received corpus。

### 安命论

明确写：
“星家源流以太阳为命之所自出”。

并批评：
把太阳一般化为卯出只是“大较”，以此例人安命会“不准”。

又明确指出：
冬夏日出可在寅/辰；
安命应随太阳实际出时迁移；
太阳过宫毫厘之差即可令宫分判然不同。

这是一份对“等步粗化命宫”的内部批评。

### 三辰论十二位高下歌

又见：

“当生日看在何宫，加向元时回视东；
天轮自转地轮定，卯上长为命所宗。”

与Yusi句式同族。

来源：
https://zh.wikisource.org/zh-hant/%E6%98%9F%E5%AD%B8%E5%A4%A7%E6%88%90_%28%E5%9B%9B%E5%BA%AB%E5%85%A8%E6%9B%B8%E6%9C%AC%29/%E5%85%A8%E8%A6%BD

## 4. T1308《七曜攘灾决》卷中

CBETA T21n1308_p0452b05-09：

“若白日生人，日所在宫中……若夜生人，月所在宫中……
以所生时所在宫……为本命宫，余十一宫可准知之。
故十二位充天番时，随人不定也。”

来源：
https://cbetaonline.dila.edu.tw/zh/T21n1308_002

前文标“长保元年三月五日”，应视为日本传本999材料层，不冒充初编者原文。

exact“后卯时上宫”的句法仍OPEN。

## 5. 农历month number为何是solar-season proxy

香港天文台说明：
- 农历是阴阳历，基础同时包括朔望月和回归年；
- 每月以朔开始；
- 二十四节气按太阳黄经；
- 没有中气的月份成为闰月。

来源：
https://www.hko.gov.hk/sc/gts/time/calendarinfo.htm
https://www.hko.gov.hk/sc/gts/time/24solarterms.htm

因此：
“月从新月开始”不等于“月份编号=Moon sign”。

月份编号同时受太阳季节与中气/置闰约束。

## 6. P34现代信息量结果

2024-2042，6940日。

Ziwei received month vs Sun sign：
- MI=2.589120584 bits；
- normalized MI=0.722330907；
- 每个月号的单一最佳Sun sign 3775/6940=54.3948%；
- 两个最佳相邻Sun signs 6939/6940=99.9856%。

Ziwei month vs instantaneous Moon sign：
- MI=0.019860374 bits；
- normalized MI=0.005540515；
- top1=886/6940=12.7666%；
- top2=1561/6940=22.4928%。

所以：
Ziwei birth-month number强编码solar season；
几乎不编码instantaneous Moon sign。

## 7. rotator signature

历史zodiac→branch固定码：
Aries=戌，Taurus=酉，……Pisces=亥。

因此zodiac sign前进1：
branch code后退1。

理想equal-step Sun+time：
anchor +1 → branch -1；
hour +1 → branch -1。

子平B=4-m-h：
(-1,-1)。

反射后的Ziwei身宫：
5-(1+m+h)=4-m-h：
(-1,-1)。

Ziwei命宫1+m-h：
(+1,-1)。

所以：
Bazi / reflected Ziwei shengong 与Sun+time co-rotator同签名；
Ziwei minggong是counter-rotating conjugate。

## 8. true Asc负控

P19/P20已证明：
离散子平命宫不能全球等同真实Asc。

P19 192格：
Lahiri 133/192；
0N=48/48；
55N=16/48。

P20 2688格：
dynamic Lahiri=1344/2688=50%。

缺项：
纬度、不等时上升、历元岁差等。

因此P34只主张：
rotator topology / direction fingerprint，
不主张精确地平几何。

## 9. 证据裁决

新增最强证据：
不是“算出来很像”，而是《三命通会》离散月时命宫公式自己引用与Yusi同族的“天轮/地轮/卯上命宫”句。

再加《星学大成》同一万民英语境对太阳真实升度与粗化规则的明确区分，
“Sun/horizon continuous anchor -> month/time discrete proxy”的功能替换假说显著增强。

但：
Yusi -> Sanming直接抄写仍未证；
可能存在命宫经/三辰论等中介。

评级：
E1 algebra/computation；
E2 text；
E4 strong functional inheritance；
E5 direct genealogy not established。
