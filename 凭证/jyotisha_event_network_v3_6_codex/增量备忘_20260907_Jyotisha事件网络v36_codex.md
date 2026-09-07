# 增量备忘：Jyotiṣa 事件网络 v3.6 契约化与双样本反例

作者：Codex  
日期：2026-09-07  
证据范围：本地 BPHS/Brihat Jataka 英文文本、Saravali 英文 OCR 译本、三本在线 OCR/编译入口，以及用户在前序对话提供的 `ld/lx` 事件窗口。

## 研究认识改变了什么

这轮没有把 `MD/AD relative-house` 继续当成吉凶开关，而是把它冻结为过程算子。经典材料确实反复给 6/8/12 一个不利先验；但 `ld Jupiter/Saturn` 的相对 8 宫却对应辞职并建立满意的独立事业。因此规则现在分成：

```text
相对宫位 → PairProcess（过程/成本）
OutcomeSign → 由 Domain、Agency、Participation 与现实标签单独裁定
```

同样，`Sambandha` 被保留为次级传播接口：它能把另一行星所主的宫域带入同一模块，但不能在没有显式登记时生成反向 lordship 路由。`lx Venus/Venus` 的事业参与度上升而收入、客户、社交下降，成为“激活/参与上升不等于结果为正”的固定回归样本。

## 经典层（原句/译本层）

- **Bhava–Lord–Karaka**：BPHS 和 Brihat Jataka 的本地文本都要求同时看宫、宫主、占宫/相宫行星与力量；Phaladeepika 的编译摘录进一步把“宫、宫主、Karaka 同强”写成多条件汇聚。不能从单宫或单星直接下结论。
- **Sambandha/Drishti**：BPHS/Brihat Jataka 给出第七相位和 Saturn/Jupiter/Mars 特殊相位；Phaladeepika 的编译入口列出交换、合相、互相相位、Kendra、Trikona 五种连接；Saravali 的译本把被影响的宫域描述为“相应领域发生变化”。这些规则支持传播/调制，但不自动支持反向路由。
- **Strength/Dignity/Varga**：BPHS 的 Shad Bala、Sapta Vargaja、Vimsopaka，以及 Saravali 的 exaltation/Moolatrikona/own/friendly sign/Navamsa 等，都是执行质量或确认先验。缺分盘或缺力量组件时，机器表必须报缺失。
- **MD/AD relative-house**：Phaladeepika 的编译验证段把 Bhukti 从 Dasa lord 起算；相关 6/8/12 的不利描述保留为风险先验。Sarvartha Cintamani 编译入口则把 Dasa lord、Bhukti lord 与 transit 拆成分层触发。当前没有把这些入口冒充 BPHS 的完整 Dasha 原典；本地 BPHS 当前版本也没有独立完整 Dasha 章。

## 工程层（v3.6 冻结）

六阶段为：

```text
NatalTopology → ADModule → PairProcess → MDTransmission → DomainConfirmation → Outcome
```

主路由只来自 `lorded_house → placement_house`；`Sambandha` 只有 `route_capable=true` 才可进入额外路由。`MDTransmission` 默认允许“未确认但不阻塞”，若事件把 transmission 声明为必需而没有强连接，则机械失败。`DomainConfirmation` 只验证已提供的房、Karaka、Varga、Strength 证据；它不替用户补证据。`Outcome` 把 `Participation`、`Flow`、`OutcomeSign`、`Magnitude` 分开存储。

## 样本层（不是验证）

15 行 `ld/lx` 均标为 `training_fit`，`independent_confirmation=false`，盲留出集为空。验证器运行结果：15 行、8 行因 Domain/Varga/Strength 或日期证据缺失而 `INCOMPLETE`，7 行字段完整但仍只报 `TRAINING_ONLY`。这些数字是契约与失败分类的机械结果，不是命中率。

## 失败类型台账

当前固定使用：`no_natal_edge`、`ad_not_active`、`pair_process_mismatch`、`md_transmission_unconfirmed`、`domain_varga_missing`、`strength_missing`、`outcome_sign_miscalibrated`、`agency_misattributed`、`data_missing`、`flow_label_mismatch`、`contradictory_evidence`。本轮实际触发的主要是 `domain_varga_missing`、`data_missing`；`agency_misattributed` 与 `outcome_sign_miscalibrated` 写入样本列，作为下一轮规则回归目标。

## 下一步

先冻结一小批未读事件的日期、角色和四个 Outcome 字段，再把它们放入空白 `blind_holdout_template_v3_6_codex.csv`。在标签冻结前不得从现有 15 行切分留出集，也不得为通过机械门而补造 D9/D7 或力量资料。

新增反例审计把三种捷径机械化：6/8/12 硬负面在 `ld_jupiter_saturn_2016` 失败 1 次；“参与度上升即正面”失败 5 次；Native-only agency 失败 5 次；modifier-only 相位制造反向路由失败 0 次。由于所有行都是 training-fit，这些是规则淘汰证据，不是准确率。
