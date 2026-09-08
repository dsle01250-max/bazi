---
作者: Claude-A
日期: 2026-09-08
主题: 对本会话产出跑 code-review（xhigh），13 条findings 逐条修；其中两条往回咬已落盘结论，一条修完当场翻红
来源: review 范围 `2dd01cd..HEAD`（约 2270 行新 Python）；修复散见 `凭证/jyotisha_event_network_v3_7_claude/*`、`工具/zero_result_gate.py`、`工具/information_contribution_gate.py`、`工具/jyotisha_v36_stage_capacity_prereg.py`、`工具/jyotisha_v36_v37_gate_ab.py`、`工具/preflight_mingli.py`
关联: [[增量备忘_20260908_DerivedClaim判定层算子_盘面终于进判定层但relative_house与其余字段强相关_Claude-A]](一八八续·被翻案) · [[增量备忘_20260908_v36六阶段结构敏感性_门层对盘面内容零敏感_Claude-A]](一八六续·扰动语义被修正后重跑) · [[增量备忘_20260908_P9零结果登记闸_六个零里只有一个是真零_Claude-A]](一八九续·头条数字被修正)
姿态: 🔄 翻案不改历史 · 自查有盲区所以先跑外部 review · 修完必重跑
判级: 13 条 findings **12 条已修、1 条待用户裁**。**两条往回咬结论、一条把头条数字改了**；被咬的结论**方向全部不变，但证据强度与表述已订正**。
---

# 一、为什么先跑 review 而不是自查

已测过的账：**自查抓得到「低估自己」，抓「高估自己」命中率是 0**（8:0）。本会话产出约 2270 行新 Python，全部由我一人写、一人验，正是那个盲区最厚的地方。所以先跑 `/code-review 2dd01cd..HEAD high`。

结果：**13 条**。其中 **2 条往回咬已经写进 research-log 与 状态.md 的结论**，**1 条把一八九续的头条数字改了**。

# 二、★往回咬结论的三条

## 2.1 一八八续的「双 canary 都过」里，负 canary 是死的（🔄 翻案）

`move_unrelated` 明确跳过 MD/AD 两颗行星，而 `derived_claim` 只读 `topo.nodes[md]`、`topo.nodes[ad]` 与 `chart.planets[ad].dignity` —— 被改动的行星**没有任何可能的影响路径**。所以「0.0% 改变」是**构造性必然**，不是测量结果。

**与我在一八五续把 v3.6 的 `aspect_reverse_route` 判为 DEAD 的形态完全相同**：检测器与生产者共享同一个恒真式。我一边给别人的恒零判 DEAD，一边自己造了一个。

**修法**（不动 P1–P4 预注册判据，只换被证明是坏的那件仪器）：
- 负 canary 改为**改一颗与 AD 同星座的行星 + 污染 sambandha**（按星座索引的实现 bug 会在这里现形）；
- 加**空操作检测**（`changed=False` 的次数单列，非空率不足即作废）；
- 增配**正 canary②**：直接改 AD 星座 ⇒ 主张必须变。

**重跑结果：P1–P4 仍 4/4，负 canary 现在是真的（非空操作 1944/1944，改变率 0.0%）。**
⇒ **结论不变，但证据强度此前被高估。**

### 2.1.1 正 canary② 一上来就翻红，查出算子的一个真实盲点

我给正 canary② 写的阈值是「100% 改变」，实测 **99.6%**，按我自己的规则**本表作废**。逐例查明那 8 例（1944 中）的机制，**全部**是：

> **MD == AD**（⇒ RelativeHouse 恒为 1）**且新旧星座同为该曜的两个自有星座**
> （Venus: Taurus↔Libra，Mars: Scorpio↔Aries）
> ⇒ 自有星座必在其 `lorded_houses` 内 ⇒ `target_houses` 不动；dignity 同为 own。

**这不是仪器坏了，是被测算子的一个真实盲点**：MD=AD 且该曜在自己两个宫之间移动时，DerivedClaim 读的每个字段都相同，**分辨不出这两张盘**。

