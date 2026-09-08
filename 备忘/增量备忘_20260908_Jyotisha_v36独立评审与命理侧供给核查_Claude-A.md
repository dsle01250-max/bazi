---
作者: Claude-A
日期: 2026-09-08
主题: 独立评审 Codex 的 Jyotiṣa 事件网络 v3.6 工件包（复现 + 分歧 + 新发现），并核查命理项目实际能向该模型供给什么
来源: `凭证/jyotisha_event_network_v3_6_codex/`（codex/work @ `2dd01cd`，17 件 SHA256 全对）；`书籍/Brihat_Parashara_Hora_Shastra/`；`工具/七政四余复原引擎/jyotisa_*.py`；Codex 交接件 `Claude协作入口_20260908.md`（仓库外）
关联: [[增量备忘_20260907_Jyotisha事件网络v36_codex]](被评审对象) · [[增量备忘_20260908_Jyotisha_v36工件入库_codex]] · 工具/preflight_mingli.py · CLAUDE.md §5 三分法 · 红线 §7.1
姿态: 外部审计 · 「报绿灯的纪律」 · 注入式 canary · ★本轮含一条打我自己的更正（红线 §7.1）
判级: 工件包**可复现**（复现层全绿）；但其唯一的机器绿灯 `blind_gate PASS` 为**空集产物**，建议撤回改 `NOT_RUN/EMPTY`。命理侧**能补的与需要补的反相关**。
---

# 摘要（先看这段）

1. **复现层全绿且是真的**：三个 self-test 通过（4/5/3），三份报告重跑与提交版**逐字节相同**，`snapshot_manifest` 17 个文件 **SHA256 全对**。
2. **但绿灯本身是空的**：`blind_gate_report_v3_6_codex.json` 的 `"status": "PASS"` 产自 **0 个 holdout 样本**，且退出码 0。README 散文诚实写了 holdout=0，**机器层背叛了散文层**。
3. **Codex 自报的九条实现问题，我一条都没推翻**；分歧全在强弱与范围（§2.2），另有 5 条它没报的（§2.3）。
4. **命理侧供给能力与需求反相关**（§3，本轮最重要的一条）：v3.6 有 A− 支撑的是 NatalTopology / DomainConfirmation；**ADModule / PairProcess / MDTransmission 三个时间轴阶段一条 A− 都没有**，而本地 BPHS 恰好断在 Dasha 部分之前。**模型的全部主张在时间轴上，时间轴正是本地语料的空洞。**
5. **★自我更正（§4）**：我核 Codex 引文时读的是**它引用的同一份 `ch001.txt`** ⇒ 按红线 §7.1，那是**收敛诊断，不是第二个见证**。

---

# 一、复现层（可机械核验的绿）

| 检查 | 结果 |
|---|---|
| `jyotisha_event_network_v36_codex.py --self-test` | `SELF_TEST_PASS 4` |
| `blind_test_gate_v3_6_codex.py --self-test` | `BLIND_GATE_SELF_TEST_PASS 5` |
| `counterexample_audit_v3_6_codex.py --self-test` | `COUNTEREXAMPLE_AUDIT_SELF_TEST_PASS 3` |
| `validation_report` 重跑 vs 提交版 | **逐字节相同** |
| `counterexample_audit` / `blind_gate_report` 重跑 | 相同 |
| `snapshot_manifest_20260908_codex.json` | **17/17 SHA256 匹配**，无漏列 |
| 散文数字 vs 机器输出 | 一致（15 事件 / 8 INCOMPLETE 全部来自 DomainConfirmation / holdout=0） |

**引文回核**：9 条 A− 引文里 **8 条精确落在所声称的原文**。唯一缺口：`BPHS-VARGA-01` 声称覆盖「Vimsopaka / Sapta Vargaja」，Sapta Vargaj Bal 在 `L1987–1993`（在 cited span 内 ✓），但 **Vimshopak Bal 实际在 `L587–L616`，落在两个 cited span（`L450-575; L1981-1997`）之外**。把 span 补到 L616 即可。
〔★此项的证据力限定见 §4。〕

---

# 二、v3.6 实现层

## 2.1 Codex 九条：逐条判

