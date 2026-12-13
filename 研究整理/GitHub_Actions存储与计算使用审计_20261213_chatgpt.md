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

- 最新分支HEAD：`e425a10e451541912cd9b90413e1cc8f74c33cad`。
- 8个治理文件均已从远端重新读取；路径、内容和GitHub blob均存在。
- Actions Runs总数仍为1079；最新Run仍是49067155033，head_sha仍为治理前研究锚点556a2a30a2ba20d94f8659977722cea6b089d6f8。
- 因而本次治理提交没有触发新的全量验收；专用触发文件尚未创建/更新。
- 清理脚本已通过JavaScript语法检查，但未连接用户本地gh认证，也未执行删除；删除仍需用户本地dry-run和显式确认。


## 8. 仓库公开后的计费与限制补充（2026-12-13）

本次通过GitHub API再次核实：
- `private=false`
- `visibility=public`
- 默认分支仍为`main`
- ChatGPT研究分支仍为`chatgpt/astrology-lineage`

影响：
1. GitHub官方当前计费文档明确：公开仓库使用标准GitHub-hosted runners不消耗月度included compute额度；因此标准`ubuntu-latest`计算不再是原先$12 included compute预算的同类瓶颈。
2. Larger runners在公开仓库仍可能收费；公开Actions过度使用也受GitHub使用政策约束。
3. Actions artifact/log retention在公开仓库可设1–90天；不能将临时artifact当作永久档案。
4. Public不等于Git仓库无限：单次push硬限制2GB、普通Git单对象100MiB硬限制、仓库大小/目录结构/读取频率/push速率仍有平台限制和健康建议。
5. 公开分支及Git历史可被公众读取；从当前工作树删除文件不会清除历史commit中的旧内容。

本次依据：
- Actions计费：https://docs.github.com/en/billing/concepts/product-billing/github-actions
- 仓库限制：https://docs.github.com/en/repositories/creating-and-managing-repositories/repository-limits
- 大文件限制：https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github
- 公开仓库artifact保留：https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-github-actions-settings-for-a-repository

所以保留路径过滤和artifact最小化的目的从“防止耗尽私有仓库计算额度”调整为“减少重复全仓扫描、减少临时产物和噪声”；标准runner免费不代表无限制。


### 滚动接续检查器纳入后续全量验收

已将 `python -X utf8 工具/research_handoff_codex.py` 加入全量验收工作流。下一次因共享代码合同变化而触发全量CI时，会验证活动摘要章节、下一步动作、关键资产路径、Git blob SHA和SHA-256。本次没有为验证该步骤而强行启动全量CI；真实runner结果仍标记为NOT_RUN。


## 9. 滚动接续机制修订后的回读（2026-12-13）

