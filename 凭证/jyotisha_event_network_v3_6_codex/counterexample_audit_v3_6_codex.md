# v3.6 反例审计

输入：`validation_report_v3_6_codex.json`。这不是命中率，而是把三种容易复活的朴素捷径变成失败计数。

| 被审计捷径 | 失败数 | 固定反例 |
|---|---:|---|
| 6/8/12 ⇒ hard-negative | 1 | `ld_jupiter_saturn_2016`：相对 8 宫但结果 positive/high |
| Participation up ⇒ positive | 5 | 含 `lx_venus_venus`：参与上升但结果 negative/high |
| 所有事件 ⇒ Native agency | 5 | `lx_mercury_rahu_2010`、`lx_mercury_jupiter_2013`、两条待确认生育行、`lx_ketu_mercury_2024` |
| modifier-only aspect ⇒ reverse route | 0 | Saturn↔Moon 相位只作为 modifier |

当前 15 行全是 `training_only`，盲留出为 0；因此这些计数只说明捷径在已知样本上会失败，不能推广成预测准确率。

