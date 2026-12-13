# GitHub Actions存储与计算使用审计（2026-12-13）

## 审计范围

- 仓库：`dsle01250-max/bazi`
- 分支：`chatgpt/astrology-lineage`
- 治理前HEAD：`556a2a30a2ba20d94f8659977722cea6b089d6f8`
- 方法：用户提供的两张Included usage/费用明细截图；GitHub REST API对Actions artifacts全分页读取（11页、1078项）；读取该分支workflow及产物生成脚本。
- 不包含：Git对象库体积审计、其他分支Actions用量审计、完整账单时间序列。

## 1. 截图数据

| 项目 | 截图值 |
|---|---:|
| Included Compute | $11.20 / $12.00 |
| Included Actions storage | 0.4 GB / 0.5 GB |
| Included usage重置 | 19天后 |
| Actions Linux | 1,959 min |
| Linux单价 | $0.006/min |
| Linux gross | $11.75 |
| Actions storage | 318.56 GB-hr |
| storage单价 | $0.000336/GB-hr |
| storage gross | $0.11 |
| 总gross | $11.86 |
| Billed amount | $0 |

Compute截图一处显示$11.20，明细按1959分钟计算为$11.75。截图没有提供足以解释该差异的时间戳/统计范围，故分别记录，不强行归一。

## 2. Actions artifacts API全分页结果

| 指标 | 结果 |
|---|---:|
| API total_count | 1,078 |
| 实际分页取得 | 1,078 |
| 未过期 | 1,078 |
| 其他分支artifact | 0 |
| 名称前缀 | 全部`research-acceptance-*` |
| ZIP总字节数 | 2,625,686,507 |
| 十进制GB | 2.626 GB |
| 二进制GiB | 2.445 GiB |
| 平均每个artifact | 2.323 MiB |
| 最早创建 | 2026-12-03T11:32:10Z |
| 最新创建 | 2026-12-13T04:34:08Z |
| 最新artifact ID | 16656765866 |
| 最新artifact大小 | 2.78 MiB |
| 最新到期日 | 2027-03-13T04:33:01Z |

全部1078项的workflow_run.head_branch均为`chatgpt/astrology-lineage`。Runs API返回total_count=1079；最新Run #1079、Run ID 49067155033，结论success。

### GB-hour与当前总字节数不是同一指标

Actions API显示当前所有未过期artifact的字节数；账单明细显示本周期累计GB-hour。318.56 GB-hour若按30天/720小时折算，平均约0.442 GB。不能把0.4 GB Included usage当作当前所有artifact压缩包总字节数。


### 保留最新2份时的清理量估算

按本次API快照中创建时间最新的两份：

- 保留artifact：16656765866（2,912,277 bytes）、16654746454（2,911,918 bytes），合计5,824,195 bytes；
- 删除候选：1,076份；
- 可释放artifact字节：2,619,862,312 bytes，约2.440 GiB。

这是按当前API size_in_bytes计算的预估释放量；实际释放量以删除后GitHub重新统计为准。

## 3. 触发链与产物来源

原workflow：`.github/workflows/research-assets-acceptance.yml`

- `push.branches: chatgpt/astrology-lineage`；
- 每次完整fetch、全仓checkout、Node/Python验收；
- 运行`permanent_inventory.mjs`和`semantic_context_packets.mjs`；
- 最后将`$RUNNER_TEMP/research-acceptance/`整目录上传；
- `retention-days: 90`。

产物是固定Git commit的完整检索清单、语义上下文包、测试报告及辅助JSON；这些内容由该commit的Git对象和仓库脚本生成，不是每次push新产生的独立历史原证。若某份上下文经过人工语义裁决，裁决结果必须单独写回永久研究台账；不能依赖90天artifact。

## 4. 根因判断

每次push触发完整验收，是Actions compute接近Included额度的直接原因；每次上传整目录并保留90天，是artifact存储持续累积的直接原因。

- 1,959 Linux分钟 / 1,079 runs ≈ 1.82分钟/run；
- 2.445 GiB / 1,078 artifacts ≈ 2.32 MiB/artifact。

应调整触发和产物保留策略，而不是删除研究结论、Git提交或分支。

## 5. 修复状态

已在本分支修改：
1. 完整验收workflow只监听专用路径`.ci/full-acceptance.trigger`，不再监听普通push。
2. 成功运行不上传artifact。
3. 失败时只上传`acceptance-report.json`和`checkout-manifest.json`（若存在），保留3天。
4. 增加concurrency，避免重复全量任务并发。
5. 新增本地artifact清理脚本，默认dry-run，严格限定名称前缀和分支，删除需要额外确认。
6. 新增活动状态指针和项目入口链接。

本次没有运行全量CI，避免在Included usage接近上限时再消耗runner时间。提交后需核对远端文件和Actions run计数，确认治理提交未触发全量workflow。

## 6. 尚待用户执行

现有1078份artifact不会因workflow修改自动删除。可在本地Node 22+、GitHub CLI已登录且有Actions write权限的环境：

```bash
node 工具/维护/prune_research_acceptance_artifacts.mjs
```

先检查dry-run结果。确认只保留最新2份并同意删除其余`research-acceptance-*`后，再执行：

```bash
node 工具/维护/prune_research_acceptance_artifacts.mjs --keep-latest 2 --delete --confirm DELETE_OLD_RESEARCH_ACCEPTANCE_ARTIFACTS
```

删除不可恢复；脚本不删除Git提交、研究资料、分支或workflow runs。此操作本轮未执行。


## 7. 治理提交后的远端回读

- 最新分支HEAD：\`e425a10e451541912cd9b90413e1cc8f74c33cad\`。
- 8个治理文件均已从远端重新读取；路径、内容和GitHub blob均存在。
- Actions Runs总数仍为1079；最新Run仍是49067155033，head_sha仍为治理前研究锚点556a2a30a2ba20d94f8659977722cea6b089d6f8。
- 因而本次治理提交没有触发新的全量验收；专用触发文件尚未创建/更新。
- 清理脚本已通过JavaScript语法检查，但未连接用户本地gh认证，也未执行删除；删除仍需用户本地dry-run和显式确认。
