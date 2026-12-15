# Git仓库唯一Blob与历史增长审计（2026-12-15）

## 1. 范围、快照与方法

- 仓库：`dsle01250-max/bazi`
- 仅审计分支：`chatgpt/astrology-lineage`
- 完整历史审计快照：`1925fe4041ea4b665ca569b7e7158b1408bfb987`；消费者审计复核快照：`3c3125eb527fb4b2e2f5eeccec26b82e9d333dc1`；结果记录提交：`f31dedcad0e17c7f48e68e4d12ed95ad2dccda5e`。
- Actions：完整审计run `49501331245` **success**；最新消费者/回归/接续复核run `49502691388` **success**。两次均无Artifacts；完整历史对象指标以`1925fe`快照为准，当前HEAD只增加维护脚本/测试/工作流文件。
- 审计程序：`工具/维护/audit_git_history_growth.py`；既有精确重复/引用闭包审计：`工具/维护/audit_research_redundancy.py`。
- 方法：runner只fetch指定commit及其完整祖先，不fetch其他分支；Git对象层枚举所有可达对象、读取对象类型/未压缩大小；对当前HEAD tree逐Blob分组；沿first-parent重建逐提交tree字节增减，并以当前tree总字节交叉校验。
- 本轮没有下载或删除Git历史、没有删除研究文件、没有删除Actions artifacts、没有执行历史重写；没有触发全量研究验收workflow。

## 2. 当前工作树与单体文件风险

| 指标 | 实测 |
|---|---:|
| 当前tree文件路径 | 15,763 |
| 当前唯一Blob | 15,709 |
| 同Blob重复组 | 49组 |
| 重复路径额外数 | 54 |
| 当前路径展开字节 | 289.39 MiB |
| 当前唯一Blob字节 | 289.25 MiB |
| 当前二进制Blob | 34 |
| 最大单文件 | 11.20 MiB |
| 大于等于5 MiB | 7个，合计55.53 MiB |
| 大于等于10 MiB | 1个 |
| 大于等于25/50/100 MiB | 0个 |

当前最大文件为《回回暦法による食計算法と星表について_225.pdf》（11.20 MiB），其次为《星平会海》下册影印（9.94 MiB）和上册影印（9.16 MiB）。没有接近GitHub普通Git对象100 MiB硬限制的文件，也没有超过25 MiB的单体Blob。

49组同Blob路径已完全闭合：备忘33组/71路径、开元占经15组/30路径、跨目录1组/2路径；共54条额外路径。路径展开量与唯一Blob量仅相差约0.14 MiB。**这些重复路径不是仓库物理存储增长的主要来源**；删除或Stub化它们不会释放对应原Blob，反而可能增加Stub对象。

## 3. 当前分支完整历史对象量

| 指标 | 实测 |
|---|---:|
| 可达Git对象总数 | 55,524 |
| 可达Blob对象数 | 25,609 |
| 所有对象未压缩逻辑大小 | 4,778.40 MiB（约4.67 GiB） |
| 所有唯一Blob未压缩逻辑大小 | 3,703.40 MiB（约3.62 GiB） |
| 当前HEAD不再引用的历史Blob | 9,903个 |
| 上述历史Blob未压缩逻辑大小 | 3,414.17 MiB（约3.33 GiB） |
| first-parent提交链 | 8,262个提交 |
| first-parent tree重建 | **PASS** |
| runner完整fetch后Git pack | 1个pack，239,314 KiB（约233.70 MiB） |

这里必须区分**未压缩对象逻辑大小**和**实际pack大小**：3.33 GiB历史Blob不是当前GitHub磁盘占用的直接读数。完整fetch后，选定分支祖先对象在runner本地被打包为约233.70 MiB；GitHub仓库API的`size=376251 KB`约367.43 MiB，是仓库级元数据，覆盖13个分支引用，不能当作本分支独占容量。二者口径不同，不应相减推导其他分支容量。

first-parent增量归因得到23,417个Blob、3,101.61 MiB；另有2,192个Blob、601.79 MiB未归入first-parent差分，属于可达历史中未由该线性视图归因的对象（例如侧父历史）。first-parent tree字节重建与HEAD实际tree一致，因此提交树增长曲线的路径字节核算通过；不能把所有历史对象都简单归因给first-parent某一次提交。

## 4. 历史增长的主要来源：高频改写的大型治理文档

按`git rev-list --objects`为历史Blob提供的路径提示聚合，前五类高频变更文档合计约3,193.13 MiB未压缩逻辑大小，占3,414.17 MiB历史-only Blob字节的约93.5%。这属于**对象路径提示归类**，适合定位高 churn 文件；一个Blob若曾被多个路径复用，Git对象枚举只给出一个提示路径，故不把它冒充为完整的逐路径历史归属证明。

