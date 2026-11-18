# P27→P28 接续凭证

> **P28更新（2026-11-18）**：历史排盘器已从P8 v0.1升级为v0.2 temporal-register contract。record day与technical day正式拆分，任何日界偏移必须由版本化来源显式传入；禁止仅凭子/丑/寅自动换日。新增中国侧欧阳修寅时候选：年谱record=六月二十一日寅时；按乙未朔推record day=乙卯；《五行精纪》传technical=丙辰日庚寅时。显式+1 technical day可同时闭合丙辰/庚寅，但来源独立性未解，严格NOT E3。

日期：2026-11-18
分支：chatgpt/astrology-lineage

## P27完成
1. Kotyk 2018冻结1113盘内字段：
   - 本命宿尾宿/Mula；
   - 月在尾宿4.93度；
   - 本主宫人马宫/Sagittarius；
   - 本主宫定义为出生时月亮所在宫。
2. Takesako 2024第19页再次展示：
   - 天永三年十二月廿五日時丑誕生男；
   - 太陰遅暦行尾宿四度九十三分。
3. 用Julian calendar + Swiss/Moshier地心月黄经做预注册A/B判别；京都经度只用于LMT→UT：
   A 1113-01-14 戊申丑时：
   227.568°–228.608°，整段Scorpio。
   B 1113-01-15 己酉丑时：
   240.218°–241.289°，整段Sagittarius。
4. 02:00 LMT：
   A=228.088°；
   B=240.753°；
   24h月行=12.665°。
5. 历史盘要求Moon=人马宫，因此盘内独立天文字段直接选择B/己酉技术层。
6. H1双日界由“解释候选”升级为STRONGLY_SUPPORTED_BY_INTERNAL_ASTRONOMICAL_FIELD：
   - record=十二月廿五/戊申/丑；
   - technical=N165428/己酉/水曜/Moon Sagittarius/尾4.93。
7. Ascendant约02时两天都可在Scorpio，对一天差无判别力，不重复计分。
8. 不把尾宿4.93直接换算成现代黄经；宿界/距星坐标需另立实验。
9. H3抄误仍逻辑OPEN但已非必要；H2A P26反证；H2B仅逻辑OPEN；P22+7撤回。
10. E2历史盘字段 + E1现代独立几何；仍不声称作者亲自写明双日界，也不声称子平直接传承。

## P28唯一主问题
把P24-P27已经闭合的日界结构正式写入历史版本化排盘器的算子规范：

physical_time
 -> record_date_register
 -> day_boundary_normalizer
 -> technical_day_register
 -> accumulated-day / weekday / sexagenary registers
 -> astronomical ephemeris
 -> C12 zodiac selector
 -> semantic field

然后只在“接口同构”层与子平比较。
优先寻找中国宋元禄命/子平凌晨实盘作独立留出，检验：
- 文本日期；
- 日柱/日干支；
- 子丑寅时；
- 是否存在record day与technical day分层。

## 禁止
- 不把日本中世日界直接写成子平规则；
- 不把尾4.93现代化到伪精度；
- 不再复活H2A或P22 +7；
- 不用现代性格命中替代历史实盘；
- 不修改main/master。