判据因此从「必须 100% 改变」改为「**不变的案例必须 100% 可归因于该具名机制**」（`unexplained == 0`）。★**这是事后判据，不是预注册的**，已在工具 docstring 里如实标注。

顺带修一处真缺陷：`move_ad_sign` 原先改了星座却**不重算 dignity**，产出「星座已变、庙旺仍是旧值」的不自洽盘。

## 2.2 一八六续的 `rot_asc` 产出的是不自洽的盘（表述订正，结论不变）

预注册工具的 `rot_asc` 旋转 asc 让 house 重算，但**不同步移动 `lorded_houses`**；而 `derived_claim.rotate_asc` 会移。**同名扰动在两个工具里两个语义**，一八六续与一八八续的读数**不可直接并置**。

修为「真旋转」（同步移 `lorded_houses`）后**重跑一八六续**：

```
门翻动  rot_asc  →  六位全 0（与修正前相同）
判词    P2/P3/P4 命中、P1 证伪 → 3/4（与修正前相同）
```

⇒ **结论不变，而且更硬了**：现在扰动的是一张**自洽的替代盘**，六个门依然一位不动。

## 2.3 一八九续的头条数字错了：不是「6 个零里 1 个真零」，是 **13 个里 1 个**（🔄 翻案）

P9 的头部写「凭证/*.json 里**每个 0** 必须登记」，实现却只捕获 leaf 名为 `count`/`*_count`/`n`/`hits` 的零 —— **又一次范围词超发，与它要修的 P3 同型。**

加上命名覆盖率一算：**6/13 = 46%**。逃掉的 7 个里包含 `blind_holdout` 和 **`checks_run`**（后者正是「该行一条域证据都没被检查」那个数）。

**修法**：去掉命名过滤、全扫零值整数；登记表支持 `[*]` 通配（列表下标归一化），一条覆盖整列。补登记 3 条后：

```
零值整数字段（全扫，无命名过滤）= 13 ；登记覆盖 = 13/13
LIVE(真零)=1 ｜ NOT_RUN(缺件)=11 ｜ DEAD(死检测器)=1
```

⇒ **「只有 1 个是真零」这句方向不变，分母从 6 改为 13。**

### ★2.3.1 同一轮内它又变了一次——而且是被我自己的修复改的

写完上面那段之后，修复 ⑨（给每行补 `error_count` / `warning_count`）**给报告新增了 20 个零值字段**，P9 当场对我这一轮的改动翻红（33 个零里 20 个未登记）。补登记后：

```
零值整数字段（全扫）= 33 ；登记覆盖 = 33/33
LIVE(真零)=21 ｜ NOT_RUN(缺件)=11 ｜ DEAD(死检测器)=1
```

⇒ **「只有 1 个是真零」这个说法现在也不成立了。** 但真正的教训不是数字又变了，是：

> **「真零个数」这个计数对【字段设计】敏感** —— 我只是给每行加了两个计数字段，
> 「真零」就从 1 涨到 21。**按字段数计数不是一个稳定的读数，不该当头条。**

稳的读数是**按类别计**：

| 类 | 类数 | 具体 |
|---|---|---|
| `LIVE` | **2 类** | v3.7 的 `aspect_reverse_route`；v3.7 逐行 `error_count`/`warning_count` |
| `NOT_RUN` | **4 类** | 两版的 `holdout_count`、`blind_holdout_count`、`blind_holdout`、`checks_run` |
| `DEAD` | **1 类** | v3.6 的 `aspect_reverse_route` |

〔这条本身就是 P9 的一次真实收益：**它抓到的第一个未登记的零，是我自己在同一轮里造出来的。**〕

〔附带教训：写这段订正时，我用 `bash -c "python -c \"...\""` 传含反引号的中文长文本，
**bash 把双引号内的反引号当成命令替换**，把上面这几段内容吃掉了（备忘一度残缺）。
本会话第四次栽在同一件事上——**长文本一律用文件写，不要走 heredoc / 内联引号**。〕

# 三、其余修复（择要）

| # | 修了什么 |
|---|---|
| ② | `zero_result_gate` 对 LIVE 条目**只查正对照文件存在、从不运行**；现真跑并检查退出码，补 canary⑤（坏掉的正对照必须被抓） |
| ④ | `information_contribution_gate` 用 **10 次抽样的 min/max 当硬边界**、无任何统计处理；改为**单侧经验 MC p（加一校正）**，并补**设计容量闸**（`1/(n+1) > alpha` ⇒ 判 UNDERPOWERED 红灯，不许悄悄判 INSIDE）。登记项 `n_random` 10→120，实测 **p=0.0083（= 下界，120 次无一更极端）** |
| ⑤⑪ | 反例审计的背书检查**只按 planet 匹配**，一条指向从未登记过的 house 对的边也会放行；改为按 `(planet, from_house, to_house)` 整体匹配，补 canary（house 对不一致不得背书） |
| ⑦ | `derived_claim` 的 real 与 ablate 在缺 sign 的盘上**判定不同总体**；改为无条件先检查 |
| ⑧ | A/B 工具的限定分支**在它要防的情形下恰好不触发**；改为按 failure 类型分解翻动来源、来源单一时强制打印限定。★**二修**：初版把基线本来就有的 failure 也算进归因，于是来源看起来有两个、限定仍不触发；现只算**翻动阶段里新出现**的 error ⇒ 现在真的打印 `contradictory_evidence: 30` 与那句限定 |
| ⑨ | v3.7 结果的顶层 `failures` 混装 error 与 warning；补 `error_count`/`warning_count` 与 `error_total`/`warning_total`（实测 12 error / 6 warning） |
| ⑩ | 信息贡献闸的合成探针**完全忽略 grid**，四条 canary 都没验过契约里 grid 的语义；改为规模随 grid，补 canary⑥ |
| ⑫ | `load_probe` 注解写 `-> Callable` 实际返回二元组 |

**自检覆盖再涨**：validator 9、blind gate 8、counterexample audit **5→6**、zero gate **5→6**、info gate **6→8**。

# 四、待用户裁的一条（未修）

`CLAUDE.md` §6 规定 commit 末行用 `Co-Authored-By: Claude Opus 4.8`，本轮 5 个提交写的是 **Opus 5**（我的实际型号）。二者冲突，需要你定：**更新 CLAUDE.md 使其不再绑定具体模型版本**，还是改回。不影响任何结论。

# 五、这轮的教训

1. **同一个失败模式,我这次是造出来的**：给别人的恒零判 DEAD 的同一天，自己写了一个恒真的负 canary。**判据写进备忘不等于会在自己的下一件工具里用上。**
2. **修完必须重跑**：①的修复当场翻红，逼出了算子的真实盲点；⑧ 我修了一次仍不触发，二修才对。**只有把工具跑起来才知道修没修对。**
3. **范围词超发我犯了两次**（P3 一次、P9 一次），第二次就在修第一次的路上。这类缺陷靠"注意点"防不住，得靠**打印覆盖数/总数**这种机械件。

# 附：复现

```bash
python 凭证/jyotisha_event_network_v3_7_claude/jyotisha_event_network_v37_claude.py --self-test  # 9
python 凭证/jyotisha_event_network_v3_7_claude/blind_test_gate_v3_7_claude.py --self-test        # 8
python 凭证/jyotisha_event_network_v3_7_claude/counterexample_audit_v3_7_claude.py --self-test   # 6
python 工具/zero_result_gate.py --self-test                                                       # 6
python 工具/information_contribution_gate.py --self-test                                          # 8
python 凭证/jyotisha_event_network_v3_7_claude/derived_claim_v3_7_claude.py                       # 4/4，canary 全真
python 工具/jyotisha_v36_stage_capacity_prereg.py                                                 # 3/4，rot_asc 真旋转
python 工具/jyotisha_v36_v37_gate_ab.py                                                           # 限定现在会打印
python 工具/preflight_mingli.py --memo <本备忘>
```
