# 《Carmen Astrologicum》Dykes英译完整蒸馏（Codex，2026-08-30）

> 作者：Codex  
> 对象：`书籍/Carmen_Astrologicum_Dorotheus英译Dykes/ch001.txt`  
> 版本：Benjamin N. Dykes 2019 updated 2nd edition，基于‘Umar al-Tabari阿拉伯传本  
> 边界：补全文标准化覆盖；Hermes旺度/八锚对验只交叉引用，不重复计证。

## 一、覆盖与版本审计

- SHA-256：`4777e7673034e4258777937e26484dcf519e2104c7b5676d66f3cd0a7c063f69`；物理页框`p1-p412` **412/412连续**，文本层非OCR。
- 五卷目录与正文题首双轨闭合：卷一30、卷二37、卷三2、卷四5、卷五44，共 **118/118章**。
- 当前书不是“1世纪希腊原诗的无损直译”。传承链至少是`Dorotheus希腊诗→波斯译→‘Umar al-Tabari阿拉伯编本→Dykes现代英译/编辑`；每层都可能重排、补缺或改写。
- Dykes十节导论、图表和大量题注属于现代编辑层。Appendix A是现代通信，B是现代整理表，C是希腊散文摘录；Glossary、Bibliography、Index也均未计入118章。

## 二、功能簇

| 功能簇 | 卷章 | 章数 | 字符数 | 摘要 |
|---|---:|---:|---:|---|
| 本命基础与星体力量 | 1.1-6 | 6 | 12435 | 三方主、旺度、出生难易、好坏宫与七曜力量 |
| 成长自由与生活状态 | 1.7-12 | 6 | 23915 | 抚育、性别时刻、自由奴役、生活方式 |
| 父母兄弟与诸点 | 1.13-23 | 11 | 46662 | 父母、父母之点、继承、同胞和兄弟之点 |
| 财富地位与星座分类 | 1.24-30 | 7 | 37068 | 财富资产、三方主时期、地位升降及阴阳昼夜星座 |
| 婚姻与婚姻诸点 | 2.1-7 | 7 | 40234 | 婚姻、男女婚姻点、婚次及性关系 |
| 子女与性别 | 2.8-13 | 6 | 15500 | 子女数量、子女之点、男女比例 |
| 相位结构 | 2.14-17 | 4 | 34357 | 三方、刑、冲、六合及其事项效果 |
| 行星会合 | 2.18-23 | 6 | 11421 | 土木火日金水分别与七曜会合 |
| 行星落宫与互容 | 2.24-37 | 14 | 35868 | 日月五星落十二处及进入他星宫位 |
| 寿主与释放法 | 3.1-2 | 2 | 42651 | releaser、house-master、寿限与分配 |
| 年返照与行年 | 4.1 | 1 | 24920 | 逐宫一年profection、年主、返照与过运 |
| 疾病死亡与年度触发 | 4.2-5 | 4 | 54818 | 疾病、死亡、行星相遇和四角在年度盘中的触发 |
| 问占择时基础 | 5.1-6 | 6 | 17317 | 升度快慢、变动双体、昼夜星座和月亮损伤 |
| 建筑交易与请求 | 5.7-16 | 10 | 17564 | 建毁、租赁、买卖土地奴仆牲畜、请托和通信 |
| 婚孕合伙与债务 | 5.17-21 | 5 | 22549 | 婚姻、争执、胎死、合伙、借贷偿还 |
| 旅行船舶消息与结果 | 5.22-29 | 8 | 38739 | 旅行折返、船舶、书信、拘禁和愿望结果 |
| 疾病诉讼失窃与治疗 | 5.30-42 | 13 | 106014 | 病人、诉讼、盗失、逃亡、灵体、医疗和关键日 |
| 遗嘱与月相市场 | 5.43-44 | 2 | 5974 | 遗嘱及月相交点用于买卖贵贱 |

18簇合计118章。

## 三、五卷工程合同

