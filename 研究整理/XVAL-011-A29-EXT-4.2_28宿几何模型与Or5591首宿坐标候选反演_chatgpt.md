# XVAL-011-A29-EXT-4.2｜28宿几何模型分型与Or 5591首宿坐标候选反演

日期：2026-12-17  
研究轨：A29月亮状态与择时规则数学还原  
方法：MFP-v2.1；模型穷举、参数化、反向还原；历史传承暂缓，XVAL-015不触碰。

## 1. 本轮结论

**“28宿”只是状态数量，不是唯一几何定义。** 本轮从原典、天文表、比较材料与现代软件模型中分离出至少六类不同对象：

1. 28等分黄道区间；
2. 以恒星群/星官为身份的28个不等形星区；
3. 以距星子午圈定义的28个不等赤经区间；
4. 27等分黄道、27不等分黄道，以及加入Abhijit后的28段模型；
5. 28宿恒星偕日升/偕日落的年周期事件表；
6. 以月亮黄经查宿位的离散查表函数。

这些对象可以同名、同为28项，但其坐标系、边界、编号原点、星体锚点、历元与时间触发器并不相同。不得把它们压缩成一个“28宿算法”，也不得因数字相同推断历史传承。

## 2. Or 5591原影链接纠错

上一轮把QDL item vdc_100151225647.0x000026误标成f.3v。本轮回核QDL item序列后确认：

- f.3r为1/31，item 0x00000f；
- f.3v为2/31，item 0x000010；
- f.4r为3/31，item 0x000011；
- f.14v为24/31，item 0x000026；
- f.18r为31/31，item 0x00002d。

因此旧链接0x26实际指向f.14v，不是f.3v。正确f.3v item：

https://www.qdl.qa/en/archive/81055/vdc_100151225647.0x000010

QDL对f.3v的机器转录为：
اثنا عشر درجة نا دقيقة وعشرين ثانية من الحمل

因此当前工作读数12°09′20″ Aries仍然只是候选：分钟词OCR为نا，不能据此宣称09′已由原影核实。坐标究竟是宿界、宿中、代表恒星经度还是某历元的星群中心，仍未判定。

## 3. 阿拉伯28宿：必须拆成三层以上

### 3.1 黄道等分层 E28

al-Bīrūnī《古代民族年代记》讨论阿拉伯28月宿时，给出28分区，并将月宿与其所包含的恒星标记区分。该书英译正文有“约12½度”的近似表述，同时出现“每宫2½宿”的算术表述；但诗句为每宫2又1/3宿，且页下注记给出相邻宿距12°51′25″。这与严格等分的结果相符：

Δ28 = 360° / 28 = 12°51′25.714285…″

12 × 28/12 = 28，且28/12 = 2又1/3。

因此本轮将360/28作为可计算的等分候选；正文“2½”与“约12½度”保留为译文/文本内部待校点，不将其静默改写成精确数值。

若起点设为白羊0°：
- 第一宿区间：0°至12°51′25.714″；
- 第一宿中心：6°25′42.857″；
- 等分宽度：12°51′25.714″。

### 3.2 恒星群层 S28

al-Bīrūnī对第一宿al-Sharaṭān列出β、γ Arietis两颗恒星；其他宿可能由一颗、多颗恒星组成，也存在以无明显恒星的天区作为宿位的情形。恒星群不是等分区间本身。

该书还明确区分宿位的性质与标记恒星：宿位的季节/气象性质可以固定于黄道上的某一部分，而标记恒星会因岁差移动。由此必须分开保存：
- mansion_sector_longitude：宿位所占的黄道区间；
- asterism_star_set：代表恒星集合；
- star_coordinate_epoch：恒星坐标历元；
- mansion_label_origin：宿名编号原点。

### 3.3 月亮相对恒星/宿界层 G28

al-Bīrūnī还记录月亮与宿星相合、处于两宿之间等不同状态，并给出不同判断。它们不是简单的“月亮属于第n宿”：
- MOON_CONJUNCT_MANSION_STAR；
- MOON_BETWEEN_MANSIONS；
- MOON_IN_SECTOR。

这些状态必须独立编码，之后再与行动类别或气象结果连接。

### 3.4 偕日升/季节层 H28

