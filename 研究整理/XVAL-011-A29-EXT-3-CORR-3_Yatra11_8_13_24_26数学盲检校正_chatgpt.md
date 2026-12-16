# XVAL-011-A29-EXT-3-CORR-3｜Yātrā 11.8–13、11.24–26 数学盲检校正

日期：2026-12-16  
方法：MFP-v2.1  
前置 HEAD：ca4617ea44a34e85f03e965972d22fc919f03751  
性质：A29-EXT-3 的原典规则和有限域修正；不覆盖顺序主线 A30。历史传承暂停；XVAL-015 未触碰。

## 1. 原典与本轮范围

以《Muhūrta Cintāmaṇi》Yātrāprakaraṇa 第11章全112偈为依据，重点回读11.8–13、11.24–26。在线全文包含梵文与逐偈英译；本轮只冻结文本明确的有限映射，不把未明确的 Nadi 起点和48格顺序擅自补齐。

原典： https://nithinpalal.com/granthalaya/jyotisha/muhurta-cintamani/11

## 2. 11.9 Tithi 排除集合修正

旧实现只登记了 Rikta 的前半月 4/9/14，漏掉后半月 19/24/29，以及后半月对应的第6/8/12 Tithi 21/23/27。

完整排除集合： {1,4,6,8,9,12,14,15,19,21,23,24,27,29,30}。

- 1：只排白半月初一；
- 6/8/12 与 21/23/27：两半月对应的六、八、十二日；
- 4/9/14 与 19/24/29：两半月 Rikta；
- 15：满月；30：新月；
- 黑半月初一 16 不在文本列出的排除项中，不能误删。

30个 Tithi 中排除15个、保留15个。

## 3. 11.8 出生宿 Tara 过滤

按包含起点的1基距离 d=((current_nak-birth_nak) mod 27)+1；九分Tara位置为 ((d-1) mod 9)+1。排除位置 {1,3,5,7}。

27×27=729个出生宿—出行宿组合：禁止324、允许405。与11.9固定的9个旅行宜宿交叉后，按出生宿不同，每人仍有4、5或6个候选宜宿；27个出生宿分布为 {4:6, 5:15, 6:6}。

## 4. 11.11 六时段×星宿类别

前半日禁Dhruva+Mishra；正午禁Tikshna；午后禁Laghu；前夜禁Mitra；午夜禁Ugra；夜末禁Chara。Shravana、Hasta、Pushya、Mrigashira全天例外。

星宿类别成员表采用《Muhūrta Cintāmaṇi》2.2–8的七类表；Mitra按Mridu/Maitra组映射，作为术语映射保留注记。

27星×6时段共162态：禁止23态、允许139态；各时段禁止数为前半日6、正午4、午后1、前夜3、午夜5、夜末4。

## 5. 11.12–13 Nadi/Pada 分层

11.12 Nadi数量：三个Pūrva各16；Kṛttikā21；Maghā11；Bharaṇī7；Svātī、Viśākhā、Jyeṣṭhā、Āśleṣā各14。共10星、143个列举Nadi单位。因Nadi计时零点/单位合同未定，不将其伪装成已求根时间窗。

11.13主规则：Kṛttikā、Maghā、Svātī避前半；Citrā、Āśleṣā、Bharaṇī避后半。Uśanas异说：整宿避Svātī、Maghā。108态穷举，主规则禁12态，Uśanas分支禁16态。

## 6. 11.24 三重余数：5,670态

输入归一为Tithi 1..30、Nakshatra 1..27、Vara 1..7，分别模7/8/3。零余数分别标记忧患、失财、死亡；三者全非零才是原文明确的幸福/胜利条件。

全非零2789；仅mod7零513；仅mod8零436；仅mod3零1404；mod7+mod8 42；mod7+mod3 255；mod8+mod3 231；三者同时为零0。多重零余数保留多标签，不强加优先级。

## 7. 11.25 模7：余数7可达性修复

原文将余数2或7列为Mahāḍala不利，3或6列为漂泊。若直接使用Python %7 的欧几里得余数0..6，余数7永远不可能出现。程序改用文本标签1..7：r=((inclusive_count-1) mod 7)+1，整7倍计为余数7；此标签归一仍标为暂定，等待注本核验。

27×27=729态：余数1..6各108态，余数7为81态；Mahāḍala不利189，漂泊216，偈文未标记324。

## 8. 11.26 模9：完整余数原点与目标掩码

27×27×15×7=76,545态。欧几里得0..8与非零1..9两种标记中，每个余数类均为8,505态。两种标记仅把整除状态由0重标为9；目标余数7的命中集合完全相同，交集8,505/8,505。因此余数7的可行掩码不受0/9标签约定影响，但完整余数标签原点仍待注本核验。

## 9. MFP-v2.1 验收

- Tithi 30态；出生Tara 729态；日段×星宿162态；Pada 108态；V24 5,670态；V25 729态；V26 76,545态全枚举。
- 新增6项回归，总计29项；以GitHub Actions回读结果为准，未返回前不标记远端CI PASS。

## 10. 未决

11.12 Nadi区段起点/单位；11.20–23 48格顺序；11.39–42天文方位；11.47、11.49–51方向映射；11.58–78皇家瑜伽；11.100–107征兆表。

历史传承暂停；XVAL-015未触碰。

## GitHub Actions final acceptance｜2026-12-16
- Run ID: 49778602651
- Commit tested: 7752e5ede72339f13737f907752587577f83fc90
- Workflow: XVAL-011-A29-EXT-3 Ephemeris Engine
- Result: SUCCESS
- Regression tests: 29/29 PASS (0 failures), Python 3.12, pyswisseph 2.10.3.2
- This is the first actual remote CI PASS for the expanded engine; earlier checkout/dependency/syntax failures were repaired and retained in the audit log.