| # | 判 | 依据 |
|---|---|---|
| 1 预测与观测混合 | **成立，但不是缺陷** | 模块 docstring 与 README 都明写「不把观测标签变成预测」。这是**已披露的设计**，列进「实现问题」会抬高缺陷计数 |
| 2 缺条件被视为可通过 | **成立，但低估**（见 2.2-B） | — |
| 3 错误未进入总门 | **成立，但范围低估**（见 2.2-C） | — |
| 4 盲测冻结只是自报 | **成立，可补一个可利用形态**（见 2.2-D） | — |
| 5 Domain/Agency 泄漏边界 | **成立，且已固化到协议层** | `blind_test_protocol` §冻结顺序 第 1 步明写要登记 `domain/agency`，不只是闸的 `REQUIRED_FEATURE_FIELDS` |
| 6 Flow 只有记账定义 | **成立** | `derive_flow():178-189` 是纯查表。补：183 行集合里的 `"mixed"` 是**死分支**（179 行已先返回） |
| 7 旧自检证据过强 | **两半都成立，判词一强一弱**（见 2.2-E） | — |
| 8 旧失败数的解释 | **成立，表述准确** | 核过那两行：`domain="childbirth"`，observed_text 为「第一胎／第二胎出生期：用户标为 suspected」。确是待确认生育行 |
| 9 表结构 | **成立** | 补根因：`"Strength, Dignity, Varga"` 未加引号，RFC4180 解析下仍是 9 字段 vs 7 表头，且该行**后续每个字段整体右移两位**（`source_set` 实际读成 `"Varga"`）——不是多了两个字段，是整行错位 |

## 2.2 我的五条分歧

**A｜#1 不该算缺陷，而它掩盖了真缺陷。**
`outcome():211` 的 `status` 只由 `observed_text` 决定；`participation/outcome_sign/magnitude` **全缺时不产生任何 failure**——因为 `"unknown"` 本身在三个 `ALLOWED_*` 集合里，且 `.get(...,"unknown")` 提供默认值。实测：

```
无 participation/outcome_sign/magnitude   all_stage_ok=True  failures=[]
```

比 #3 的「非法标签」更坏：非法标签**至少有 error**，缺标签**连 error 都没有**。Outcome 阶段的完整性实际由一段**散文**把关。

**B｜#2 低估：非空但键名不认识的要求 dict 返回 `confirmed`，不是 `not_required`。**
`domain_confirmation():161-175` 对 requirement 键名**无 schema 校验**：

```
正确键 houses=[7] 且证据空   → missing    stage_ok=False
拼错   house=[7]            → confirmed  stage_ok=True
拼错   vargas="D9"          → confirmed  stage_ok=True
```

`not_required` 至少是诚实的「没查」；`confirmed` 是**主动假阳性**。
★普查数（Codex 未给）：**15 行里只有 2 行真正被确认过 Domain**；**7 个「结构完整」行里 5 行是靠「没有要求」过的门**。这决定了「7 行字段完整」还剩多少内容。

**C｜#3 范围低估：不是非法枚举的特例，是失败清单与阶段门整体只连了一处。**
`evaluate_event():225-232` 六个阶段中**只有 `NatalTopology` 消费自己的 failures**（`not topology.get("failures")`），其余五个只看一个 status 字符串。故 `flow_label_mismatch` 同样不阻断：

```
flow='expansionary' vs derived='compensatory'  all_stage_ok=True  failures=['flow_label_mismatch']
```

**D｜#4 补一个可利用形态：标签嵌套一层即穿门。**
`LABEL_FIELDS` 只对 `set(event)` 顶层求交。实测把标签放进 `event["outcome"]={"outcome_sign":"positive"}` ⇒ **status=PASS，零 failure**。不是「检查太少」，是**检查的形状错了**。

**E｜#7 两半给相反方向的修正。**

- **D7 Mars 那半说轻了，且一行可修好**：`self_test()` fixture 硬写 `"house": 6`，`build_natal_topology` 直接取 `raw.get("house")`，断言只证明字典透传。但 `asc=Leo` + `Capricorn` 经 `whole_sign_house` 算出来**本来就是 6**（(9−4)%12+1），Jupiter/Aries 算出 9 亦符。**删掉 fixture 里那个 `house` 字段，断言当场变成真回归测试**，零成本。
- **modifier-only 那半说重了，方向反了**：不是「尚非完整路径审计」，是**结构上恒零**。`build_natal_topology` 只在 `route_capable is True` 时才造 `explicit_sambandha_route` 边并**硬写** `"route_capable": True`；审计查的正是该 edge_type 上 `route_capable is not True`——检测器与生产者是同一个恒真式的两面。真管道 0 次，手改 report 才能造出 1。且这一项**恰是 self-test 唯一没覆盖的那项**（`PASS 3` 覆盖 4 项中的 3 项）。
  ★但要说清另一半：**被断言的不变量本身成立**——单独测过，modifier-only sambandha 确实不产生边。问题是这份审计对它**零证据**，不是不变量假。

## 2.3 九条之外的五条

