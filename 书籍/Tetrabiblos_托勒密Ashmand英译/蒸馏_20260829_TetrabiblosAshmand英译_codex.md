# 《Tetrabiblos》Ashmand英译完整蒸馏（Codex，2026-08-29）

> 作者：Codex  
> 对象：`书籍/Tetrabiblos_托勒密Ashmand英译/ch001.txt`  
> 版本层：Claudius Ptolemy四卷；J. M. Ashmand 1822英译；Global Grey 2018电子版  
> 边界：补全文覆盖，不重做Hermes八锚对验。

## 一、版本与结构审计

- 当前文件SHA-256：`fd9a72c2c3fcdf14429c8bd3b916fb44a091cf0abd1e6ef3fb725abe695a13b4`；页框`p1-p246` **246/246连续**。
- 四卷正文分别为27、14、19、10章，合计 **70/70章闭合**；没有用译者序或附录凑章数。
- 文本至少三层：托勒密四卷正文、1822 Ashmand译注、2018 Global Grey包装。Ashmand序中的占星史叙述和大量脚注不是托勒密原文。
- 附录含两项《Almagest》摘录、`Centiloquy`百条和黄道平面图。它们可作接受史/辅助材料，但不属于《Tetrabiblos》四卷70章主体，必须隔离。

## 二、功能簇

| 功能簇 | 卷章 | 章数 | 字符数 | 摘要 |
|---|---:|---:|---:|---|
| 知识论与预知边界 | 1.1-3 | 3 | 37600 | 论证天文/占星知识的可得范围与用途 |
| 星曜恒星季节与四角性质 | 1.4-13 | 10 | 24352 | 行星吉凶阴阳昼夜、日距、恒星、季节与四角 |
| 星座配置与尊贵体系 | 1.14-27 | 14 | 43095 | 星座分类、相互配置、宫主、三方、旺、界、面与应用分离 |
| 世俗占星总则与地理分野 | 2.1-4 | 4 | 37256 | 气候地域、三方行星与恒星的区域familiarity |
| 食彗事件判定 | 2.5-10 | 6 | 31579 | 日月食、受影响区域、时间、对象类别、性质、颜色与彗星 |
| 年度朔与天气 | 2.11-14 | 4 | 21894 | 岁首新月、星座天气性质、局部天气与流星 |
| 本命输入与上升度 | 3.1-4 | 4 | 19018 | 受孕/出生、上升度和本命论分区 |
| 家庭与出生状态 | 3.5-10 | 6 | 30998 | 父母、兄弟、性别、双生、异常出生与不育成 |
| 寿命与推运 | 3.11-15 | 5 | 37958 | 寿命、prorogatory places、Part of Fortune和推运方式示例 |
| 身体与心智 | 3.16-19 | 4 | 46334 | 体貌气质、疾病损伤、心智品质与精神疾病 |
| 财富地位与职业 | 4.1-4 | 4 | 20282 | 财富、等级、职业事项的主星与条件 |
| 婚子友敌与旅行 | 4.5-8 | 4 | 28961 | 婚姻、子女、友敌、旅行等社会关系 |
| 死亡方式 | 4.9 | 1 | 10165 | 死亡性质、地点和相关星位条件 |
| 时期分配 | 4.10 | 1 | 17829 | 按主导星与周期划分人生时间 |

14簇合计70章。

## 三、四卷各自的工程合同

### 3.1 第一卷：公共算子库

输入行星、恒星、太阳关系和黄道星座，建立吉凶、阴阳、昼夜、尊贵、界、三方、相位及应用/分离等公共算子。后续三卷调用这套状态语言。

### 3.2 第二卷：国家、地域与天气

输入气候区、地理区域、食、彗星、岁首新月与流星，经区域familiarity、时间和颜色/形态分类，输出国家人群、物种和天气事件。它是mundane astrology，不应与个人本命章混为一套输入。

### 3.3 第三卷：出生、家庭、寿命与身心

输入受孕/出生时刻、上升度和行星位置，经父母兄弟、性别双生、寿命、prorogation、Part of Fortune等模块，输出家属、身体、疾病和心智事项。

### 3.4 第四卷：社会事项与人生时期

按财富、等级、职业、婚姻、子女、友敌、旅行、死亡分题，最后用periodical divisions进行时间分配。整机是`real-coupled astronomical geometry + dignity/aspect operators + topic significators + directing/time division`。

## 四、与功能化框架的关系

- 《Tetrabiblos》可直接证明希腊化体系中存在宫主、三方主、旺、界、面、相位、事项主星与时期分配等功能件。
- 与中国七政四余逐技法出现相同任意细节时，可以判同源；只有上位功能相似时，仍可能是平行或表面相似。Hermes既有旺度与宿曜/聿斯锚负责具体裁决，本批不重复升级。
- 四卷并没有中国式`年干十键→十曜→禄暗福耗`表。托勒密提供的是几何位置与主星算子库，不能直接等同天干化曜。
- 因此：希腊化功能源为 **A**；《Tetrabiblos》直接生成中国年干化曜判 **D**；从功能库到年干重键的具体传播/改写文本仍 **GAP**。