al-Bīrūnī记载相邻月宿偕日升间隔通常13日，Al-Jabhah（第十宿）与下一宿之间为14日。按完整年循环表达为：

27 × 13 + 14 = 365 days

他另给出一个以某月首日为锚、将经过日数除以13的余数规则；余数为0时，再检查月亮是否与太阳对冲或处于四分相，以判断降雨/天气变化。若月亮同时处于所谓“基位”（foundations），影响更强。

这至少是两个可区分的算子：
- HELIACAL_INTERVAL_SCHEDULE：27个13日间隔＋一个14日例外；
- MOD13_AND_MOON_ASPECT_GATE：经过日数模13为0，且月亮处于对冲/四分相时触发。

14日例外如何修正模13余数、foundations具体指什么，仍OPEN。此层是年度恒星升起/季节事件，不得与月亮实时黄经分宿混为一谈。

## 4. 跨体系几何模型矩阵

| 模型 | 状态数 | 坐标/几何 | 数学规则 | 当前证据 |
|---|---:|---|---|---|
| al-Bīrūnī等分候选 | 28 | 黄道经度 | 360/28；每段12°51′25.714″ | 原文讨论28分区，脚注给出12°51′25″ |
| 阿拉伯星群层 | 28 | 恒星群/星区 | 每宿星数可变；恒星坐标随历元变 | al-Bīrūnī逐宿描述 |
| 印度等分nakṣatra | 27 | 黄道经度 | 每段13°20′ | Sewell-Dikshit明确说明 |
| Garga不等分 | 27 | 黄道经度 | 15×13°20′＋6×20°＋6×6°40′＝360° | Sewell-Dikshit明确列数 |
| Brahma-Siddhānta | 28 | 黄道经度 | 27段共355°45′45″，Abhijit余段4°14′15″ | Sewell-Dikshit明确列数 |
| 中国二十八宿 | 28 | 赤道/赤经 | 距星子午圈为西界；区间不等 | Stephenson及《中国科学技术史》相关章节 |
| Stellarium现代阿拉伯模型 | 28 | 黄道中心线＋纬度带 | 28分区；另含3等分/二分子结构；首宿中心锚定Pleiades | 软件文档，不是古代原典 |
| Stellarium现代中国模型 | 28 | 赤道坐标 | 28距星定义边界，区间不等 | 软件文档，不是古代原典 |
| Latin Royal MS 12 D VI | 28 | 未知 | f.108b标题称“求28宿比例的方程” | 目录定位，公式未转录 |
| Kūshyār相关表 | 28 | 黄经查表/恒星坐标表 | Or.523/1 f.75v按月亮黄经查宿；Or.8 f.126v列28宿经度、纬度、方向、星等等 | 学术版目录定位，表格数值未转录 |

### 4.1 印度模型的精确闭合

Sewell与Dikshit《The Indian Calendar》对三种模型有明确数字：
- 27等分：每段13°20′；
- Garga：15段13°20′、6段20°、6段6°40′，总计360°；
- Brahma-Siddhānta：27段平均13°10′35″，总计355°45′45″；剩余4°14′15″分配给Abhijit，构成28段并闭合360°。

这证明27/28不是单纯计数差异，还可能是不同分段宽度与余量分配算子。

### 4.2 中国二十八宿的坐标轴不同

中国二十八宿由28颗距星定义边界，边界是通过天极的子午圈；入宿度是相对于距星的赤经差。各宿宽度不等，不能直接套用360/28黄道等分。

中国传统周天度还可能以365.25度为整周单位；与现代360°黄经对比前必须先做单位归一化：
1 Chinese du ≈ 360° / 365.25 ≈ 0.985626°。

因此同为“28宿”，中国模型与阿拉伯等分黄道模型不是同一个坐标对象。

### 4.3 现代软件实现提供的可计算结构

Stellarium的sky-culture文档把三种体系明确编码为不同结构：
- 印度：partitions=[27,4]，Spica为180°锚点；
- 阿拉伯：partitions=[28,3,2]，首宿中心锚定Pleiades，偏移6.4285714286°；
- 中国：28颗defining_stars，coordsys=equatorial，各宿宽度不同。

这不是古代传承证据，但为我们的数据结构提供了可复用的参数化形式：N、Δ、phase_origin、label_permutation、anchor_star、coordinate_frame、latitude_extent。

