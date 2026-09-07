# Jyotiṣa 事件网络 v3.6（Codex 工件）

作者：Codex。这个目录把现有 v3.6 假设冻结成可复核的数据契约和最小验证器。`ld/lx` 只用于训练拟合与反例校准，当前没有真正的盲留出集，因此任何分数都不能写成样本外验证。

## 研究边界

研究对象是规则系统的可执行结构，不是对个人命运作结论。事件记录只保存用户已经报告的事件窗口和标签；不补造日期、不把缺失的 D9/D7/力量资料当作已确认、不用事后改标签换取通过。

规则来源分成三层：

| 层 | 含义 | 本目录中的用法 |
|---|---|---|
| `classical_source` | 本地书籍文本或可定位的古典译本/影印本 | 保存原句或近原句，并标版本/页或文件行号 |
| `engineering_reconstruction` | 为执行而作的结构化重写 | 明确标 `C`，可计算但不能冒充古典原句 |
| `sample_inference` | 从 `ld/lx` 事件归纳的候选关系 | 只作 `training_only`，必须保留反例和失败类型 |

四本外部书在本工件中使用的是可定位的 OCR/编译文本或英文译本入口；它们不是本地的批校本。对应链接和证据级别写在 `rules_v3_6_codex.csv`，必要时应回到影印页核对。

## 六阶段契约

```text
NatalTopology → ADModule → PairProcess → MDTransmission → DomainConfirmation → Outcome
```

1. **NatalTopology**：只建立 `lorded_house → placement_house` 的主路由。合相、互相相位、互换等 `Sambandha` 进入 modifier；只有数据显式写出 `route_capable=true` 才能成为额外路由。
2. **ADModule**：检查 AD 行星是否在本命节点中，并列出其落宫与所主宫。
3. **PairProcess**：计算 `RelativeHouse(AD,MD)`，输出过程算子（例如 8=`transformation_dependency`）和 6/8/12 的风险先验。风险先验不产生 `OutcomeSign`。
4. **MDTransmission**：只有显式、强的 MD↔AD `Sambandha` 才能把传递记为 `confirmed`。modifier-only 的相位不能偷偷生成反向 lordship 边。
5. **DomainConfirmation**：独立检查目标宫、Karaka、Varga、Dignity/Strength。缺任一被声明为必需的证据，就记录 `domain_varga_missing` 或 `strength_missing`。
6. **Outcome**：分别记录 `Participation`、`Flow`、`OutcomeSign`、`Magnitude`。例如“参与度上升但收入下降”是 `up + compensatory + negative`，不能被压成“激活所以吉”。

事件只有在所有必需阶段都通过时才可称为结构上完整；即使完整，`evidence_scope=training_fit` 仍只输出 `TRAINING_ONLY`。

## 机器可读文件

- `rules_v3_6_codex.csv`：经典原句/工程规则/样本推断的逐条台账，含允许用法、禁用用法和判别器。
- `source_matrix_v3_6_codex.csv`：按 Bhava、Lord、Karaka、Sambandha、RelativeHouse、Strength/Varga、Transit、Outcome 对五部书做横向对账。
- `samples_ld_lx_v3_6_codex.json`：双 chart 输入和 15 个事件 fixture，可直接喂给验证器。
- `samples_ld_lx_v3_6_codex.csv`：便于人工审阅的扁平表，保留 `Domain, Agency, Participation, Flow, OutcomeSign, Magnitude, failure_type`。
- `blind_holdout_template_v3_6_codex.csv`：空白留出集模板；冻结标签后才能填入 `blind_holdout`。
- `blind_holdout_manifest_v3_6_codex.json` + `blind_test_protocol_v3_6_codex.md`：盲测预注册和泄漏门；当前 holdout 数为 0。
- `blind_test_gate_v3_6_codex.py`：检查标签泄漏、样本重叠和规则漂移。
- `counterexample_audit_v3_6_codex.py` + `counterexample_audit_v3_6_codex.md`：把 hard-negative、activation=positive、Native-only agency 三个捷径变成回归审计。
- `validation_report_v3_6_codex.json`：运行验证器后生成的逐事件阶段结果。
- `jyotisha_event_network_v36_codex.py`：仅使用 Python 标准库，支持 `--self-test` 与 JSON 验证。

## 已固定的反例和失败类型

- `ld Jupiter/Saturn`：MD→AD 相对宫为 8，但用户报告的是辞职创业成功；8 只能解释转化/依赖过程，不能硬编码为负面。
- `ld Jupiter/Mars`：相对宫为 6，同时名声上升、精神消耗变大；保留 `mixed + compensatory`。
- `lx Venus/Venus`：本人事业参与度上升，但收入、客户、社交活动下降；强制保留 `outcome_sign_miscalibrated`，用于阻止“激活=吉”。
- `lx Mercury/Rahu`、`lx Ketu/Mercury`：家庭/配偶主体参与，若用 Native-only 预测会出现 `agency_misattributed`。
- D7 Mars 已校正为 `Capricorn / D7H6`，其特殊相位指向 Aries 的 D7 Jupiter；旧的 `Aquarius / D7H7` 路径不得复活。

## 当前缺口

1. 本目录没有独立冻结的 `ld/lx` 原始盘面、精确事件日期、D9/D7 全部证据包，因此样本不能充当盲测。
2. BPHS 本地蒸馏版本当前只覆盖 45 章且没有独立的完整 Dasha 章节；Dasha/Antardasha 规则须标为外部编译入口或待补源。
3. Phaladeepika、Saravali、Jataka Parijata、Sarvartha Cintamani 的当前引用入口仍需逐页影印核对；机器台账保留了这一证据边界。
4. 下一轮应先冻结一小批未读事件的日期、角色和 OutcomeSign，再运行 `blind_holdout`，不能从现有 15 行中切分伪造留出集。
