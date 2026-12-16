# XVAL-011-A29-EXT-3.2｜Swiss Moshier接入与真实月相窗口复核

日期：2026-12-17  
方法：MFP-v2.1；数学盲检先于语义解释  
前置 HEAD：31bd76f690ae66e701aa26cd5567e36e8a7bfed3  
状态：LOCAL_8_ADAPTER_TESTS_PASS / REAL_GEOCENTRIC_MOON_WINDOWS_REPRODUCED / REMOTE_72_TESTS_PASS

## 1. 本轮目标

把A29-EXT-3.1建立的TimeAxis、CoordinateContract、StateRequest、EphemerisProvider接口接到实际星历；先限定一个可审计的窄合同，不把站心/地心、回归/恒星、UT1/TT混为一套默认输入。

## 2. Swiss Moshier适配器合同

新增 SwissMoshierProvider，当前只接受：
- 时间：UT1 Julian Date，单位day，原点JD；
- 中心：GEOCENTRIC；
- 坐标框架：TRUE_ECLIPTIC_OF_DATE；
- 黄道：TROPICAL，或显式SIDEREAL + Lahiri；
- 来源：Swiss Ephemeris Moshier，pyswisseph 2.10.3.2；
- 可请求量：黄经、黄纬、距离AU、黄经速度。

明确拒绝TT输入、站心坐标、未声明来源、未声明ayanamsa及不支持的坐标合同。当前不支持topocentric、heliocentric、barycentric、JPL DE文件或任意sidereal模式。Provider不执行时间尺度转换。

## 3. 真实48小时月亮窗口

测试区间：2026-12-16 00:00 UT1 至 2026-12-18 00:00 UT1；JD 2461390.5—2461392.5。使用地心视黄经Moshier模型。

日月角距：
- 起点 D0 = 75.8174105516°；
- 终点 D1 = 99.0123379300°；
- 49个等间隔样本中，tropical与Lahiri sidereal的日月角距差均小于1e-9°，符合共同减去ayanamsa后日月差不变的数学不变量。

新根求解器与旧版周期展开/二分根求解器交叉比较：
| 边界 | 新引擎UT1 | 旧引擎UT1 | 时间差 | 新根残差 |
|---|---|---|---:|---:|
| 84° | 2026-12-16 17:16:20.704 | 2026-12-16 17:16:20.585 | +0.119 s | 2.59e-8° |
| 96° | 2026-12-17 17:56:28.507 | 2026-12-17 17:56:28.568 | -0.061 s | 7.30e-10° |

两根均在旧求根器0.5秒停止容差内一致。这是同一Moshier星历下的算法交叉复核，不是独立星历源验证。

由连续日月角距得到的Tithi窗口：
| Tithi | 起点 | 终点 | 时长 |
|---|---|---|---:|
| 7 | 2026-12-16 00:00 UT1 | 2026-12-16 17:16:20.704 UT1 | 17.2724 h |
| 8 | 2026-12-16 17:16:20.704 UT1 | 2026-12-17 17:56:28.507 UT1 | 24.6688 h |
| 9 | 2026-12-17 17:56:28.507 UT1 | 2026-12-18 00:00 UT1 | 6.0587 h |

三段时长合计48小时。当前采用g(t)≥0的闭边界谓词，因此相邻Tithi窗口共享零测度边界点；古典历法对交界瞬间的归属须按来源另行冻结，不能把共享端点解释成同时属于两Tithi。

在这48小时内，月亮处于盈光半周窗口，亏光半周窗口为空。该项是天文状态描述，不是任何传统的完整择日吉凶结论。

## 4. MFP-v2.1回归

新增适配器测试8项，本地与A29-EXT-3.1引擎合并运行39/39 PASS：
- Moshier返回标志与有限数值；
- 非UT1轴拒绝；
- 站心合同拒绝；
- Lahiri与tropical日月角距不变量49/49；
- 84°/96°根与旧算法差值小于0.5秒；
- 三个Tithi窗口覆盖48小时；
- 盈亏半周窗口分离；
- Moon-Mercury方面裕度可计算。

## 5. 研究边界

- 仅地心真黄道当日坐标；未接入站心月亮、视差和地方地平条件。
- Moshier与旧求根器使用同一星历源，不能冒充独立星历交叉验证。
- Lahiri仅为明确的现代测试约定，不代表所有古典印度来源。
- 本轮只算日月相位与参数化方面裕度；没有把未知orb、应用/分离或古典择时优先级补成规则。
- 阿拉伯Manazil与中国Xiu不能用27/28等宽分箱替代真实恒星边界；需取得相应星表、星宿界和历元合同。
- Or 5591 f.23r的عطارد/水星标题仍待原影核字，末两条伴随行星规则不据此定案。
- 历史传承继续暂停；A30顺序主线不变；XVAL-015未触碰。

## 6. 下一步

1. 将Moon-planet aspect margin接入连续窗口，先用参数化orb扫描，不把测试orb当作原典值。
2. 对同一UT1时刻分别生成Greek tropical、Indian sidereal、Chinese solar-term与Arabic Manazil输入；每种传统保留独立坐标/边界合同。
3. 引入第二个独立星历源或JPL DE文件，对84°/96°边界做真正的模型差值审计。
4. 取得真实Manazil与中国二十八宿不等宽恒星边界表，再生成其连续状态函数。
5. 完成四传统各自的硬否决/软偏好窗口后，才比较交集、差集、时长和边界偏移。


## 7. 远端CI验收补记

GitHub Actions run 49885069487 对提交 85232d12cfc3a9451a879bbf0c056abdc6489ebc 执行成功，72/72 tests PASS：连续窗口引擎31项、Swiss Moshier适配器8项、既有Yātrā/星历引擎29项、阿拉伯方面算子4项。该验收确认代码在GitHub Actions的Python 3.12与固定pyswisseph依赖环境中通过；不等于独立星历源比较，也不替代古典原典规则校勘。


## 7. 远端CI验收补记

GitHub Actions run 49885069487 对提交 85232d12cfc3a9451a879bbf0c056abdc6489ebc 执行成功，72/72 tests PASS：连续窗口引擎31项、Swiss Moshier适配器8项、既有Yātrā/星历引擎29项、阿拉伯方面算子4项。该验收确认代码在GitHub Actions的Python 3.12与固定pyswisseph依赖环境中通过；不等于独立星历源比较，也不替代古典原典规则校勘。
