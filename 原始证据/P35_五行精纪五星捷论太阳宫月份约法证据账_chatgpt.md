# P35 原始证据账｜《五行精纪》太阳宫→月份约法与《三命通会》命宫公式的南宋文本桥

日期：2026-11-18
作者：ChatGPT-Web

## 1. 决定性原文：《五行精纪》卷二十八

公开转录与本仓库received文本均见：

“凡起命宫，看当生太阳在何宫，以本生时加太阳顺数见卯为命宫，如当生是卯时，即太阳在处，便是命宫，约法正月太阳在子，二月在亥，一月一移，依次数之。”

随后：
“起身宫例……”
“求太阴星约法……”
该组末尾标：
“并五星捷论”。

本仓库：
书籍/五行精纪/ch031.txt
（文件序号与原卷标题不一致；正文自身为卷二十八内容。）

外部电子转录：
- Chinese Text Project《五行精纪》第廿八卷：
  https://ctext.org/wiki.pl?chapter=94982
- 识典古籍《五行精纪》卷二十八：
  https://www.shidianguji.com/book/NGJ8922621209348/chapter/1lnvyw4kwhanc

证据解释：
同一received规则显式存在两层：
DIRECT：actual Sun palace；
APPROX：monthly lookup proxy（“约法”）。

## 2. 《五行精纪》书目时间

国家数字典藏元数据：
作者廖中，朝代宋。

公开校订资料记录：
- 廖中字伯礼；
- 周必大庆元二年（1196）序已记廖中汇集诸家成《精纪》；
- 绍定元年（1228）岳珂序/刊行传统。

因此：
全书编纂层可放南宋。

版本警告：
现存可访问本多是后世抄本/整理本。
“南宋编纂”不能自动等于“现存每字都无后增”。

但本段的source label“并五星捷论”必须保留，后续做传本比勘。

来源：
https://catalog.digitalarchives.tw/item/00/61/2a/a1.html
以及公开校订序资料。

## 3. 《灵台经》较早天文节点

〈飞配诸宫〉：

“紫唐经云：以太阳所在之宫宿为命宫，以加时所至之宿，便为命宿。”

又：

“都例经云：天轮初出地平际，卯上星辰为命宫。”

这明确保留：
Sun palace + time + eastern horizon / Mao。

《灵台经》通常定唐宋间；现本收《正统道藏》，相关书目传统见南宋。

来源：
https://zh.wikisource.org/zh-hant/%E9%9D%88%E8%87%BA%E7%B6%93
https://zh.daoinfo.org/index.php?title=%E9%9D%88%E8%87%BA%E7%B6%93

## 4. 《西天韦斯经》/《三辰论》

Mak 2014校订：
Yusi：
“但问生时日宿宫，加向时辰回视东；
天轮转出地轮上，卯上分明是命宫。”

并列《星学大成》三辰论：
“当生日看在何宫，加向元时回视东；
天轮自转地轮定，卯上长为命所宗。”

Mak把它们与Dorotheus I.5并列讨论。

来源：
Bill M. Mak, SCIAMVS 15 (2014), pp.140ff.
https://www.sciamvs.org/files/SCIAMVS_15_105-169_Mak.pdf

P35限定：
现存Yusi文本经明代汇编保存；
“formula family古老”与“现传每句可直接定唐”分开。

## 5. 《三命通会》

received卷二：
- 子上正月；
- 亥上二月；
- 戌上三月……
- 再以生时加临；
- 顺行至卯安命。

并紧接：
“经云：天轮转出地轮上，卯上分明是命宫。”

来源：
https://zh.wikisource.org/zh-hant/%E4%B8%89%E5%91%BD%E9%80%9A%E6%9C%83/%E5%8D%B7%E4%BA%8C

## 6. 代数闭合

取支编号：
子=0…亥=11；
卯=3；
月m=1..12；
时h=子0..亥11。

《五行精纪》约法太阳宫：
S = 1-m mod12。

其命宫：
M = S + (3-h)
  = 4-m-h mod12。

P32《三命通会》：
B = 4-m-h mod12。

完整144格：
M=B，144/144。

所以：
《三命通会》的month+hour命宫不是仅“类似”南宋太阳命宫约法；
在该坐标下就是同一算法。

## 7. 明代扩散负控/旁证

《星平会海》：
“不问男女，每从子上起正月，逆行至本生月住。又从生月上，顺数生时遇卯，即安命也。”

《演禽通纂》也保存同构“子上正月→逆月→顺时→卯安命”。

两书都属明代匿名/层累汇编，年代不够精细。
它们证明proxy rule广泛扩散，但不改善南宋terminus。

## 8. “命宫经”标签

清《古今图书集成》转录该段时写：
“《命宫经》云：天轮转出地轮上，卯上分明是命宫。”

常见《三命通会》本只作“经云”。

所以当前登记：
raw later source label = 命宫经；
independent pre-Ming book existence = NOT YET PROVEN。

来源：
https://zh.wikisource.org/zh-hans/%E6%AC%BD%E5%AE%9A%E5%8F%A4%E4%BB%8A%E5%9C%96%E6%9B%B8%E9%9B%86%E6%88%90/%E5%8D%9A%E7%89%A9%E5%BD%99%E7%B7%A8/%E8%97%9D%E8%A1%93%E5%85%B8/%E7%AC%AC597%E5%8D%B7

## 9. 《五星捷论》北宋候选

赵江红，2023：
《星平合参：域外星命术的本土化路径》，《宋史研究论丛》2023(3):123-137。

文中明确以“疑”提出：
《五星捷论》可能就是《秘书省续编到四库阙书目》中的《捷要经》，约成于北宋。

P35只登记为：
SCHOLARLY HYPOTHESIS / OPEN。

来源：
DOI 10.16764/b.cnki.ssyjlc.2023.0082

## 10. 证据裁决

已证：
- 南宋received文本中显式存在 actual Sun palace -> “约法” month proxy；
- proxy后端仍是birth time -> Mao rotator；
- 与Sanming month+hour公式144/144恒等。

因此：
Chinese internal anchor substitution = E2+ textual + E1 algebra CLOSED。

未证：
- 五星捷论独立原本；
- 五星捷论=捷要经；
- Yusi/Dorotheus→五星捷论的唯一传播链；
- 命宫经作为独立早期书名。

ultimate cross-cultural genealogy E5 remains OPEN。