1. **卷一，本命成长与财富**：以出生盘、三方主、旺度、好坏宫和Lots处理成长、父母、兄弟、资产与地位。
2. **卷二，婚育与星位组合**：从婚姻/子女Lots进入相位、行星会合和逐星落宫，是事项主星与planet-in-place规则库。
3. **卷三，寿命**：以releaser与house-master选择寿命主导点和主星，再按黄道分配推进。
4. **卷四，年度激活**：一宫一年profection选择年主，并结合本命根、年返照、过运处理疾病、死亡和年度事件。
5. **卷五，问占与择时**：输入问事/行动时刻，经上升、月亮状态、四角、主星和相位，输出建筑、交易、婚孕、旅行、诉讼、盗失、医疗等具体事项条件。

整机为`真实盘面输入→dignity/place/aspect状态→topic significator/Lot→distribution/profection/transit激活→事项输出`，属于 **real-coupled horoscopic base + significator/time-lord routing**。

## 四、对功能化与天干化曜的意义

- 这里的主星指派不是一种：宫主由星座几何关系产生，Lot主由计算点落宫产生，house-master由寿命条件选出，年主由profection到达宫位产生。
- 卷四明确给出`每一星座一年→到目标年所在星座→取该宫主为年主→回看本命根与年度状态`。这是可执行的时间主星系统，但键是年龄推进和宫位，不是十年干。
- 卷一、二的大量Lots则把父母、婚姻、子女、资产等事项编码为计算点，再由其主星承担事项角色。它与“给题域派主星”同功能，但公式依赖真实上升、日月和行星位置。
- 因此，Dorothean lord/Lot/time-lord功能源可判 **A**；“Carmen直接等于中国十干化曜表”判 **D**。从这些几何/时间主星机制改写为`年干→固定曜→禄暗福耗`的中间转换仍是 **GAP**。

三分法：已由任意公式、昼夜反向、旺度等细节锚锁定的中国七政四余件可判**同源**；只有“事项主星/时间主星”上位结构相似者，只能先判**平行或表面相似**，不能自动升级。

## 五、功能隐藏理论的约束

本书提供可被重键的模块，但不提供中国重键行为本身。要证明“法律压力导致功能隐藏”，仍需中国侧前后文本显示：原输入被删除、角色/输出结构保留，并有年代连续的中间版本。否则只能说工程上可拆、功能上可比，不能把可能性写成已发生的历史事实。

## 六、关键版本风险

- 卷三第一章被Dykes明确讨论为可能含较大波斯插入；不能整章无差别上溯到Dorotheus。
- Dykes在若干章移动或补出标题，例如卷五第2、4、5章；章节结构含现代编辑判断。
- Appendix C的希腊摘录可以校验阿拉伯主体，但不是第二部独立作品，也不能与同书主体重复计证。
- 现代导论中的谱系判断、重建盘和算法补足应与译文分账。

## 七、证据分级

- **A-（当前版本结构）**：412页、五卷118章双轨闭合。
- **A（功能存在）**：三方主、旺度、好坏宫、Lots、相位落宫、释放法、profection年主、年返照、过运与问占择时均可定位。
- **B+（整机模型）**：real-coupled盘面底盘＋事项主星/Lots＋时间主激活。
- **D**：本书直接生成中国十干化曜表。
- **GAP**：希腊原诗完整形态、波斯/阿拉伯各层改写边界、进入中国后的具体十干重键文本。

## 八、118章索引

