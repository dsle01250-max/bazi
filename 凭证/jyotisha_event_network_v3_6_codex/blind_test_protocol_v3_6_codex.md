# v3.6 盲测协议

这份协议把“不能事后解释失败”变成输入门，而不是写在报告里的承诺。

## 冻结顺序

1. 先登记未读事件的 `sample_id/chart_id/period/domain/agency/md/ad`，不得写入 `Participation/Flow/OutcomeSign/Magnitude/observed_text/failure_type`。
2. 冻结规则版本（当前为 `v3.6`）和训练样本 ID 集合。
3. 运行 `blind_test_gate_v3_6_codex.py`。只有 `PASS` 才能进入预测阶段；空 holdout 只能说明协议完整，不能说明模型已验证。
4. 预测后才解封结果标签，并另行登记每阶段失败类型。禁止把 holdout 行移回训练集，禁止变更规则版本后重跑并挑选结果。

## 机械拒绝条件

- `holdout_leakage`：holdout 中出现结果标签、观察文字、失败类型，或标签未先冻结。
- `sample_overlap`：训练和 holdout 的 `sample_id` 重叠，或 holdout 内重复。
- `rule_drift`：运行规则版本与冻结版本不同。
- `data_missing`：缺少构成事件输入所需的最小字段。

## 本次状态

`blind_holdout_manifest_v3_6_codex.json` 是预注册占位文件：规则版本已冻结，holdout 数为 0，预测尚未运行。它的机械门应通过，但研究状态仍是“尚无盲测结果”。

