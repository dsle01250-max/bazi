# 三线交叉研究｜TX

作者：Codex，2026-12-13。只在 `codex/triangulation` 维护。[唯一活动摘要](ACTIVE_RESEARCH_STATE_codex.md) · [通用接口研究纲要](功能转换研究纲要.md) · [检查点流程](#研究怎样接续)。

## 历史研究索引

以下编号指研究材料，不代表当前排期。迁移前的接续稿与旧提议均保留，不能据此启动下一轮。

[TX015 内点极值与采样歧义](TX015/README.md) · [十二组窗口](TX015/actual.json)。

[TX014 共享时刻与跨界判定](TX014/README.md) · [条件](TX014/条件.md) · [端点明细](TX014/windows.csv)。

[TX013 昼夜与东升联合可达](TX013/README.md) · [逐格见证](TX013/joint.csv) · [同相位反例](TX013/actual.json)。

[TX012 安命读址与格内可达](TX012/README.md) · [288 格](TX012/cells.csv) · [窗口对照](TX012/window_controls.json)。

既有 [TX011 作用是否一起停](TX011/README.md) · [证据](TX011/sources.json) · [实跑](TX011/actual.json) · [旧 TX012 提议（已撤下）](../../凭证/三线交叉_TX011转012_20261213_codex.md)。

既有 [TX010 同问妻星](TX010/README.md) · [证据](TX010/sources.json) · [实跑](TX010/actual.json) · [TX011 定向作用](../../凭证/三线交叉_TX010转011_20261213_codex.md)。

本线比较同一个问题在不同术式中如何得到答案。若一项校勘无论读成哪一种都不改变比较，保留为旁证，不自动接替主问题。TX009「解空与救援」仅为类比，第二支和卷七异文暂存。

既有 [TX009 时落空亡与相穿](TX009/README.md) · [两册十三窗](TX009/sources.json) · [实跑](TX009/actual.json) · [TX010 接续](../../凭证/三线交叉_TX009转010_20261213_codex.md)。原拟查第二支。

既有 [TX008 火绝、分野与旬空](TX008/README.md) · [三册十窗](TX008/sources.json) · [实跑](TX008/actual.json) · [补查](TX008/旬空实跑.json) · [TX009 入口](../../凭证/三线交叉_TX008转009_20261213_codex.md)。固定 GZ1257、[IR138 代码和输出](https://github.com/dsle01250-max/bazi/blob/01765121029bb38b2c2ab42c6f64bf143871c2a1/研究整理/独立重建/IR138.json)、TX007；SJ 未提供同题输出。

既有 [TX007 琴堂与子平「同看」的范围](TX007/README.md) · [两版八窗登记](TX007/sources.json) · [实际输出](TX007/actual.json) · [TX008 巳午分组的判别条件](../../凭证/三线交叉_TX007转008_20261213_codex.md)。

既有 [TX005 同寄宫与相邻日重出](TX005/README.md) · [证据](TX005/sources.json) · [实际输出](TX005/actual.json) · [TX006 接续](../../凭证/三线交叉_TX005转006_20261213_codex.md)。

既有 [TX004 五卯核影和同寄异传](TX004/README.md) · [证据](TX004/sources.json) · [实际输出](TX004/actual.json) · [TX005 接续](../../凭证/三线交叉_TX004转005_20261213_codex.md)。

首轮 [TX001–003 研究记录](TX001-003.md) · [来源、问题及未决项](sources.json) · [实际输出](actual.json) · [旧接续](../../凭证/三线交叉_TX001至003_20261212_codex.md)。

这个入口只回答：把一个研究分支的结果拿去解释另一条线的原文，哪一步成立，哪一步会失效？不替三条来源线调度，不合并它们的 Git 历史，也不将分支数换算成独立证人数。

## 三个入口

- [GZ 原生算法与证据](https://github.com/dsle01250-max/bazi/blob/chatgpt/astrology-lineage/研究整理/ACTIVE_RESEARCH_STATE_chatgpt.md)：按来源版本引用。既有 TX 使用的 [GZ1257 快照](https://github.com/dsle01250-max/bazi/blob/e8e8d74e2e7623cb2c1af9279f73b6c9538f9300/凭证/项目长期记忆与执行总入口_chatgpt.md)不随新进度漂移。GZ1256 是 P.4071 的直接输入。
- [IR 独立重建与反证](https://github.com/dsle01250-max/bazi/blob/852a85e734e4eb8b3baa20cf45f1b387adf28cec/研究整理/独立重建/01_独立推理方法.md)：竞争预测、必要变量、输出碰撞和留出。TX001–005 固定 IR104；TX007 另锁 [IR125](https://github.com/dsle01250-max/bazi/blob/262175ee1680c6bc8712ce41b6b77c47be2a5cb7/研究整理/独立重建/IR125_四柱支辰选星与宫度主用.md)，沿用 IR124 对象区分。先看 [IR088 勘误](https://github.com/dsle01250-max/bazi/blob/852a85e734e4eb8b3baa20cf45f1b387adf28cec/研究整理/独立重建/IR088_来源与执行记录勘误.md)、[IR091 的限定](https://github.com/dsle01250-max/bazi/blob/852a85e734e4eb8b3baa20cf45f1b387adf28cec/研究整理/独立重建/IR091_返吟驿马与输入换路.md)和后续修正；不同数字表复用同一见证不重复计数。
- [SJ 十卷影本](../../书籍/景祐六壬神定经/十卷影本_codex/README.md)：核文、卷页、图式和题类；固定 SJ-V04-P。未提供同题原文时，允许缺席。这里的文献支线快照停在 GZ904，不是 GZ 最新进度；十卷本下篇仍是〈羅網〉。

## 研究怎样接续

1. 先核工作树、分支和远端 HEAD。核对未整合增量后，运行 `python -B -X utf8 工具/research_handoff_codex.py`，读[活动摘要](ACTIVE_RESEARCH_STATE_codex.md)全文及所需资产。检查器默认读取当前提交，不读编辑中的文件。摘要缺失或损坏时停止，不用旧 GZ 或最大 TX 号代替。迁移前 TX 快照只查当时的索引。外支文献按固定提交、页码或结果字段另核，不把多份转录算成独立证据。
2. 先对齐题目、角色、方向和取址。时间问题再对齐历本、地点、日界、历元与初态，分开民日、节气、月相、连续日数和符号周期。比较同刻时声明时标；对不齐时只做条件比较。
3. 按冻结规则读旧输出，只计算交叉后才出现的差异。保留不分胜负的样本、反例、疑字和无共同输入；禁止用目标修订原文、倒推参数后称留出。分开写原文、结构判断、现代实现及未核问题。不判具体人的命运，也不从数学相同推出传播。
4. 把有独立价值的原证、版本、输入、程序、结果、反例、勘误和未运行项保存到对应专题，保留可复核历史。原位重写同一份摘要，不追加聊天全文。保留仍有效的结论、限制与撤回记录，明确唯一下一步。关键资产节用反引号标本仓路径；外支固定版本链接另列。摘要不是唯一证据。根状态只导航，看板登记分工，日志追加 `[Codex]` 署名。无实质增量不建新号、凭证或空提交。
5. 每个有实质进展的对话至少一次 GitHub 检查点，长对话按独立可恢复批次及时提交，中断或切换前核对剩余增量。只暂存本批文件，执行 `git diff --cached --check` 和 `python -B -X utf8 工具/research_handoff_codex.py --staged`。后者只看暂存树，拒绝新增 `凭证/三线交叉_TX*.md`，也拒绝 TX 研究目录或三线交叉实验有改动却没同步暂存摘要。核对清单后将成果与摘要原子提交，提交树须与已验暂存树一致。按变更运行相关测试、预检和必要的全仓验收。只正常推送本分支，回读远端提交、摘要和资产哈希。提交成功不代表研究或远端 CI 通过。

摘要格式沿用[上游滚动协议](https://github.com/dsle01250-max/bazi/blob/5907750c47102aa8f2287b01584d36433a3456dd/凭证/项目存储治理与无损接续协议_20261213_chatgpt.md)，文件和调度独立。本分支不写其他线的状态，不以换对话为由重发凭证。不改共享工作流或触发文件。旧摘要由 Git 历史恢复，旧凭证不删除。

## 从干净仓库复核

在有下列三条完整历史的本地仓库根目录运行，Python 3.10+，无第三方依赖。若单分支克隆缺少对象，用 Git 取回来源分支历史，不必切分支，也不必下载 PDF。浅克隆还须补齐本次固定提交的历史。

```sh
git fetch --no-tags origin refs/heads/chatgpt/astrology-lineage refs/heads/chatgpt/independent-reconstruction refs/heads/codex/shendingjing-intake
python -B -X utf8 实验/三线交叉复核_codex.py --check
python -B -X utf8 实验/test_三线交叉_codex.py -v
python -B -X utf8 实验/三线交叉_TX004_codex.py --check
python -B -X utf8 实验/test_三线交叉_TX004_codex.py -v
python -B -X utf8 实验/三线交叉_TX005_codex.py --check
python -B -X utf8 实验/test_三线交叉_TX005_codex.py -v
python -B -X utf8 实验/三线交叉_TX007_codex.py --check
python -B -X utf8 实验/test_三线交叉_TX007_codex.py -v
python -B -X utf8 实验/三线交叉_TX008_codex.py --check
python -B -X utf8 实验/test_三线交叉_TX008_codex.py -v
python -B -X utf8 实验/三线交叉_TX008旬空_codex.py --check
python -B -X utf8 实验/三线交叉_TX009_codex.py --check
python -B -X utf8 实验/test_三线交叉_TX009_codex.py -v
python -B -X utf8 实验/三线交叉_TX010_codex.py --check
python -B -X utf8 实验/test_三线交叉_TX010_codex.py -v
python -B -X utf8 实验/三线交叉_TX011_codex.py --check
python -B -X utf8 实验/test_三线交叉_TX011_codex.py -v
```

TX011 须 TX010 的 014128cc9、GZ1257、IR138、SJ-V04-P 历史。加 `--pdf 路径` 另验《星命溯源》卷四至五整件；不传只核本地摘图与清单。数字化转录和人工释读不能替代原版鉴定。

TX010 须 TX009 的 412c04932、GZ1257、IR138、SJ-V04-P 历史。只消费固定资料；手卷资料来自旧核录与论文转录，不是新排古星历。

TX009 须 TX008 的 0719df983 和 GZ1257。加 `--pdfs A路径 B路径` 核本轮 A 卷八、B NCL 06589 两册（与上轮 A/B 代号无关）。不传时只核摘图、清单、固定对象与结果。

TX008 另须 2fb307f7a、017651210 两个历史提交和 GZ1257。主程序可加 `--pdfs A路径 B路径 S路径` 核三册全件；不传不判整册。补查单独复跑，不并成盲测。

TX007 还须 TX005 的 ba1f55451、GZ1257、IR125、SJ-V04-P 的 Git 对象。传 `--pdf-dir 目录` 可核两个 PDF（按清单 A 为 nlc0.pdf，B 为 nlc1.pdf），未传只核仓内摘图及登记。原页读数为人工校录。

TX004、TX005 的 `--pdf` 可另传哈佛本第十二册路径核整册哈希；未传只验仓内窗口和登记。须有本分支首轮历史 834dc68f5 及 TX004 历史 2686690d6。

检查按 sources.json 的完整提交号读取 Git 对象，不跟随分支尖端，不执行外支程序。去掉 --check 可输出新进程的复核结果；--check 逐字段对已存结果，含来源 blob 和清单摘要。缺对象、错列、重复地址和过早取整应阻断，不能回退到旧摘要。此程序复核存量资产之间的关系，不替代原典核影和全仓验收。