- 最新ChatGPT研究分支HEAD：\`3c1aeb74d5d9d508c830e6f7f060947cd13de235\`。
- 仓库可见性仍为public。
- Actions workflow runs总数仍为\`1079\`；最新Run ID为\`49067155033\`，其head_sha仍为治理前研究锚点\`556a2a30a2ba20d94f8659977722cea6b089d6f8\`。滚动接续文档提交没有触发全量Actions。
- 新增/更新的连续接续资产：滚动协议、唯一活动摘要、README、AGENTS、项目长期入口、接续检查器、全量验收workflow中的检查器步骤。
- 活动摘要引用的6个关键资产路径均已通过GitHub远端逐项回读，均存在；包括GZ1262状态、实验源码、实际输出、项目入口、治理协议和本审计文件。
- 接续检查器已静态核对：优先验证滚动摘要；没有活动摘要的旧快照才回退到历史GZ状态+凭证机制；输出活动摘要及引用资产的Git blob SHA和SHA-256。
- **尚未执行真实本地端到端检查或全量CI**；workflow已加入检查步骤，等待下一次有真实共享代码合同变化时执行，不为测试接续摘要而单独启动全量CI。



## 10. 首批实际整理与清理（2026-12-13）

- 审计基线：`ec4b6f0e56165eddb6582fb7bda029537655fa6d`，仅ChatGPT研究分支。按Git目录tree检查：凭证目录直接文件2236份，其中旧式GZ接续稿1220份、2,644,124 bytes；研究整理目录1644份，其中86组同轮专题报告/状态文件的Git blob完全相同，重复路径名义大小344,749 bytes；接续目录55份、对话导出目录11份均未批量改动。
- 首批选择GZ1260、1261、1262的三个旧接续稿（合计10,050 bytes）。逐份读取并与研究状态/专题研究稿/活动摘要对照；补齐仍有效的三字段区别、历史来源、P72/P.4071/P27边界及下一步算子序列。改写已发现的状态文件旧路径引用为不可变历史链接。移除当前树中的这三个重复接续路径；每份原件仍能从基线commit完整恢复。未删除原始证据、代码、实际输出、研究报告、其他分支或任何Git历史。
  - 凭证/GZ1260转GZ1261_1113宿曜运命勘录版本层级与原图门禁_chatgpt.md | blob `c26e83484f9e8a4dadaa19e0e96f6d7ec8bd385e` | [历史接续原件（固定提交，可完整恢复）](https://github.com/dsle01250-max/bazi/blob/ec4b6f0e56165eddb6582fb7bda029537655fa6d/%E5%87%AD%E8%AF%81/GZ1260%E8%BD%ACGZ1261_1113%E5%AE%BF%E6%9B%9C%E8%BF%90%E5%91%BD%E5%8B%98%E5%BD%95%E7%89%88%E6%9C%AC%E5%B1%82%E7%BA%A7%E4%B8%8E%E5%8E%9F%E5%9B%BE%E9%97%A8%E7%A6%81_chatgpt.md)；Git blob: `c26e83484f9e8a4dadaa19e0e96f6d7ec8bd385e`
  - 凭证/GZ1261转GZ1262_1113图版与积日双盘控制_chatgpt.md | blob `9fbc5e1eb5d7ea948157cd821e1ea642029cd937` | [历史接续原件（固定提交，可完整恢复）](https://github.com/dsle01250-max/bazi/blob/ec4b6f0e56165eddb6582fb7bda029537655fa6d/%E5%87%AD%E8%AF%81/GZ1261%E8%BD%ACGZ1262_1113%E5%9B%BE%E7%89%88%E4%B8%8E%E7%A7%AF%E6%97%A5%E5%8F%8C%E7%9B%98%E6%8E%A7%E5%88%B6_chatgpt.md)；Git blob: `9fbc5e1eb5d7ea948157cd821e1ea642029cd937`
  - 凭证/GZ1262转GZ1263_原版面访问审计与日期错位复核_chatgpt.md | blob `54ea0752562197346c01fc01050f76a565bfc998` | [历史接续原件（固定提交，可完整恢复）](https://github.com/dsle01250-max/bazi/blob/ec4b6f0e56165eddb6582fb7bda029537655fa6d/%E5%87%AD%E8%AF%81/GZ1262%E8%BD%ACGZ1263_%E5%8E%9F%E7%89%88%E9%9D%A2%E8%AE%BF%E9%97%AE%E5%AE%A1%E8%AE%A1%E4%B8%8E%E6%97%A5%E6%9C%9F%E9%94%99%E4%BD%8D%E5%A4%8D%E6%A0%B8_chatgpt.md)；Git blob: `54ea0752562197346c01fc01050f76a565bfc998`
- 其他1217份旧接续稿及86组同blob路径暂保留：尚未逐项完成语义吸收及当前树全部引用检查，不能仅凭文件名或重复blob自动删除。Git对相同blob已去重，删路径不会回收同等对象容量；本次只减当前树冗余。默认分支代码搜索无结果不代表该研究分支全树无引用，本轮未取得全树git grep结果。
- Actions再次读取11页，共1078个未过期、唯一ID、名称精确匹配research-acceptance-40位commit SHA、且属于本研究分支的产物，合计2,625,686,507 bytes；保留最新2份（16656765866、16654746454）时，候选1076份、2,619,862,312 bytes。连接器无artifact删除操作，未执行远端artifact删除，不把候选释放量记为已释放；仍可使用已有本地gh清理脚本。未下载/复核每份ZIP内部的独有运行材料，删除前先确认相关历史回执已保存。
- 接续检查器发现中文路径会被git ls-tree默认转义，导致活动摘要选择错误；本地真实临时Git仓库回归证实旧方法失败、-z NUL分隔方法通过。此批修复快照路径枚举。整个仓库Python检查器/全量CI未运行，不能标PASS；远端提交后按固定快照核查活动摘要及关键路径。
- 本次清理不新增GZ研究节点，GZ1263原影查找仍为下一动作。后续只在真实研究增量或独立整理批次完成时原子提交；不为记录本次commit自身SHA而再提交。


## 11. 第二批整理：精确重复筛选与全树引用审计入口

- 固定基线 `ce8be8c8efb02a040f754e8c8ee36e1bdfe2fe1c`：凭证目录剩余1217份旧接续，其中79份与同GZ永久状态文件Git blob完全一致（314263 bytes），另1138份需要逐项语义核验；研究整理86组相同blob，86条冗余路径（344749 bytes）。合计165条确定内容重复的路径，名义659012 bytes，不等于Git历史或对象空间可释放量。
- 当前容器 git ls-remote 因DNS失败，默认分支代码搜索不能证明研究分支无引用。新增只读、按专用路径触发的 Git 对象级审计脚本及独立轻量workflow，覆盖长路径，不运行全量验收，不上传artifact，不赋予写权限。审计查普通/URL/JSON转义文件名及疑似动态引用程序；字节相同不自动批准删除，输出需复核。
- 本次为引用审计准备提交，尚未执行删除；实际runner结果、引用改写及原子删除另按审计回执核定。保留GZ1263→1264原证任务。


## 12. 第三批：只读全树审计完成，首批精确重复归并

- 审计快照 `dc39175aec5622f4d7915d4ccb2032ecea84af39`，Run 49089036327 / Job 151001105471，SUCCESS。实际读取日志：16886条跟踪blob路径、16632个唯一blob、34个含NUL的binary blob；165条候选中87条无脚本支持格式的字面引用，78条有引用。
- 逐项检查审计报告提示的10个潜在动态调用者：GZ509历史格式测试为内存夹具；research_handoff_codex.py 当前快照优先滚动摘要、仅旧快照用旧凭证，相关测试为夹具；dian_lower_bound_tang_chain只遍历书籍；key_form_probe为按指定语料路径搜索；validator/vedic_gen为注释/标签；CLI和permanent_inventory按真实Git树检索及记账；audit脚本仅做检查。未发现当前恢复必须保留本批87条别名的硬依赖。按路径名搜索的显示结果会改变，故建立长期别名索引保留全部旧专题名、规范路径和历史blob。
- 本批移除86条研究整理专题副本及1条旧接续凭证，名义348962 bytes。固定前驱目录树中87/87原件与规范状态文件blob严格一致，规范状态均不在删除集合内。详细逐路径映射见 `研究整理/历史冗余路径归并索引_chatgpt.json`。不修改规范研究正文，不删除原证、实验、实际输出、历史commit或其他分支。
- 审计为字面引用加有限动态调用检查，不能保证外部链接、任意编码或未识别动态拼接绝对无引用；历史原路径可用固定commit恢复。剩余78条精确重复凭证有实际引用，下一批先逐项改写/分类历史链接，再合并删除；另1138条非同blob接续逐项语义归并。
- 删除与索引、活动摘要、审计记录合并为一个commit；不触发全量CI，也不改专用审计触发文件。此次不涉及1078份旧Actions artifact的不可恢复删除。GZ1263→1264原证任务保留。


## 13. 第四批：剩余78条精确重复接续凭证归并

- 前驱 `766a5890aad4a99aea10bc7f241098495b189c72`；复用成功审计 Run 49089036327 / Job 151001105471 固定快照 `dc39175aec5622f4d7915d4ccb2032ecea84af39`。165条精确重复候选的剩余78条均为旧接续凭证；当前树逐项确认删除目标与同GZ状态原blob一致。原审计100个引用路径中49个专题副本已于第三批移除，现存51个引用文件：迁移接续日志1份与规范状态50份。
- 实读51份现存引用文件；127处引用全部为历史接续标签（迁移日志77处、50份状态各1处），只替换确切的“接续：旧路径”片段，不修改其余研究正文；同一行前面的研究结论保留。引用改写为固定审计快照的历史原件链接，迁移日志另列当前规范状态路径。先分组生成未发布Git tree，再合并为一个提交，未产生中间commit。原历史文件及原blob仍可恢复。
- 本批移除78条旧凭证，名义310050 bytes。50份规范状态因引用元数据改写而改变blob，不能再声称其当前blob等同原件；归并索引保留原blob、固定快照、当前规范blob及变更原因，并同步更新第三批受影响的别名记录。其余28份规范状态保持原blob。第三批87条与本批78条精确重复候选全部处置。
- 本批不新增GZ，不改原证、实验、实际输出、研究结论、其他分支或历史。全量CI未运行；不新增Actions artifact。已审计格式及已发现的动态调用者之外的外部链接/编码仍无法保证全覆盖，固定历史链接与归并索引中的旧路径属于有意保留的恢复记录，不是当前路径依赖。
- 剩余1138份非同blob接续凭证。下一步先分批语义差异审核（从GZ1259向前）；原有实验/证据/纠错/反例/未完成方向不得覆盖，优先永久状态增量与固定历史恢复映射，待引用核验后删除。旧Actions artifact未删除；Git历史空间并未因删路径自动释放，且本轮迁移日志重写增加新blob，不能声称物理容量下降。


## 14. 第五批：语义归并预审与一次性全剩余引用普查

- 前驱 `f756bf129dc8a1e97aef8bc9012dac66fb3dbe5b`，当前1138份旧接续均需非同blob语义筛选。实读最新13组接续/状态：GZ1259、GZ1179–1168。GZ1179–1168的实质差异均为旧接续最后一个“有限下一目标”段（另有标题差异）；研究正文逐行一致。须把历史下一目标纳入同GZ状态并明确仅为当时计划，不覆盖后继成果。GZ1259需独立语义处理：原证账和GZ1260状态均已保留P72归类纠正、P.4071 Niu/Ge争议、1113三字段角色/条件算子、Kotyk页码及日期门禁。旧接续的P72命盘候选和较强对宫解释已被后续纠正，不可复活；1113日期矛盾沿GZ1262降级。待合并时保留必要历史计划及固定原件链接。
- 现有审计只覆盖同blob路径，不能用于1138份剩余文件。扩展原只读审计脚本的semantic-all模式，扫描当前固定Git树所有剩余旧凭证及对应规范状态，输出全仓引用和机械差异分类（标题/末尾有限目标差、行子集、其他差异、无唯一规范状态等）；使用GZ编号前缀索引避免上千全名正则逐项扫描。分类不等同语义审批。此轮本地独立验证字面/URL大小写/JSON转义/文件名stem五种正控及同轮不同名负控，6/6；完整远端审计待回执。
- 只更新专用审计触发文件一次以普查全部剩余候选，避免每个小批都反复启动全量或专用CI。后续每批基于审计固定快照、当前HEAD差异和具体引用语境复核再归并；新出现引用必须另核，不允许沿旧审计盲删。当前13组预审不计删除完成；本轮实际删除0，待引用报告与语义归并同一提交完成。GZ1263→1264不变。


## 15. 第六批：全量普查成功，46份非同blob旧接续实际归并

- 固定快照 `4c08792fabb460db1400fd6a1d41b3c2e247d18e`，Run 49096180446 / Job 151023587228，SUCCESS；实际解析1138/1138条候选，16722跟踪blob路径、16633唯一blob、34个含NUL对象。分类：NO_UNIQUE_STATE 406，SEMANTIC_REVIEW 655，HEADER_AND_SINGLE_PLAN_ONLY 33，RECEIPT_LINES_SUBSET 44；196份无已支持格式字面引用。该分类是机械筛选，不等同语义结论。
- 实际逐对读取33组仅历史计划差异稿，核对去同GZ标题和空行后的有序正文完全相同；把原稿最后一段有限目标逐字加入规范状态的“历史接续计划（当时任务，不是当前研究指令）”。不将旧计划恢复为现行任务；保留其他研究正文。12组无引用行子集稿（GZ658–659、707–716）实际核对除同轮标题/空行外有序正文一致，规范状态不改。GZ1259独立语义归并，结合证据账与后继GZ1260–1263，保留条件算子、来源、P72分类及P.4071争议、1113一日矛盾等，不恢复已纠正的历史计划。
- 本批共46条旧凭证，原名义102041 bytes。共实读并改写54份现存引用文件的86处引用，均为历史接续/下一步标签或GZ1259交付文件列表，改用固定快照原件链接；迁移日志同时列规范状态。分组生成未发布tree后一次提交，无中间commit。历史原件、原始/规范前后blob与当前路径全部写入同一归并索引。既有归并索引中受影响规范blob同步更新。
- 剩余1092份：无唯一规范状态406，其他语义差异654，行子集仍有引用32，单计划差异0。下一批优先32份行子集有引用稿，核实有序正文及引用语境；之后按有唯一状态/无唯一状态分流。复用本次固定审计与HEAD增量；已归并固定历史链接及索引为有意保存，非当前路径依赖。外部链接、任意编码和未识别动态拼接仍是有限审计边界。
- 研究节点GZ1263→1264不变；原证、实验、实际输出、其他分支和Git历史不改。未运行全量研究CI，旧Actions artifact未删除；路径精简不代表Git物理容量下降，迁移日志改写本身新增历史blob。


## 16. 第七批：31份正文子集归并，保护正式发布历史账

- 前驱 `6972cce0e026d9ce69dc4cde13c49cb858ddae9c`，复用全树审计快照 `4c08792fabb460db1400fd6a1d41b3c2e247d18e`（Run 49096180446 / Job 151023587228）。剩余32份有引用行子集，实际逐对读取31份并核对固定blob，去同轮标题与空行后，旧接续有序正文全部包含于对应规范状态，未遗漏旧计划或研究正文。GZ401/403/404/406–425共23份，GZ944/946–952共8份。
- 23份旧凭证被 `工具/研究资产_chatgpt/inventory/凭证.json` 引用。该文件明确为固定基线71931f60a8a1369cb6b4945e9077ccc806631b69的路径+对象清单，rootTree为凭证子树e054bc0c61b614c6bf982e035d2ff6891c0c0798而非commit根树。实际回读基线commit及子树，23/23路径、清单blob与本轮原blob一致。保留原清单字节及历史语义，不将历史路径误改为当前路径；统一归并索引记录基线恢复位置。其余当前引用为状态/迁移日志，共17文件24处，逐项改用固定快照链接。
- GZ584→585虽机械判为行子集，但同时被GZ585固定快照语义审核台账及historical-civil-slice-20261204正式发布preflight.json引用，并有项目总入口链接。preflight参与正式发布的签名/哈希链，不得为清理路径重写或破坏原件。暂保留该凭证与正式发布账，后续只有在明确证明历史恢复与运行校验不依赖现行路径时才归并；本轮不宣称处理完成。无新的GZ或研究结论。
- 本轮删除31条旧接续路径，名义52989 bytes，所有已读研究正文保留；既有历史引用索引不改原件。剩余1061份：行子集保护项1、其他深度语义654、尚无唯一状态406。下一批优先有唯一状态的深度语义候选中无字面引用且正文差异小者，不重复全仓审计；在处理过程中继续区分现行路径与固定历史账。引用普查仍限固定审计支持形式与已识别调用者，不保证覆盖任意外部引用或未识别编码；未跑全量CI。旧Actions artifact仍未删除，物理存储下降未验证。

## 17. 第八批：GZ601–608历史计划归并

- 前驱 `a4688bc0417a6b5705e47988dab2f902a2f16aeb`，复用全树审计快照 `4c08792fabb460db1400fd6a1d41b3c2e247d18e`（Run 49096180446 / Job 151023587228）。在机械分类SEMANTIC_REVIEW中选择无已支持格式字面引用、差异最小的GZ601–608。逐对实读16份文件，8/8固定blob匹配；除首行标题、空行及旧接续末段计划外，有序正文逐字一致。旧计划完整补录到规范状态，注明历史任务而非现行指令；其他正文未改。
- 对审计后两次提交的新增patch行检查候选文件名及URL编码名，未发现新增引用；不声称任意编码/动态拼接/外部引用全覆盖。未发布tree中回读两个目录，8个旧路径均不存在、8个规范状态均存在。原件、原blob、前后规范blob保留在统一索引；名义删除13052 bytes，不代表物理存储释放。此次不重写Git历史、不触碰正式发布账、原证、实验及其他分支。
- 剩余1053份旧接续：GZ584保护项1、其他深度语义646、无唯一规范状态406。下批按同一判别检查GZ609起剩余无引用小差异稿；若存在不同研究正文、版本冲突或当前引用则另审。GZ1263→1264不变。未运行全量CI，旧Actions artifact未删除。
