# 命理研究

项目以原典、历法和可复算的算法模块对照中国术数及其他占星传统。从输入、运算和输出研究功能，将工程复原、史料归属和预测验证分开登记。

## 选对分支

- [主干 `master`](https://github.com/dsle01250-max/bazi/tree/master) 保存已整合的经典蒸馏与 Bazi Core。可从[项目总览](凭证/00_项目总览_主线证据与缺口.md)进入。
- [ChatGPT 研究分支](https://github.com/dsle01250-max/bazi/tree/chatgpt/astrology-lineage) 保存独立的历法与排盘模块研究。[提交历史](https://github.com/dsle01250-max/bazi/commits/chatgpt/astrology-lineage/)是网页版接续入口。
- [Claude 工作分支](https://github.com/dsle01250-max/bazi/tree/claude-a/work) 保存独立校勘与复核。[Codex 工作分支](https://github.com/dsle01250-max/bazi/tree/codex/work) 保存早期独立工件。[PR](https://github.com/dsle01250-max/bazi/pulls)承载待复核修改。
- [默认分支 `main`](https://github.com/dsle01250-max/bazi/tree/main) 保存独立同步和历法补证。看 GitHub 首页时，先确认当前分支。

## 接续 ChatGPT 的 GZ 研究

在研究分支的提交页打开最近一轮的 `状态与日志增量`，再读同一轮 `凭证/` 下的接续稿。证据位于 `原始证据/`，分析位于 `研究整理/` 或 `备忘/`，独立程序和结果位于 `实验/`。最新一轮如果只提交了部分文件，等状态增量和接续稿齐备后再接下一轮。根 `状态.md` 和 `research-log.md` 可追溯早期记录。

本地在研究分支运行下列命令。解析器读取指定 Git 快照，检查最新 GZ 一轮的状态、接续凭证、证据和研究稿。

```powershell
python -X utf8 工具/research_handoff_codex.py
python -X utf8 工具/research_handoff_codex.py origin/chatgpt/astrology-lineage
python -X utf8 工具/preflight_mingli.py --memo "研究整理/<本轮研究稿>.md"
```

天文跨实现检查需要 `ephem`、`skyfield` 和本地 JPL 星历核。可以用 `--ephemeris <本地路径>` 指定已有文件。预检退出码 0 表示全过，1 表示有红灯，2 表示有未测项或参数错误，原因以日志为准。

## 长期强制参考系规范（2026-12-02 用户确认）

后续 GZ/P 及跨文明历法研究先读[全球历法与天文算法逆向研究方法规范 §14](凭证/全球历法与天文算法逆向研究方法规范.md)和[参考系、参考点及校正拆解长期记忆凭证](凭证/研究方法长期记忆_参考系参考点与校正拆解_20261202_chatgpt.md)。每轮分别登记15个参考系字段、校正台账及证据状态；不混同物理周期、零点、坐标、分箱与输出语义。旧结论保留并逐项审计，不以拟合代替历史证据。

## 长期全体系转换接口审计（GZ507）

后续同时读取[规范 §15](凭证/全球历法与天文算法逆向研究方法规范.md)、[转换接口长期记忆凭证](凭证/研究方法长期记忆_全体系转换接口审计_20261202_chatgpt.md)、[106项首版审计矩阵](问题树/GZ507_全体系转换接口审计矩阵_chatgpt.csv)及[22项微任务交叉索引](问题树/GZ507_P219微任务转换接口交叉索引_chatgpt.csv)。初筛与实测分账；新接口持续登记，原生算法、转换器和历史传播证据分离。

## 永久原子化拆解、前置依赖及完整目标验收（GZ508）

后续同时读取[规范 §16](凭证/全球历法与天文算法逆向研究方法规范.md)、[原子化长期记忆](凭证/研究方法长期记忆_原子化前置依赖与项目目标验收_20261202_chatgpt.md)、[完整项目目标逐步验收](凭证/GZ508_完整项目目标分层与逐步验收路线_chatgpt.md)、[290原子候选](问题树/GZ508_106父节点原子候选拆解_v1_chatgpt.csv)和[详细依赖试点](问题树/GZ508_仪天主线及命宫藏干依赖图_chatgpt.csv)。逐项核理解、来源、真实前置、实算和上层复装；候选、代理与严格通过分账。依赖图未闭的节点持续细拆，优先现主线，未闭不冒充完成。