| 路径提示 | 历史Blob数 | 未压缩逻辑大小 |
|---|---:|---:|
| `research-log.md` | 1,851 | 1,133.49 MiB |
| `状态.md` | 1,647 | 931.67 MiB |
| `凭证/研究资产迁移接续_chatgpt.md` | 841 | 530.33 MiB |
| `协作看板_多智能体.md` | 1,118 | 449.38 MiB |
| `AGENTS.md` | 405 | 148.27 MiB |
| **前五项合计** | **5,862** | **3,193.13 MiB** |

其他值得关注的高 churn 路径：

- `研究整理/历史冗余路径归并索引_chatgpt.json`：96个历史Blob提示，118.21 MiB。
- `研究整理/GitHub_Actions存储与计算使用审计_20261213_chatgpt.md`：117个，10.11 MiB。
- `工具/研究资产_chatgpt/migration_status.json`：418个，9.11 MiB。
- `研究整理/ACTIVE_RESEARCH_STATE_chatgpt.md`：129个，合计仅2.52 MiB。

**关键判断：滚动活动摘要机制的历史成本很低。** ACTIVE摘要虽然有129个历史版本，但其Blob合计只有2.52 MiB；真正放大历史对象的是数个长期保持在约1 MiB级、又反复整体改写的长文档。下一轮应优先治理这些文档的更新边界，而不是再继续清理已确认只在当前tree重复路径上的49组Blob。

## 5. 提交增长节点：树扩张不等于新对象增长

first-parent差分中新增唯一Blob字节较大的提交包括：

| 提交 | 日期（UTC） | 新增唯一Blob逻辑大小 | 变更路径 | 说明 |
|---|---|---:|---:|---|
| `41243595824d` | 2026-06-05 | 31.24 MiB | 4,327 | 多智能体协作框架基线及书籍/资料初始导入 |
| `cdfb1946af98` | 2026-12-14 | 6.65 MiB | 23 | 旧接续凭证映射与活动链接修复 |
| `1c9f4e128d38` | 2026-06-18 | 6.64 MiB | 137 | Claude-A阶段性研究成果整合 |
| `beb7f0a968e6` | 2026-11-25 | 5.62 MiB | 9 | P467水星算子实验、原始证据及输出 |
| `6bb075158c18` | 2026-11-25 | 4.70 MiB | 10 | P456太阳配余实验及实际输出 |

最大单次first-parent tree净扩张是合并提交`a70d0b99268f`：约90.56 MiB、587条路径，信息为Claude与Codex研究整合。**这不是90.56 MiB的新Blob增长**：合并父历史已包含相关对象，不能把merge tree差额误报为该提交新占用的对象字节。另一合并提交`cb6aa0e6336c`也应按同一原则区分tree扩张与对象首次引入。

研究实验输出和原始文献资料是永久资产，不因其在历史增长表中靠前就列为删除候选。

## 6. 与此前重复路径审计的合并验收

同一Actions run还重跑既有只读审计，结果：

- 完整审计快照`1925fe`：15,762条Blob路径、15,708个唯一Blob、34个二进制Blob；当前HEAD`3c3125`的树为15,763条路径、15,709个唯一Blob。
- 语义接续凭证候选161项：159项无唯一规范状态、1项凭证行子集、1项需语义复核；这些分类是机械分流结果，不构成删除授权。
- 49组全局同Blob闭合：备忘33组、开元占经15组、跨目录1组；105条别名治理路径全部有引用，覆盖104个唯一引用路径。
- `KCI_INTAKE_SMOKE_TEST`成功：10个文件、410个单元，4项生成输出与提交Blob逐字节一致。
- `KAIYUAN_ALIAS_DEDUP_TEST`成功：15组映射方向正确，4个读取器编译通过。
- Actions run没有上传artifact（artifact数0）。没有改动原始论文正文、开元占经章节正文或49组重复路径。

## 7. 结论与下一步

### 已完成

1. 建立只读完整历史审计脚本，并把目标workflow改为仅fetch本分支指定commit及其祖先；不拉取其他分支。
2. 当前tree大文件审计、历史Blob量、pack大小、历史-only Blob及first-parent tree增长重建均已实跑。
3. 确认没有逼近GitHub单文件硬限制的当前大Blob；当前仓库API size约367.43 MiB，低于项目治理协议采用的1 GiB理想参考线。
4. 定位真正的历史增长热点是大型治理文档的高频整体改写，而不是49组当前tree同Blob路径。

### 未执行、也不应自动执行

- 没有删除任何历史commit/blob；当前tree删除不能回收仍被历史引用的对象。
- 没有执行`git filter-repo`、历史压缩、强推或分支重写。此类操作仍需完整bare mirror、外置备份、恢复演练和用户单独明确授权。
- 没有删除旧Actions artifacts；本轮run本身也没有生成artifact。
- 没有改写`research-log.md`、`状态.md`、迁移接续文档、协作看板或`AGENTS.md`。