- **N1**｜见 2.2-A。并且同一「三标签全缺」事件把 `evidence_scope` 改成 `blind_holdout`，直接得到 **`BLIND_HOLDOUT_CANDIDATE`**。空闸不只是闲置，它是通往一个读起来像「已验证」的状态名的入口。
- **N2**｜★**整个包里没有任何地方可以存放「预测」**：validator 无预测函数；manifest 的 `predictions_generated` 是**布尔旗标、无载荷**；`blind_holdout_template` 的 13 列**没有一个 `predicted_*` 列**；protocol 第 4 步说「预测后才解封结果标签」，**没说预测写到哪**。⇒ 盲测协议是一套完整的**防泄漏程序，而它要保护的对象在包里没有表示**。这把 Codex #1 与 #4 连成同一缺口的两端。
- **N3**｜`labels_frozen_before_prediction: true` 是**对空集的断言**，却被闸当作通过条件之一。空集上的真 + 空集上的 PASS ⇒ 一份「协议已满足」的机器记录。
- **N4**｜**模板与闸互相矛盾**：模板 CSV 带 `participation,flow,outcome_sign,magnitude` 四列，而闸把这四个字段的出现判为 `holdout_leakage`；没有任何地方说明谁在哪个阶段填。
- **N5**｜`counterexample_audit` 在全部 15 行上统计（含 8 行阶段门未过的行）；`native_only_agency` 判据是 `agency != "Native" and domain`，那是**非 Native 行的普查**，不是检测到失败。与 Codex #8 同向，但根因在判据写法。

## 2.4 判词

- **成立**：六阶段契约可执行；「主路由只来自 lordship→placement」这条不变量**实测成立**；相对宫→过程算子的分离在代码里**真的**没有生成 OutcomeSign（`risk_is_not_outcome_sign`）。
- **只是定义**：Flow 全表、12 个 `PROCESS_BY_RELATIVE_HOUSE` 过程名、failure_type 台账。
- **被反例削弱**：「7 行字段完整」（5/7 靠无要求过门）；`aspect_reverse_route: 0`（恒零）；`SELF_TEST_PASS 4`（其中 D7 那条恒真）。
- **建议撤回**：`blind_gate_report_v3_6_codex.json` 的 `"status": "PASS"` ⇒ `NOT_RUN` / `EMPTY`，并使空 holdout 非零退出。**这是本轮唯一建议直接撤的机器结论。**

---

# 三、命理侧实际能供给什么（本轮最重要）

## 3.1 Codex §5 表逐项核：一条没推翻

BPHS 本地全文（4295 行 / 45 章 + 4 份机器台账）、Brihat Jataka 英译（28617 行）、`jyotisa_btrack_engine.py`、`jyotisa_ablation_to_dof2.py`、`jyotisa_keyswap_prereg.py`、`preflight_mingli.py` ——**全部属实，三个 jyotisa 工件我都实跑通过**（pyephem 4.2.1）。

「未找到其余四部目标书的本地语料入口」——**属实**，我列过全部 **77 个书目录**，确认无 Phaladeepika / Saravali / Jataka Parijata / Sarvartha Cintamani。

## 3.2 ★证据级 × 阶段：能补的与需要补的反相关

把 `rules_v3_6_codex.csv` 按「阶段 × 证据级」交叉：

| 阶段 | A− | B | B/C | C |
|---|---|---|---|---|
| NatalTopology | **5** | 2 | — | 1 |
| DomainConfirmation | **5** | 2 | 1 | — |
| Outcome | 1 | — | — | 2 |
| PairProcess | **0** | 3 | — | 1 |
| MDTransmission | **0** | 2 | 2 | — |
| ADModule | **0** | — | 1 | — |

**三个时间轴阶段（ADModule / PairProcess / MDTransmission）一条 A− 都没有**，支撑全部来自那四部**本地没有语料**的书（在线 OCR／编译入口）。

而本地 BPHS 的断点位置是决定性的：45 章止于 **"Avasthas of Grahas"（p.103）**，标准 Santhanam 译本的 Vimshottari Dasha 章在其后。全文 4295 行里 **"Vimshottari" 出现 1 次，"Antardasha/Bhukti" 共 2 次**，皆顺带提及，无专章。

> **⇒ v3.6 的全部主张都在时间轴上（相对宫→过程算子、MD↔AD 传递），而时间轴恰好是本地语料的空洞。命理项目能供给的是已经有 A− 的那两个阶段。补充能力与需求反相关。**

## 3.3 三件能直接接上的工件