| 卷章 | 题名 | 物理页 | 功能簇 |
|---:|---|---:|---|
| 1.1 | The knowledge of the seven in longitude and latitude, and the triplicities of the signs and their lords | 79-82 | 本命基础与星体力量 |
| 1.2 | The exaltation of the planets | 82-82 | 本命基础与星体力量 |
| 1.3 | Judgment about the ease of the birth, and hardship for the mother | 82-83 | 本命基础与星体力量 |
| 1.4 | The judgment of the matter of the native s upbringing | 83-84 | 本命基础与星体力量 |
| 1.5 | On the preferability of the places | 84-85 | 本命基础与星体力量 |
| 1.6 | The power of the seven planets | 85-86 | 本命基础与星体力量 |
| 1.7 | The upbringing of natives, and who will have an upbringing, or those for whom an upbringing is not known | 86-89 | 成长自由与生活状态 |
| 1.8 | Knowledge of the hours in males and females | 89-90 | 成长自由与生活状态 |
| 1.9 | The matter of upbringing, again | 90-90 | 成长自由与生活状态 |
| 1.10 | The knowledge of what indicates whether the native and his mother are slaves or free | 90-94 | 成长自由与生活状态 |
| 1.11 | The knowledge of how many will own the native, if he was a slave | 94-95 | 成长自由与生活状态 |
| 1.12 | Looking into the natives upbringing, his condition, and way of life | 95-96 | 成长自由与生活状态 |
| 1.13 | On the knowledge of the parents] | 96-101 | 父母兄弟与诸点 |
| 1.14 | The knowledge of the Lot of fathers | 101-102 | 父母兄弟与诸点 |
| 1.15 | The Lot of the mother | 102-102 | 父母兄弟与诸点 |
| 1.16 | Various topics concerning parents | 102-105 | 父母兄弟与诸点 |
| 1.17 | Knowledge of the death of the natives parents, one of them before his [or her] partner | 105-106 | 父母兄弟与诸点 |
| 1.18 | The knowledge of whether the native will inherit the assets of his father, or not | 106-108 | 父母兄弟与诸点 |
| 1.19 | The knowledge of how many are born to the native s mother | 108-109 | 父母兄弟与诸点 |
| 1.20 | On the matter of siblings | 109-109 | 父母兄弟与诸点 |
| 1.21 | The Lot of siblings | 109-110 | 父母兄弟与诸点 |
| 1.22 | The knowledge of the love of the siblings | 110-110 | 父母兄弟与诸点 |
| 1.23 | The knowledge of the number of brothers and sisters | 110-116 | 父母兄弟与诸点 |
| 1.24 | The knowledge of the matter of the native s good fortune, assets, and sickliness | 116-117 | 财富地位与星座分类 |
| 1.25 | The knowledge of the planets’ distribution of good and evil | 117-117 | 财富地位与星座分类 |
| 1.26 | On judging the matter of good fortune and assets in nativities | 117-125 | 财富地位与星座分类 |
| 1.27 | On the knowledge of the superiority of good fortune | 125-126 | 财富地位与星座分类 |
| 1.28 | The greatness of good fortune and assets | 126-130 | 财富地位与星座分类 |
| 1.29 | The downfall of status, and calamity | 130-135 | 财富地位与星座分类 |
| 1.30 | The knowledge of the male signs and the female ones, and the eastern and western, and the diurnal and nocturnal | 135-136 | 财富地位与星座分类 |
| 2.1 | On marriage | 136-139 | 婚姻与婚姻诸点 |
| 2.2 | The knowledge of the Lot of wedding | 139-140 | 婚姻与婚姻诸点 |
| 2.3 | The knowledge of the Lot of wedding in the nativity of women | 140-142 | 婚姻与婚姻诸点 |
| 2.4 | The Lot of marriage | 142-147 | 婚姻与婚姻诸点 |
| 2.5 | The knowledge of how many women he will marry | 147-150 | 婚姻与婚姻诸点 |
| 2.6 | The knowledge of a Lot of wedding of the night and the day | 150-151 | 婚姻与婚姻诸点 |
| 2.7 | The knowledge of sodomy | 151-153 | 婚姻与婚姻诸点 |
| 2.8 | An exposition of the matter of children | 153-153 | 子女与性别 |
| 2.9 | The knowledge of the number of children | 153-154 | 子女与性别 |
| 2.10 | The knowledge of the Lot of children | 154-156 | 子女与性别 |
| 2.11 | The Lot of transit in nativities | 156-156 | 子女与性别 |
| 2.12 | The knowledge of females and males | 156-158 | 子女与性别 |
| 2.13 | The knowledge of whether females or males are more numerous | 158-159 | 子女与性别 |
| 2.14 | The aspect of the triplicities | 159-163 | 相位结构 |
| 2.15 | The square | 163-169 | 相位结构 |
| 2.16 | On the aspect of the planets from the opposition | 169-173 | 相位结构 |
| 2.17 | The aspect of the planets from the sextile | 173-174 | 相位结构 |
| 2.18 | Saturn, if he was with one of the seven | 174-175 | 行星会合 |
| 2.19 | If Jupiter was with one of the seven | 175-176 | 行星会合 |
| 2.20 | If Mars is with one of the seven | 176-177 | 行星会合 |
| 2.21 | If the Sun is with one ofthe seven | 177-177 | 行星会合 |
| 2.22 | If Venus is with one of the seven | 177-178 | 行星会合 |
| 2.23 | If Mercury is with one of the seven | 178-178 | 行星会合 |
| 2.24 | The knowledge of the places of the planets | 178-179 | 行星落宫与互容 |
| 2.25 | The Moons alighting in the places | 179-179 | 行星落宫与互容 |
| 2.26 | The Suns alighting in the places | 179-180 | 行星落宫与互容 |
| 2.27 | Saturn s alighting in the places | 180-181 | 行星落宫与互容 |
| 2.28 | Jupiter’s alighting in the places | 181-183 | 行星落宫与互容 |
| 2.29 | Marss alighting in the places | 183-184 | 行星落宫与互容 |
| 2.30 | Venus’s alighting in the houses | 184-187 | 行星落宫与互容 |
| 2.31 | Mercury’s alighting in the places | 187-187 | 行星落宫与互容 |
| 2.32 | Saturn’s alighting in a house other than his own | 187-188 | 行星落宫与互容 |
| 2.33 | Jupiter’s alighting in a house other than his own | 188-189 | 行星落宫与互容 |
| 2.34 | Mars’s alighting in a house other than his own | 189-190 | 行星落宫与互容 |
| 2.35 | Venus’s alighting in a house other than her own | 190-190 | 行星落宫与互容 |
| 2.36 | Mercury’s alighting in a house other than his own | 190-191 | 行星落宫与互容 |
| 2.37 | Each planet’s alighting in the house of another | 191-194 | 行星落宫与互容 |
| 3.1 | The releaser and house-master | 194-207 | 寿主与释放法 |
| 3.2 | The releaser | 207-215 | 寿主与释放法 |
| 4.1 | On the revolution of years | 215-224 | 年返照与行年 |
| 4.2 | On illness | 224-233 | 疾病死亡与年度触发 |
| 4.3 | On death | 233-238 | 疾病死亡与年度触发 |
| 4.4 | On the arrival of the planets to each other in the revolution of years | 238-246 | 疾病死亡与年度触发 |
| 4.5 | On the stakes | 246-248 | 疾病死亡与年度触发 |
| 5.1 | Introduction | 248-249 | 问占择时基础 |
| 5.2 | The judgment of the crooked and the straight | 249-250 | 问占择时基础 |
| 5.3 | The judgment of the convertible signs | 250-251 | 问占择时基础 |
| 5.4 | The judgment of the twin signs | 251-251 | 问占择时基础 |
| 5.5 | The judgment of the diurnal and the nocturnal | 251-251 | 问占择时基础 |
| 5.6 | The corruption of the Moon | 251-256 | 问占择时基础 |
| 5.7 | On someone wanting to build a building | 256-256 | 建筑交易与请求 |
| 5.8 | A building, if you wanted its destruction | 256-257 | 建筑交易与请求 |
| 5.9 | On leasing | 257-259 | 建筑交易与请求 |
| 5.10 | Buying and selling | 259-260 | 建筑交易与请求 |
| 5.11 | The buying of land | 260-261 | 建筑交易与请求 |
| 5.12 | The buying of slaves | 261-263 | 建筑交易与请求 |
| 5.13 | The buying of animals | 263-263 | 建筑交易与请求 |
| 5.14 | If you wanted to emancipate a slave | 263-265 | 建筑交易与请求 |
| 5.15 | If you wanted to seek something needed or a gift (or something else) from a ruler or man | 265-265 | 建筑交易与请求 |
| 5.16 | If you wanted to write to a man, or wanted to teach a man knowledge or writing | 265-266 | 建筑交易与请求 |
| 5.17 | Marriage and sex | 266-271 | 婚孕合伙与债务 |
| 5.18 | The betrothal of women, and a woman for whom quarreling and shouting is introduced between her and her husband, so that she leaves her home publicly | 271-273 | 婚孕合伙与债务 |
| 5.19 | A pregnant woman, if her child has died in her belly | 273-273 | 婚孕合伙与债务 |
| 5.20 | Entering into a partnership | 273-275 | 婚孕合伙与债务 |
| 5.21 | Debt, and the payment for it | 275-277 | 婚孕合伙与债务 |
| 5.22 | Travel | 277-279 | 旅行船舶消息与结果 |
| 5.23 | Turning away from the journey | 279-281 | 旅行船舶消息与结果 |
| 5.24 | The buying of ships and the building of them | 281-282 | 旅行船舶消息与结果 |
| 5.25 | The inception of building a ship | 282-283 | 旅行船舶消息与结果 |
| 5.26 | On pushing the ship into the water | 283-288 | 旅行船舶消息与结果 |
| 5.27 | The arrival of a book, report, or letter | 288-289 | 旅行船舶消息与结果 |
| 5.28 | Bondage and fetters | 289-293 | 旅行船舶消息与结果 |
| 5.29 | The judgment on what will not come to be after the matter he hopes for, or what is like that of matters | 293-293 | 旅行船舶消息与结果 |
| 5.30 | A question about sick people | 293-294 | 疾病诉讼失窃与治疗 |
| 5.31 | The inception in all things | 294-295 | 疾病诉讼失窃与治疗 |
| 5.32 | The condition of the sick person | 295-296 | 疾病诉讼失窃与治疗 |
| 5.33 | The natives assets and their condition | 296-297 | 疾病诉讼失窃与治疗 |
| 5.34 | In which is the clarification of the matter of two opponents, if they argue or raise it with a judge: which of them will be successful, and which of them will be defeated | 297-302 | 疾病诉讼失窃与治疗 |
| 5.35 | Whether a man would leave his land | 302-302 | 疾病诉讼失窃与治疗 |
| 5.36 | If you wanted to know the matter of a theft committed, or something lost, whether he would gain control over the stolen object or not | 302-318 | 疾病诉讼失窃与治疗 |
| 5.37 | The runaway | 318-329 | 疾病诉讼失窃与治疗 |
| 5.38 | The treatment of spirits | 329-329 | 疾病诉讼失窃与治疗 |
| 5.39 | One wanting to preserve his health, or drink a laxative treatment, and the rest of what he is treated with, of what restores health in him from vomiting or laxatives | 329-330 | 疾病诉讼失窃与治疗 |
| 5.40 | One wanting to cut something from his body with an iron tool or scalpel, or to bloodlet a vein | 330-331 | 疾病诉讼失窃与治疗 |
| 5.41 | If there was an infection in the eye or a veil over it, or something of what is treated with iron | 331-331 | 疾病诉讼失窃与治疗 |
| 5.42 | Illnesses, as Qitrinus al-Sadwali stated, and I have taken this statement from him | 331-341 | 疾病诉讼失窃与治疗 |
| 5.43 | The will | 341-342 | 遗嘱与月相市场 |
| 5.44 | On elucidating the phases of the Moon, and the Head of the Dragon and its Tail—and it is indicative for selling, buying, cheapness, and expensiveness | 342-343 | 遗嘱与月相市场 |

## 九、产物

- `五卷章节索引_20260830_CarmenDykes_codex.tsv`
- `功能簇表_20260830_CarmenDykes_codex.tsv`
- `版本附录分层审计_20260830_CarmenDykes_codex.tsv`
- `关键词接口审计_20260830_CarmenDykes_codex.tsv`
- `工具/CarmenDykes完整蒸馏_codex.py`