## 5. Or 5591的12°09′20″候选反演

### 5.1 对28等分模型的检验

若采用第一宿从白羊0°开始的28等分模型：
- 第一宿终点：12°51′25.714″；
- 工作读数：12°09′20″；
- 工作读数距第一宿终点：42′05.714″；
- 第一宿中心：6°25′42.857″；
- 工作读数比中心大：5°43′37.143″。

因此12°09′20″既不是该模型的第一边界，也不是第一宿中心；若读数正确，它更像第一宿内部的某个恒星/星群参考点，或者是另一种phase origin。

### 5.2 β、γ Arietis星群中心的探索性历元拟合

以SIMBAD给出的β、γ Arietis J2000位置和自行作为输入，采用：
- 线性自行修正；
- IAU 1976岁差近似；
- 当历元平均黄赤交角；
- 分别计算黄经算术中点与球面向量中心。

得到约461.0 CE时：
- β Ari黄经约12°32′43.5″；
- γ Ari黄经约11°45′44.1″；
- 两星黄经算术中点约12°09′13.8″；
- 球面向量中心黄经约12°09′11.6″。

与暂定读数12°09′20″分别相差约6.2角秒、8.4角秒。按两种中心定义反求匹配历元，分别约为461.12 CE与461.17 CE。

这是一个值得保留的数值候选，但证据等级很低：
1. f.3v分钟数尚未由原影核定；
2. 只有一个坐标锚点，历元是拟合参数；
3. 采用一阶自行和IAU 1976岁差，不是高精度古星表归算；
4. 尚未取得第二个宿位坐标做样本外验证。

因此只能登记为ALSHARTAYN_PAIR_CENTROID_EPOCH_CANDIDATE≈461CE，不能据此断言Or 5591保存了461年的星表或某一历史传承。

### 5.3 相位与编号旋转算子

等分模型至少包含两个独立参数：

Δ = 360° / N

i(λ) = floor(((λ − φ) mod 360°) / Δ)

其中：
- φ：几何分区的相位原点；
- π：宿名序列的循环置换/编号旋转。

因此同一组28个几何区间可以通过改变φ与π得到不同的“第一宿”。本轮代码已加入一宿宽度的相位移动与标签旋转抵消测试，证明这是一个可枚举的同构算子，而非语义猜测。

## 6. Kūshyār表与Latin公式：下一批高价值原证

Benno van Dalen《Ptolemaic Tradition and Islamic Innovation: The Astronomical Tables of Kūshyār ibn Labbān》定位出两份不同的表：

1. Leiden Or.523/1 f.75v：按月亮黄经查找月宿的表。该表是附加于波斯文译本的材料，不能误称为Or.8 f.126v。
2. Leiden Or.8 f.126v右页：28宿表，目录描述列有经度（wasat al-tūl）、“其半”（nisf dhālika）、纬度（wasat al-ʿard）、南北方向（jihāt）、星等/数量（ʿadad）和说明文字。nisf dhālika具体是半宽、半距还是其他列值，必须看原表，不先行解释。
3. 同一研究还记录《Jāmiʿ Zīj》I.8.10有AD 1009年（Syrian year 1320 Alexander）28宿偕日升日表。这是第三种年度事件表。

British Library Royal MS 12 D VI目录另定位：
- f.101b–104a：XXVIII mansiones lune secundum Argafalaum；
- f.108b：Hec est equacio ad inueniendum proporcionem 28 mansionum。
公式的实际内容尚未取得，不能猜写。

这些材料应作为独立算法证人，逐项比较表头、参数、历元和输入输出；同在一个手稿或同为28项，不等于同一算法。

## 7. 计算模块与回归

新增模块：
- 实验/xval011_a29_ext4_2_mansion_geometry.py
- 实验/test_xval011_a29_ext4_2_mansion_geometry.py

9项本地回归：
1. 28等分黄道闭合；
2. 27等分13°20′；
3. Garga 27段不等分闭合；
4. Brahma-Siddhānta 28段含Abhijit闭合；
5. Or 5591工作读数在第一等分宿内部、但不是边界；
6. 相位原点与标签循环置换的同构抵消；
7. al-Bīrūnī偕日升13/14日周期闭合365日；
8. 模13与月亮对冲/四分相的组合门；
9. β/γ Ari星群中心在约461 CE的探索性数值近似。