### 下一步唯一动作

先处理共享入口`AGENTS.md`的现有CI门槛冲突：当前文件为26,749 bytes，而`full_repo_acceptance.mjs`要求严格小于24,000 bytes，超出2,749 bytes。本轮没有触发完整`research-assets-acceptance.yml`，因此该门禁尚未实跑。下一步先提出**不改变规则语义的保义压缩diff**并取得授权，再运行完整acceptance；通过后才评估其他高 churn 文件的兼容性归档。未经授权不修改共享AGENTS/CLAUDE合同，不移动、不Stub、不删除五个根路径文件。


## 8. 高 churn 文档的消费者闭包（2026-12-15）

完整历史审计run `49501331245`包含消费者闭包扫描；最新消费者-only复核run `49502691388`再次执行回归测试、消费者扫描和`research_handoff_codex.py`。均为success。消费者扫描已正确处理UTF-8路径，并把测试夹具与生产代码分开；审计器自身引用已排除。

| 目标文件 | 外部引用文件数 | 已确认的直接消费者/约束 |
|---|---:|---|
| `research-log.md` | 85 | `工具/setup_repo.sh`负责根文件初始化；`工具/preflight_mingli.py`的legacy P7路径读取日志尾部；`AGENTS.md`与`CLAUDE.md`规定读取/追加约定 |
| `状态.md` | 164 | `工具/preflight_mingli.py`的legacy P7路径；`工具/七政四余复原引擎/key_form_probe.py`检查行尾格式；`实验/GZ596_司令72候与坐标变换不变量_chatgpt.mjs`把它作为实验输入；`工具/test_research_handoff_codex.py`只在测试夹具中使用；两份agent合同要求读取/更新 |
| `凭证/研究资产迁移接续_chatgpt.md` | 75 | 没有确认到生产代码直接读取；由`AGENTS.md`作为跨会话迁移接续材料要求读取 |
| `协作看板_多智能体.md` | 37 | 没有确认到生产代码直接读取；一个研究脚本仅在注释中提及；`AGENTS.md`与`CLAUDE.md`要求开工前读取 |
| `AGENTS.md` | 58 | `工具/研究资产_chatgpt/full_repo_acceptance.mjs`直接读取并执行大小/内容断言；`CLAUDE.md`把它作为共享指令入口 |

### 动态读取候选复核

- 共筛出10个共享工具候选。确认的直接根文档依赖已列在上表；其他候选主要是全文检索、全树清点、滚动接续/legacy资产枚举和重复路径审计，不等于把五份根文档作为语义输入。
- `preflight_mingli.py`在rolling-capsule模式下由`research_handoff_codex.py`提前返回，不再走旧P7日志/状态读取；但legacy模式仍保留该读取路径，其他智能体合同也仍依赖根文件。
- `setup_repo.sh`只负责确保`research-log.md`存在；`key_form_probe.py`对`状态.md`有行尾格式检查；GZ596实验脚本确实把`状态.md`作为输入，不能在未迁移该实验输入前缩短或替换它。
- `full_repo_acceptance.mjs`对`AGENTS.md`执行`Buffer.byteLength(AGENTS.md) < 24000`断言。当前`AGENTS.md`实际大小为**26,749 bytes**，比门槛多2,749 bytes；完整acceptance workflow本轮未触发。这是一个已存在的CI门槛不一致，不是推测。

### 接续校验

- `research_handoff_codex.py`以`rolling_capsule`模式成功；15个关键资产路径全部存在并回读到Blob SHA与SHA-256，缺失资产为0。
- ACTIVE中的必需章节齐全，唯一下一步动作非空；当前接续入口仍为`研究整理/ACTIVE_RESEARCH_STATE_chatgpt.md`。
- 消费者扫描回归测试通过：UTF-8路径分类正确、动态读取候选过滤正确、审计器与测试夹具不会被当作生产消费者。

### 消费者审计结论

五份文档不能直接移动或Stub化。尤其`状态.md`仍被GZ596实验当作输入，`AGENTS.md`被CI直接读取，`research-log.md`仍服务legacy P7与其他智能体合同。迁移接续与协作看板虽然缺少生产代码硬读者，仍是共享agent合同要求的入口。安全路线是保留五个根路径，先修复AGENTS的24,000-byte门禁，再对可归档部分设计保留原路径的兼容方案；所有共享合同变更需先审查并获授权。

---

*本报告只记录仓库治理实测，不新增GZ研究节点。研究主线保持GZ1266；活动接续继续以`研究整理/ACTIVE_RESEARCH_STATE_chatgpt.md`为唯一入口。*