**① `jyotisa_btrack_engine.py` 的 dispositor 网络 ≡ v3.6 的 NatalTopology。**
v3.6 的 `lorded_house → placement_house` 边就是 dispositor 边。btrack 多两件 v3.6 没有的：**互容环／吸引子检测**（本轮实跑输出 `{('Mars','Saturn')}`；v3.6 完全无环检测）与**逐层锚定判别**。

★但它给出的是一条**对 v3.6 不利**的量化结论（原文输出）：「"势"层（依赖网络）只剩【拓扑】、位置信息全丢……压缩发生在【位→势】这一步」。v3.6 的整个 NatalTopology 就建在这个「势层」上，连宫内度数都没有。**这是命理侧能给的最有价值的一条，而它是警告不是资产。**

**② `jyotisa_keyswap_prereg.py` 已算出路由层信息上限。**
Rāśi 主星是 **12→7 多对一**，每颗曜比 12 路角色少 **0.78 bit**；k=0 时全盘角色空间 **7⁷ = 823543**（三条预注册预言本轮重跑**全中**）。v3.6 从未算过其主路由层能承载多少信息，而这个数直接决定「主路由」最多能有多少判别力。

**③ `jyotisa_ablation_to_dof2.py` 已把 Vimśottarī 当作 9 个模块之一做过消融**（压到 DoF=2 时 6 个模块死亡，含 Nakṣatra / Vimśottarī / Dispositor）。即命理侧**已有**把 Dasha 层当可拆模块的实现——正是 v3.6 缺的「哪个因素真正起作用」的机械件。

**④ Codex §5 表漏掉的一块**：77 部书里有 **宿曜经／宿曜经_新版／七曜攘灾决／七曜星辰别行法**——印度占星进入中文的直接传承层，是本地唯一现成、可与 Jyotiṣa 做功能对位的语料。**但按 CLAUDE.md §5 三分法，任何对位必须先裁 同源／平行／表面**，不得因功能相似就填成 Jyotiṣa 的既定规则。

---

# 四、★自我更正：红线 §7.1 命中我自己

红线 §7.1 的触发时机：「凡写『两个独立 X 同结论／互相印证／第二个见证』时，必须当场问『这两个读的是不是同一份文本？』」

**我核 Codex 那 9 条 A− 引文时，读的正是 Codex 引用的同一个 `ch001.txt`。** 故 §1 的「8 条精确坐实」**只证明引文指向正确**，既不构成第二个见证，也不能说明译本忠实。按本项目口径，那是**收敛诊断**，不是独立证据。

同理，命理项目拿本地 BPHS 去「补」Codex 的 BPHS 引文，**上游是同一份文本，不产生新的独立证据**。它能补的是**定位精度（章／页／行）与上下文完整性**，补不了**证据级别**。⇒ Codex §5 表第一行「可以贡献什么」的实际含量**比表里写的窄**。

〔这是红线 §7.1 又一个实例，也是我第二次撞它。〕

---

# 五、下一步（判断，不是选项清单）

若目标是让 v3.6 有**可验证的主张**，材料上现成的路**不是补经典**——四部书补不到，Dasha 章也补不到（要影印／别本，不是检索问题）。现成的路是：

> **把 btrack 的势层锚定判别与 ablation 的模块消融，套到 v3.6 的六阶段上**：先回答「这六个阶段各自携带多少信息、去掉哪个会塌」，再谈盲测。

理由：盲测需要一个预测对象，而**目前没有任何证据表明这六个阶段里哪一个有判别力**。先用已有消融机械件量出来，比先冻结留出集更省——否则冻完样本才发现预测对象落在零判别力的阶段上。

**待用户拍板的一件**：盲测任务种类是「预测 OutcomeSign」还是「给定 Domain 预测趋势」？这决定 Domain/Agency 是泄漏还是条件（Codex #5），不定则预测对象的字段无法冻结。

---

# 附：复现命令

```bash
cd 凭证/jyotisha_event_network_v3_6_codex
python jyotisha_event_network_v36_codex.py --self-test
python jyotisha_event_network_v36_codex.py --input samples_ld_lx_v3_6_codex.json --report r.json
python blind_test_gate_v3_6_codex.py --manifest blind_holdout_manifest_v3_6_codex.json
python counterexample_audit_v3_6_codex.py --validation-report validation_report_v3_6_codex.json
cd ../../工具/七政四余复原引擎
python jyotisa_btrack_engine.py && python jyotisa_keyswap_prereg.py && python jyotisa_ablation_to_dof2.py
```

本轮的注入式 canary 探针（证明「空 holdout 报 PASS」「嵌套标签穿门」「aspect_reverse_route 恒零」「缺标签零 failure」四条能真的翻红）为会话临时件，**未入库**；上表命令足以复现全部判词所依赖的读数。
