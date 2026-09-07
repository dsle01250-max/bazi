# v3.6 验证报告（本次运行）

运行对象：`samples_ld_lx_v3_6_codex.json`  
验证器：`jyotisha_event_network_v36_codex.py`  
自检：`SELF_TEST_PASS 4`

## 计数

| 项目 | 结果 |
|---|---:|
| 事件总数 | 15 |
| `training_fit` | 15 |
| `blind_holdout` | 0 |
| 阶段不完整 | 8 |
| 可通过六阶段机械门的训练行 | 7 |

“可通过六阶段”只表示输入字段完整，不表示预测正确；因为这 15 行的标签已经参与了模型形成，统一仍报告 `TRAINING_ONLY`。

## 关键机械结果

- `ld Jupiter/Saturn 2016` 的相对宫为 8，过程算子为 `transformation_dependency`，结果仍为 `positive/high`。因此 8 宫只提供过程/风险先验，不能写成 hard-negative。
- `ld Jupiter/Mars` 的相对宫为 6，输出 `mixed`，而不是把名声上升或精神负担单独抹平。
- `lx Venus/Venus` 输出 `up + compensatory + negative + high`，对应“参与度上升但收入、客户和社交活动下降”；这条是 `outcome_sign_miscalibrated` 的核心回归样本。
- `lx Mercury/Rahu` 与 `lx Ketu/Mercury` 的 Agency 保留为 `Household/Spouse`。如果把它们改成 Native-only，验证记录应增加 `agency_misattributed`。
- D7 canary 通过：Mars=`Capricorn`, D7H6；旧 `Aquarius/D7H7` 路径不会被自检接受。
- Saturn↔Moon 的 mutual aspect 默认是 modifier；没有生成反向 lordship route。

## 不完整行的含义

`domain_varga_missing`、`strength_missing` 和 `data_missing` 不是模型失败后补解释，而是输入证据缺口。下一轮若要把任一行放进盲留出集，必须在看不到结果标签的前提下先冻结事件日期、Domain、Agency、Participation、OutcomeSign、Magnitude，再补齐所需证据包。

机器版逐事件输出见 `validation_report_v3_6_codex.json`；扁平审阅表见 `samples_ld_lx_v3_6_codex.csv`。