本地：9/9 PASS。  
远端：GitHub Actions run 49894968777，83/83 PASS（既有74项A29测试＋新增9项28宿几何测试）。

## 8. 证据等级与下一步

已确认：
- Or 5591 f.3v的正确QDL item是0x10；旧0x26为f.14v。
- 印度27等分、Garga不等分、Brahma-Siddhānta加Abhijit的数学分段均有明确文献数字。
- 中国28宿是距星定义的赤经不等区间。
- al-Bīrūnī材料明确区分28分区、星群、偕日升/季节规则。
- Kūshyār相关手稿存在按月亮黄经查宿表与28宿恒星坐标表。
- Latin Royal MS 12 D VI存在28宿“比例方程”条目，但公式未转录。

仍OPEN：
- Or 5591 f.3v نا分钟的原影核字；
- 12°09′20″的坐标类型、历元与定义；
- Or.8 f.126v nisf dhālika列的实际含义；
- Or.523/1 f.75v查表的数值与分段边界；
- Royal MS 12 D VI f.108b方程正文；
- al-Bīrūnī模13规则与14日例外的关系；
- 28宿标签循环编号、几何相位与星群锚点的对应关系。

下一步唯一动作：取得并转录Or 5591 ff.3r–18r的28项数据，优先核定f.3v坐标词与每宿星群/行动字段；同时对照Or.8 f.126v和Or.523/1 f.75v，使用第二个宿位坐标检验约461 CE星群中心候选。历史传承继续暂停，XVAL-015保持独立。

## 9. 来源与原始入口

- QDL Or 5591整部抄本目录：https://www.qdl.qa/en/archive/81055/vdc_100099023112.0x000001
- QDL月宿择时篇，ff.3r–18r：https://www.qdl.qa/en/archive/81055/vdc_100144149585.0x000001
- QDL f.3v正确原影item：https://www.qdl.qa/en/archive/81055/vdc_100151225647.0x000010
- Al-Bīrūnī, The Chronology of Ancient Nations, lunar stations chapter：https://classicalastrologer.com/wp-content/uploads/2012/12/al-biruni_the_chronology_of_ancient_nations.pdf#page=353
- SIMBAD β Arietis：https://simbad.u-strasbg.fr/simbad/sim-basic?Ident=bet+ari
- SIMBAD γ Arietis：https://simbad.u-strasbg.fr/simbad/sim-basic?Ident=gam+ari
- Sewell & Dikshit, The Indian Calendar (1896), p.21：https://en.wikisource.org/wiki/Page:Sewell_Dikshit_The_Indian_Calendar_(1896)_proc.djvu/37
- Stephenson, A Suspected Supernova in A.D. 1181：https://www.cambridge.org/core/services/aop-cambridge-core/content/view/C7A062EF0A7957199F588777714855C5/S0252921100028153a.pdf/a-suspected-supernova-in-ad-1181.pdf#page=15
- Needham, Science and Civilisation in China, Chinese star maps and catalogues：https://press.uchicago.edu/books/HOC/HOC_V2_B2/HOC_VOLUME2_Book2_chapter13.pdf#page=15
- Stellarium sky-culture coordinate models：https://github.com/Stellarium/stellarium/blob/master/guide/ch_skycultures.tex
- van Dalen, Ptolemaic Tradition and Islamic Innovation: The Astronomical Tables of Kūshyār ibn Labbān (PAL-Texts 2)：https://ptolemaeus.badw.de/files/PAL-Texts_2.pdf?export=1#page=65
- British Library Royal MS 12 D VI catalogue：https://searcharchives.bl.uk/catalog/040-003955396

结论等级：MANSION_GEOMETRY_MODELS_SEPARATED；OR5591_F3V_LINK_CORRECTED；ALSHARTAYN_EPOCH_MATCH_CANDIDATE_ONLY；FULL_28_ENTRY_TRANSCRIPTION_PENDING；NO_TRANSMISSION_CLAIM.


## 10. 远端回归验收

GitHub Actions run 49894968777 对提交79e1acedeaaee311c904503203930273d1475c94执行成功，83/83 tests PASS。新增9项28宿几何测试全部通过；既有连续窗口、Swiss Moshier适配器、星历引擎与方面算子测试保持通过。
