# 研究资产复用入口

当前主线迁移 M01–M05 已按范围验收；状态 RESEARCH_ALLOWED；GZ583/GZ584 条件算子已正式回归发布；完整原生历法仍阻塞，下一任务GZ585历史太阳输入交集。此状态允许在实际预检后开展有新增价值的研究，不代表历史结论全面通过。

## 索引与接续

- migration_status.json：活动门禁及未闭合项。
- registry.json / semantic_index.json：30个共享算子（含新注册的纪元加时日躔条件算子；以registry实时为准）、参数版本、依赖及17类近期主题处置。
- cache_seed.json / cache_m02.json / cache_m02_variants.json：51个签名结果及前置依赖。
- existing_data_index.json / archive_index.json：旧数据候选与20轮历史结果归档。
- legacy/summary.json / external_registry.json：978条旧台账、13个既有引擎入口；候选关联不等于语义验证。
- migration_m02_receipt.json、migration_m05_receipt.json、migration_cli_receipt.json、migration_lookup_receipt.json：本轮检查回执。
- ../../研究整理/研究资产迁移验收_chatgpt.md：验收范围与限制。
- ../../凭证/研究资产迁移接续_chatgpt.md：后续研究接续。

## 使用（仓库根目录，Node 22+）

```sh
node 工具/研究资产_chatgpt/cli.mjs gate
node 工具/研究资产_chatgpt/cli.mjs preflight 纪元
node 工具/研究资产_chatgpt/cli.mjs lookup 正交
node 工具/研究资产_chatgpt/cli.mjs textsearch 正交
node 工具/研究资产_chatgpt/cli.mjs data 历推P45
node 工具/研究资产_chatgpt/cli.mjs archive GZ565.syntaxfix
node 工具/研究资产_chatgpt/cli.mjs plan gt.node.compare.v1 small
node 工具/研究资产_chatgpt/cli.mjs run chart.conditional.v1 raw --full
node 工具/研究资产_chatgpt/cli.mjs impact leapPolicy
```

`preflight` 只完成查重检索，不授权新计算。记录复用ID、参数、参考系、数据版本和真正新增差异。 `plan` 与默认 `run` 只读缓存；需要新的结果必须明确差异、理由，才使用 `--allow-new --reason "与计划delta完全一致" --publish --preflight /path/to/reviewed-receipt.json`，保存结果并提交到研究分支。 `--params` 可传已登记参数的JSON文件，例如闰月标签 `{"leapPolicy":"next"}`；禁止未知参数和未经验证的参考系混用。 `--input` 依算子已声明的输入合同，不能把固定样本冒作任意年代通用引擎。

旧引擎使用 external_registry.json 和 legacy_bridge.py，核对原源码、依赖与签名；真实Python gateway工程验收已完成，最新修改仍查CI。原脚本仍保留，避免重复移植。GZ565原归档语法失败保留，独立syntaxfix归档可查询。

## 证据边界

原51条seed缓存及新增2条正式条件回归结果均已登记；不把新增合成fixture当作古盘。条件日月与符号排盘通过，完整原生五星、九道、注历、地方交食、古盘及历史传播仍未闭。未落盘的旧现代序列只允许引用原报告摘要；逐行缺失不应伪造，确有必要才登记一次新数据迁移。全仓旧语义逐项验收仍未完成；真实Node磁盘CLI/CI及Python旧引擎工程验收历史回执见下。

**新GZ先查旧成果，再做增量研究。禁止通过重新编写或重跑既有算法来堆积研究轮次。**

## 永久结论生命周期与新执行门禁
新增 lifecycle_events.json、lifecycle_index.json、lifecycle.mjs、lifecycle_cli.mjs，复用既有core哈希/缓存。见../../凭证/研究方法长期记忆_成果生命周期与强制发布门禁_20261203_chatgpt.md。
```sh
node 工具/研究资产_chatgpt/cli.mjs lifecycle-lookup 正交
node 工具/研究资产_chatgpt/cli.mjs prepare plan.json > preflight.json
# 审核完整匹配路径后，才能 run ... --allow-new --reason ... --publish --preflight preflight.json
node 工具/研究资产_chatgpt/cli.mjs lifecycle-index
node 工具/研究资产_chatgpt/cli.mjs lifecycle-audit HEAD
```
新运行未入台账则下一次新运行BLOCKED；旧缓存只读不变。V8及真实Node全仓CLI/CI工程验收均已实际执行；最新变更须核最新CI。

持久回归：`node 工具/研究资产_chatgpt/lifecycle_selftest.mjs`；实际磁盘fixture 15/15，详细见 lifecycle_disk_fixture_receipt.json。GZ583全文预检计划见 ../../凭证/GZ583_纪元正交与月度全文预检计划_chatgpt.json；仍UNDECIDED，不能当新运行授权。

