# v3.6 → v3.7 版本差异台账

作者：Claude-A　日期：2026-09-08
基线：`凭证/jyotisha_event_network_v3_6_codex/`（codex/work `2dd01cd`，**未改动、未覆盖**）
本目录 = **修订候选**，不是新快照替换。旧失败不改成成功；旧报告原样保留。

## 0. 一句话

**这次修的是【错误进不进门】，不是【盘面进不进门】。** 逐行判定在 15 行真实样本上
**15/15 完全不变**——因为这批数据一个洞都没踩到。修的是将来会踩的洞。

## 1. 逐处改动

| # | 位置 | v3.6 行为 | v3.7 行为 | 对应发现 |
|---|---|---|---|---|
| A | `evaluate_event():stage_ok` | 六个阶段**只有 NatalTopology** 消费自己的 failures，其余五个只看一个 status 字符串 | 六个阶段门**全部**消费自己的 **error 级** failure；`severity=warning` 记录但不阻断 | Codex #3（范围低估）· 一八五续 2.2-C |
| B | `domain_confirmation()` | requirement 键名无校验：拼错 `house`/`vargas` ⇒ 静默返回 **`confirmed`**（主动假阳性） | 未知键 ⇒ `schema_invalid`（error）；并新增 `evidence_checked` / `checks_run` 把 `not_required` 与 `confirmed` 分账 | Codex #2（低估）· 一八五续 2.2-B |
| C | `outcome()` | 三个标签**全缺**也零 failure（`"unknown"` 在 `ALLOWED_*` 里 + `.get` 默认值），完整性实际由 `observed_text` 这段散文把关 | **缺失**=error（阻断）；**显式 `"unknown"`**=warning（记录不阻断）。缺失／已知未知分开 | 一八五续 N1（Codex 未报） |
| D | `pair_process()` | 事件自带 `md_sign`/`ad_sign` **覆盖**盘面值 ⇒ 本阶段结构上不吃盘面 | 盘面优先、事件字段仅 fallback；记 `sign_provenance`；两者冲突 ⇒ `contradictory_evidence` | 一八六续 P3（实测 15/15 不吃盘面） |
| E | `blind_test_gate` | 空 holdout ⇒ **`PASS` + 退出码 0**；泄漏检查只查顶层键；`predictions_generated` 是无载荷布尔旗标，那一支还是死代码 | 空 holdout ⇒ **`NOT_RUN` + 退出码 3**（PASS=0/FAIL=2）；泄漏检查**递归**；声明已生成预测必须给出 `predictions` 载荷 | Codex #4 · 一八五续 2.2-D／N2／N3 |
| F | `counterexample_audit` | `aspect_reverse_route` 查 `edge_type==explicit_sambandha_route and route_capable is not True`，而生产者在造这条边时**硬写** `route_capable=True` ⇒ **结构上恒零**；且是 self-test 唯一没覆盖的一项 | 改为对 `modifiers` 求证：每条该类边必须有一条 `route_capable=true` 的登记项背书；self-test 补**正负两条 canary** | 一八五续 2.2-E（判词方向修正） |
| G | `self_test()` D7 fixture | 把 `house: 6` 写进 fixture 再断言为 6，只证明字典透传 | 删掉硬写值，迫使 `whole_sign_house` 真算（Leo 起 Capricorn⇒6、Aries⇒9） | Codex #7（前半） |
| H | 新增 `vedic_chart_adapter_v3_7_claude.py` | 无 | 把 `工具/传承引擎/vedic_gen.py`（mingli-paipan skill 的 `--system vedic` 后端）接进来：**度数** + 真算 **Vimśottarī MD/AD** | 命理侧供给核查 |

## 2. 自检覆盖

| | v3.6 | v3.7 |
|---|---|---|
| validator | `SELF_TEST_PASS 4` | **`SELF_TEST_PASS 9`**（+4 条在 v3.6 全部悄悄通过：非法标签／缺标签／拼错键／flow 矛盾） |
| gate | `BLIND_GATE_SELF_TEST_PASS 5` | **`8`**（+空 holdout 不得读作 PASS／嵌套泄漏／预测载荷） |
| audit | `COUNTEREXAMPLE_AUDIT_SELF_TEST_PASS 3` | **`5`**（补上唯一没覆盖的那一项，正负双向） |

## 3. A/B 实测（同一批 15 行、同一套扰动，扰动逻辑 import 自一八六续预注册工具）

- **基线逐行判定：15/15 完全一致**（v3.6 与 v3.7 的 8 INCOMPLETE 是同样那 8 行）。
- **结果标签扰动下的门翻动总数：8 → 52**。且方向验过：
  `typo_requirement` 在 v3.6 是 **False→True 假阳性 8 次、拦截 0 次**；
  在 v3.7 是 **假阳性 0 次、拦截 7 次**——**方向完全反转**。
- **盘面内容扰动下的门翻动：0 → 15**（`reassign_signs` 下 PairProcess 门翻 15/15）。
  ★**但这不是"模型开始分辨盘面了"**：追查机制发现 15/15 全部来自
  `contradictory_evidence`（盘面与事件自报不一致）。**把事件自带的 `md_sign`/`ad_sign`
  删掉后，同样的盘面扰动下 PairProcess 门翻动 = 0/15**，而 `relative_house`
  在输出层仍变了 13/15。⇒ **盘面信息进得了输出层，仍然进不了判定层。**
  这条属于**模型结构问题，不是实现 bug**，v3.7 没有解决它。

## 4. v3.7 仍然没有解决的

1. **没有预测函数**。`outcome()` 仍然读事件标签。E 只是让"声明生成了预测"必须
   拿出载荷，**没有生成预测的能力**。这是模型主张层的缺口，不是实现层。
2. **盘面差异仍进不了判定层**（见 §3）。要解决需要新算子，属于设计变更。
3. **时间轴的源典空洞照旧**：ADModule／PairProcess／MDTransmission 三个阶段
   A− 仍为 0；本地 BPHS 45 章无 Dasha 部分。H 补的是**实现**不是**证据级**。
4. **无分盘**：adapter 不产 D7/D9，`DomainConfirmation` 的 varga 要求仍无法满足。

## 5. 复现

```bash
cd 凭证/jyotisha_event_network_v3_7_claude
python jyotisha_event_network_v37_claude.py --self-test          # SELF_TEST_PASS 9
python blind_test_gate_v3_7_claude.py --self-test                # PASS 8
python counterexample_audit_v3_7_claude.py --self-test           # PASS 5
python jyotisha_event_network_v37_claude.py \
    --input ../jyotisha_event_network_v3_6_codex/samples_ld_lx_v3_6_codex.json \
    --report validation_report_v3_7_claude.json
python blind_test_gate_v3_7_claude.py \
    --manifest ../jyotisha_event_network_v3_6_codex/blind_holdout_manifest_v3_6_codex.json
    # => status NOT_RUN, 退出码 3（v3.6 对同一份 manifest 报 PASS/0）
python vedic_chart_adapter_v3_7_claude.py                        # 中性历元演示
cd ../.. && python 工具/jyotisha_v36_v37_gate_ab.py              # A/B
```
