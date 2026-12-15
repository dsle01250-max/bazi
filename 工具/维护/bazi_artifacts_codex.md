# bazi 历史 Actions 产物：只读审计与分批保护

作者：Codex，2026-12-15。只适用于 GitHub.com 的 `dsle01250-max/bazi`（仓库 ID 1386171990），不适用于别的仓库或未来批次。**本轮删除 0 份。** [脚本](bazi_artifacts_codex.py) · [无网络测试](test_bazi_artifacts_codex.py)。不修改研究分支旧脚本；不要直接使用旧脚本的按前缀批删模式。

## 结论与证据边界

- GitHub 只读接口：11 页 1,079 份产物，12 页 1,106 次运行，分别按 ID 去重并对总数；旧批次的 1,078 份分别对应 1,078 个运行和不同提交，合计 2,625,686,507 字节，范围与[原审计](https://github.com/dsle01250-max/bazi/blob/5907750c47102aa8f2287b01584d36433a3456dd/研究整理/GitHub_Actions存储与计算使用审计_20261213_chatgpt.md)一致。另有完整仓库备份 16853468280，515,417,916 字节，不属于该批次，绝不纳入本脚本。保留筛选不延长 GitHub 的有效期。
- 本地读取 13 个远端分支头及工作流历史，核旧批次每个提交的工作流 Git 对象。仅标准版本 `d963fd53f6aaa8c460f55491b9e96859a0d3400d` 的成功运行可候选。此工作流 [上传整个临时验收目录](https://github.com/dsle01250-max/bazi/blob/556a2a30a2ba20d94f8659977722cea6b089d6f8/.github/workflows/research-assets-acceptance.yml)，包含生成的检索清单、语义上下文和执行报告。能重新生成部分内容不等于能逐字节重建当时环境。对该批次最后提交的 Git 连通性检查通过，不代表备份恢复演练。
- 从 13 个分支头的 md、mjs、js、ts、yml、yaml、py、ps1、sh、json、csv、tsv、txt 中查显式产物 ID、运行 ID、下载接口和完整产物名。8 个产物 ID、81 个运行 ID 命中，合并保护 82 份（含最新两份）。另核仓库 Releases 0、Issues/PR 3、普通评论 0，未见直接引用。不能排除外部引用、计算生成的路径、新增引用、旧版本和未检查格式。执行前应重查新引用。
- 保护集合有重叠：引用 82，非标准工作流 14（早期 10、一次性发布 4），失败 2（运行 #207、#902），最新 2。去重保留 **89** 份，共 167,148,592 字节。**989** 份共 2,458,537,915 字节（约 2.29 GiB）只列入复核，绝非删除授权。原脚本仅保留两份将多选 87 份。
- 本次用 GitHub 连接取回的真实 API 分页字段离线复跑，计划 SHA-256 为 `088711575eb3c19bdd358d1a56ce817a98d5efd669459b9a9807824924ac06a1`。未下载全批 ZIP，未验证每份内容均有其他副本。本机 gh 未登录，实测在线预览停止；离线计划不可用于备份或删除。未读取账单；产物字节不是 Git 大小，也不是可退款额度。

## 使用

在本仓库根目录使用 Python 3.10+、Git 和已登录的 GitHub CLI（命令名 gh），需有上述 GZ 历史，必要时仅 fetch 该分支，不切换分支。脚本不是 Actions 工作流。预览和备份使用 Actions 读取权限。仅在明确获得删除许可后才需要 Actions 写入权限。不要将凭据、计划、回执或 ZIP 放入仓库。

```powershell
gh auth status --hostname github.com
python -B -X utf8 工具/维护/bazi_artifacts_codex.py --dry-run --out ../bazi-audit-new
python -B -X utf8 工具/维护/test_bazi_artifacts_codex.py
```

1. 无参数也是只读预览。输出目录必须新建。检查 review.tsv 和 plan.json；REVIEW 只表示待复核。新产物不自动加入。整批 ID、摘要、大小、时间及运行与提交指纹不符、漏页或缺 Git 对象即停。回放已保存的 API 分页可加 `--snapshot 目录`，格式为 a1.json 起的 artifacts 页和 r1.json 起的 workflow_runs 页，含 total_count，每页 100 项、尾页除外。
2. 只用独立审阅的 **live-gh** 计划，保存预览时打印的计划 SHA-256。先选 1 个 ID，在仓库外另建安全备份位置；使用 `--backup` 加 `--plan 文件 --plan-sha256 摘要 --ids 编号 --store 备份目录`。核对 ZIP 长度、SHA-256、CRC、内部报告和提交，人工检查是否有唯一证据。备份不自动删除；切勿执行归档内代码。
3. 只有明确许可并确认备份可用后，才可把该次的 `--backup` 改成 `--delete`。一次 1 至 10 个明确 ID，先验证整批备份，再要求交互键入仓库名及完整 ID 列表，逐个重新读取元数据、核对运行并检查 HTTP 204。没有一键全删。任何错误均停，不自动重试。成功过的步骤无法回滚；检查 deletions.jsonl，若有 request 无 http-204，先查远端，不盲重试。以后只用同一已审计划中尚未处理的 ID，不能删除后按剩余数量重新放宽指纹。
4. 删除后应从远端核对选中 ID 消失、保护项存在。脚本不删 workflow run、日志、缓存、Releases、Git 内容或分支。即使保留 ZIP，也不能复原原 GitHub Artifact 的编号和地址。GitHub [删除说明](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/remove-workflow-artifacts) · [权限和响应码](https://docs.github.com/en/rest/actions/artifacts) · [计费说明](https://docs.github.com/en/billing/concepts/product-billing/github-actions)。
