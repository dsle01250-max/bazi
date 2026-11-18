# P31→P32 接续凭证

日期：2026-11-18
作者：ChatGPT-Web
分支：chatgpt/astrology-lineage

## P31完成

### 1. versioned pipeline
统一接口：
record → versioned boundary → technical day
→ optional month/day/hour operators
→ optional C12 selector。

所有operator必须显式声明。

### 2. 韩缜1019
- raw label保留韩琦丞相；
- normalized identity=韩缜，高置信历史重建；
- offset0；
- solar jie month=申/ordinal7；
- 五虎遁=壬申；
- day=甲子；
- 五鼠遁寅=丙寅；
- 四柱4/4闭合。
强制+1得乙丑/戊寅，失败。

### 3. 日本1113
- record戊申；
- technical己酉；
- offset+1；
- hour_stem_operator=None，禁止自动套中国五鼠遁；
- Asc天蝎→C12卯；
- Moon人马→C12寅。

### 4. 欧阳修1007
+1可以复现丙辰/庚寅，但继续标：
SOURCE_CONFLICT_CONTROL__EXCLUDED_FROM_BOUNDARY_FIT。
不能作为日界训练件。

### 5. 逻辑反证
韩缜要求offset0；
1113要求offset+1。
所以不存在统一global dawn offset。

### 6. C12架构
可以统一：
input register → selector → C12 output。

不能统一selector：
- 宿曜本命宫：Asc selector；
- 宿曜本主宫：Moon selector；
- 子平命宫：month+hour discrete selector。

同名“命宫”不是算法同一性的证据。

### 7. metadata门禁
raw label任意替换后，韩缜calendar/C12输出保持不变。
人物标签正式从算法层剥离。

## P32唯一主线

构造C12 selector graph，至少包括：
- 930 P.4071：太阳命宫、命宫日、十二位；
- 1113：Asc本命宫、Moon本主宫；
- 1268：Moon-selected本命黄道宫；
- 子平：《三命通会》月时命宫；
- 紫微：月时安命、身宫。

每条边记录：
input register / direction / zero point / selector / output field / source version / evidence grade。

重点检验用户长期假说：
八字命宫与紫微命宫/身宫是否为“相反编号、相同旋转结构”。

只有跨12×12月时网格恒等或固定变换成立才升级；
视觉相似或同为12宫不升级。