## 真实全仓验收（2026-12-03）
GitHub Actions push 工作流 .github/workflows/research-assets-acceptance.yml 在研究分支自动执行 full_repo_acceptance.mjs。实际验收 23/23 PASS，固定HEAD 074c55320b8832020d0d10a361478ec6ede0e312，Run 47096793690；见 full_repo_acceptance_receipt.json。完整Git对象、12599原路径+1无损映射、0缺失。GZ583全文检索已完成但未审核（680路径），后续须针对实际执行HEAD重新prepare并逐路径审查。旧Python引擎及全库历史语义仍未验收；上述旧“全仓CI未实跑”说明保留作历史，现由本节覆盖。

## 工程最终验收（2026-12-03）
真实远端 CI 47098540825：Node23/23、Python13/13、隔离统一发布11/11；见 acceptance/engineering_closure_a03d601c.json，完整Python报告/检索基线和增量均永久保存。旧Python gateway的新增运算也强制--publish/--preflight，不允许未登记结果后继续新算。GZ583仍待逐项语义审核，不把工程PASS当历史通过。


## 2026-12-04 有限任务与防复发
[永久规范](../../凭证/研究方法长期记忆_有限任务验收与增量预检防复发_20261204_chatgpt.md)。`migration_status.json.lifecycle.currentRequest`为当前任务唯一机器指针，旧GZ583广词计划只保留历史审计。
```sh
node 工具/研究资产_chatgpt/cli.mjs prepare '<活动请求plan路径>' > /tmp/request-preflight.json
# 人工逐路径真实审查；若HEAD有后续提交，保留原收据并迁移：
node 工具/研究资产_chatgpt/cli.mjs rebase-preflight /tmp/request-preflight.json > /tmp/request-preflight-next.json
# 查看reviewDelta，新增/修改/重开/未审核全部处理；收据文件在仓库外，避免tracked变更阻塞授权。
```
精确请求的新运行仍需完整当前HEAD审核、理由和发布，UNDECIDED不能运行。正式REUSE、NEW/REGRESSION发布验收或明确BLOCKED终结活动队列；独立后续另建计划，历史证据不因此升级。CI同时保留旧范围和当前请求完整路径对象清单。隔离Python网关回归从cli.mjs递归复制实际静态相对模块依赖，防止注册新模块时测试夹具遗漏依赖；跨工具目录或动态import需显式处理，不跳过Node/Python失败。

同一精确请求的UNDECIDED草案完成真实审核后，使用 `node 工具/研究资产_chatgpt/cli.mjs finalize-preflight /tmp/request-preflight-next.json NEW '有区分力的真实新增理由' > /tmp/authorized-receipt.json`（或REGRESSION）。仅允许最终disposition改变；planHash防止误迁移请求，当前HEAD和完整审查仍强制。旧无planHash收据不自动迁移。新计算仍须 --allow-new --reason 与plan.delta一致 --publish --preflight 正式收据，结果落生命周期台账。

## 2026-12-04 已完成的条件算子正式回归
见 `publications/anchor-regression-20261204/report.json`、`preflight.json`、`status-handoff.md`，CI 47320150411 成功、授权HEAD 47e0123c5c7aa31a9de3b66007f791b30e699439。已登记result key 722dc6abac2a03831129a60ddd13f38038216b54116d40761f79ac781db450d8；同签名只读复用，不再重新执行。固定任务的178项审核是已完成的历史收据，不为下一任务授权；migration_status.lifecycle.nextTask给出下一研究任务。当前请求指针保留用于旧CI查询，不是活动新运行许可。

## GZ584 活动请求
新登记 jiyuan.solar.event.anchor.v1，源代码QA 15/15，未生产发布。当前请求指针已切换到 GZ584 加时日躔条件接口草案（UNDECIDED）；GZ583前一终结指针保留在 previousTerminalRequest。必须实际固定HEAD prepare及完整审核后才可正式授权；不得重复旧178项。

## GZ584 正式回归终结
CI47324691652，授权HEAD aaf352d681bbd9399a7b24a76375fa41fc4838c9，90/90，正式结果 c7e5ce75a1dfc5fe2ea40ae3be140914a46a23a4e3d6a9df3389ba0810bdc840；报告 工具/研究资产_chatgpt/publications/solar-event-regression-20261204/report.json。当前指针保留历史检索，不是活动新计算许可；下一 GZ585，复用旧历史输入，不再重复90项审核或同签名。原生重建、原刻与E4/E5不变。