## 五、功能隐藏理论的可用边界

本书显示一个技术体系可以被拆为输入、公共算子、事项路由与时间激活四层。若中国材料只保留事项角色而替换真实位置输入，可以描述为功能重写候选；但“宋禁必然导致这次重写”仍须法律条文、执行记录、前后技术文本和转换表共同证明，不能由结构可拆性反推历史因果。

## 六、四卷70章索引

| 卷章 | 题名 | 页框 | 功能簇 |
|---:|---|---:|---|
| 1.1 | PROEM | 22-23 | 知识论与预知边界 |
| 1.2 | KNOWLEDGE MAY BE ACQUIRED BY ASTRONOMY TO A CERTAIN EXTENT | 23-30 | 知识论与预知边界 |
| 1.3 | THAT PRESCIENCE IS USEFUL | 30-36 | 知识论与预知边界 |
| 1.4 | THE INFLUENCES OF THE PLANETARY ORBS | 36-38 | 星曜恒星季节与四角性质 |
| 1.5 | BENEFICS AND MALEFICS | 38-39 | 星曜恒星季节与四角性质 |
| 1.6 | MASCULINE AND FEMININE | 39-40 | 星曜恒星季节与四角性质 |
| 1.7 | DIURNAL AND NOCTURNAL | 40-41 | 星曜恒星季节与四角性质 |
| 1.8 | THE INFLUENCE OF POSITION WITH REGARD TO THE SUN | 41-42 | 星曜恒星季节与四角性质 |
| 1.9 | THE INFLUENCE OF THE FIXED STARS | 42-45 | 星曜恒星季节与四角性质 |
| 1.10 | CONSTELLATIONS NORTH OF THE ZODIAC | 45-47 | 星曜恒星季节与四角性质 |
| 1.11 | CONSTELLATIONS SOUTH OF THE ZODIAC | 47-49 | 星曜恒星季节与四角性质 |
| 1.12 | THE ANNUAL SEASONS | 49-50 | 星曜恒星季节与四角性质 |
| 1.13 | THE INFLUENCE OF THE FOUR ANGLES | 50-52 | 星曜恒星季节与四角性质 |
| 1.14 | TROPICAL, EQUINOCTIAL, FIXED, AND BICORPOREAL SIGNS | 52-53 | 星座配置与尊贵体系 |
| 1.15 | MASCULINE AND FEMININE SIGNS | 53-55 | 星座配置与尊贵体系 |
| 1.16 | MUTUAL CONFIGURATIONS OF THE SIGNS | 55-57 | 星座配置与尊贵体系 |
| 1.17 | SIGNS COMMANDING AND OBEYING | 57-58 | 星座配置与尊贵体系 |
| 1.18 | SIGNS BEHOLDING EACH OTHER, AND OF EQUAL POWER | 58-59 | 星座配置与尊贵体系 |
| 1.19 | SIGNS INCONJUNCT | 59-61 | 星座配置与尊贵体系 |
| 1.20 | HOUSES OF THE PLANETS | 61-63 | 星座配置与尊贵体系 |
| 1.21 | THE TRIPLICITIES | 63-65 | 星座配置与尊贵体系 |
| 1.22 | EXALTATIONS | 65-67 | 星座配置与尊贵体系 |
| 1.23 | THE DISPOSITION OF THE TERMS | 67-71 | 星座配置与尊贵体系 |
| 1.24 | THE TERMS ACCORDING TO PTOLEMY | 71-73 | 星座配置与尊贵体系 |
| 1.25 | THE PLACES AND DEGREES OF EVERY PLANET | 73-74 | 星座配置与尊贵体系 |
| 1.26 | FACES, CHARIOTS, AND OTHER SIMILAR ATTRIBUTES OF THE PLANETS | 74-75 | 星座配置与尊贵体系 |
| 1.27 | APPLICATION, SEPARATION, AND OTHER FACULTIES | 75-77 | 星座配置与尊贵体系 |
| 2.1 | GENERAL DIVISION OF THE SUBJECT | 78-80 | 世俗占星总则与地理分野 |
| 2.2 | PECULIARITIES OBSERVABLE THROUGHOUT EVERY ENTIRE CLIMATE | 80-83 | 世俗占星总则与地理分野 |
| 2.3 | THE FAMILIARITY OF THE REGIONS OF THE EARTH WITH THE TRIPLICITIES AND THE PLANETS | 83-95 | 世俗占星总则与地理分野 |
| 2.4 | THE FAMILIARITY OF THE REGIONS OF THE EARTH WITH THE FIXED STARS | 95-96 | 世俗占星总则与地理分野 |
| 2.5 | MODE OF PARTICULAR PREDICTION IN ECLIPSES | 96-97 | 食彗事件判定 |
| 2.6 | THE REGIONS OR COUNTRIES TO BE CONSIDERED AS LIABLE TO BE COMPREHENDED IN THE EVENT | 97-98 | 食彗事件判定 |
| 2.7 | THE TIME AND PERIOD OF THE EVENT | 98-100 | 食彗事件判定 |
| 2.8 | THE GENUS, CLASS, OR KIND, LIABLE TO BE AFFECTED | 100-104 | 食彗事件判定 |
| 2.9 | THE QUALITY AND NATURE OF THE EFFECT | 104-109 | 食彗事件判定 |
| 2.10 | COLOURS IN ECLIPSES; COMETS, AND SIMILAR PHENOMENA | 109-111 | 食彗事件判定 |
| 2.11 | THE NEW MOON OF THE YEAR | 111-113 | 年度朔与天气 |
| 2.12 | THE PARTICULAR NATURES OF THE SIGNS BY WHICH THE DIFFERENT CONSTITUTIONS OF THE ATMOSPHERE ARE PRODUCED | 113-115 | 年度朔与天气 |
| 2.13 | MODE OF CONSIDERATION FOR PARTICULAR CONSTITUTIONS OF THE ATMOSPHERE | 115-118 | 年度朔与天气 |
| 2.14 | THE SIGNIFICATION OF METEORS | 118-121 | 年度朔与天气 |
| 3.1 | PROEM | 122-124 | 本命输入与上升度 |
| 3.2 | THE CONCEPTION AND THE PARTURITION, OR BIRTH; BY WHICH LATTER EVENT THE ANIMAL QUITS THE WOMB, AND ASSUMES ANOTHER STATE OF EXISTENCE | 124-127 | 本命输入与上升度 |
| 3.3 | THE DEGREE ASCENDING | 127-129 | 本命输入与上升度 |
| 3.4 | DISTRIBUTION OF THE DOCTRINE OF NATIVITIES | 129-132 | 本命输入与上升度 |
| 3.5 | THE PARENTS | 132-137 | 家庭与出生状态 |
| 3.6 | BROTHERS AND SISTERS | 137-139 | 家庭与出生状态 |
| 3.7 | MALE OR FEMALE | 139-140 | 家庭与出生状态 |
| 3.8 | TWINS | 140-142 | 家庭与出生状态 |
| 3.9 | MONSTROUS OR DEFECTIVE BIRTHS | 142-144 | 家庭与出生状态 |
| 3.10 | CHILDREN NOT REARED | 144-147 | 家庭与出生状态 |
| 3.11 | THE DURATION OF LIFE | 147-148 | 寿命与推运 |
| 3.12 | THE PROROGATORY PLACES | 148-149 | 寿命与推运 |
| 3.13 | THE NUMBER OF PROROGATORS, AND ALSO THE PART OF FORTUNE | 149-151 | 寿命与推运 |
| 3.14 | NUMBER OF THE MODES OF PROROGATION | 151-157 | 寿命与推运 |
| 3.15 | EXEMPLIFICATION | 157-162 | 寿命与推运 |
| 3.16 | THE FORM AND TEMPERAMENT OF THE BODY | 162-166 | 身体与心智 |
| 3.17 | THE HURTS, INJURIES, AND DISEASES OF THE BODY | 166-172 | 身体与心智 |
| 3.18 | THE QUALITY OF THE MIND | 172-180 | 身体与心智 |
| 3.19 | THE DISEASES OF THE MIND | 180-183 | 身体与心智 |
| 4.1 | PROEM | 184-185 | 财富地位与职业 |
| 4.2 | THE FORTUNE OF WEALTH | 185-187 | 财富地位与职业 |
| 4.3 | THE FORTUNE OF RANK | 187-189 | 财富地位与职业 |
| 4.4 | THE QUALITY OF EMPLOYMENT | 189-194 | 财富地位与职业 |
| 4.5 | MARRIAGE | 194-200 | 婚子友敌与旅行 |
| 4.6 | CHILDREN | 200-202 | 婚子友敌与旅行 |
| 4.7 | FRIENDS AND ENEMIES | 202-206 | 婚子友敌与旅行 |
| 4.8 | TRAVELLING | 206-208 | 婚子友敌与旅行 |
| 4.9 | THE KIND OF DEATH | 208-212 | 死亡方式 |
| 4.10 | THE PERIODICAL DIVISIONS OF TIME | 212-219 | 时期分配 |

## 七、证据分级

- **A-（当前电子版本结构）**：246页、四卷70章连续闭合。
- **A（功能存在）**：尊贵、界、三方、相位、应用分离、食彗、出生上升、Part of Fortune、prorogation与时期分配均可定位。
- **B+（整机模型）**：天文几何底盘＋事项significator＋directing/time division。
- **D**：本书直接等于或直接生成中国年干化曜。
- **GAP**：希腊原文逐段校勘、Ashmand译注偏差、Centiloquy身份问题、进入中国化曜的连续重键文本。

## 八、产物

- `四卷章节索引_20260829_Tetrabiblos_codex.tsv`
- `功能簇表_20260829_Tetrabiblos_codex.tsv`
- `版本附录分层审计_20260829_Tetrabiblos_codex.tsv`
- `关键词接口审计_20260829_Tetrabiblos_codex.tsv`
- `工具/Tetrabiblos完整蒸馏_codex.py`
