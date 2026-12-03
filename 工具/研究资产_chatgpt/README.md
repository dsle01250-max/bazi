# 可复用研究资产入口 v1（ChatGPT研究分支）
## 当前门禁
ASSET_MIGRATION_ONLY；GZ583 HOLD。用户要求先消除重复计算，再恢复研究。当前基础设施及观天试点已建立，但旧成果的语义迁移/端到端组装尚未完成。不得直接从旧GZ582→583凭证开始新纪元历运算。
## 先查什么
- `migration_status.json` 当前任务与释放条件。
- `registry.json` 已实现的稳定算子、输入输出、参数版本及直接依赖。
- `semantic_index.json` GZ563–582的17类主题，标明复用、部分迁移、仅索引、阻断。
- `inventory/summary.json` 基线71931f60...全部12513条路径、18目录、Git blob；各目录分片、1086个轮次文件名键和近20轮精确路径索引。仅文件索引不等于已理解或已验收。
- `../../数据/研究资产_chatgpt/modern_phases_1093_1102_v1.csv` 冻结226行；SHA256 8f3f89cc387f7e82194e8426454828ae2d7b2e04664aa447d474eac03acfcf13。一次迁移重建，6位小数的日偏移和角度，3窗口外/25训练/198既见留出，不是新盲测。
- `cache_seed.json` 17个有完整结果、中间值、签名、哈希的实际V8记录；`migration_receipt.json` / `disk_receipt.json` 真实回归回执。
## 本地CLI（仓库根目录，Node 22+）
```powershell
node 工具/研究资产_chatgpt/cli.mjs gate
node 工具/研究资产_chatgpt/cli.mjs lookup 平交
node 工具/研究资产_chatgpt/cli.mjs search 观天
node 工具/研究资产_chatgpt/cli.mjs list
node 工具/研究资产_chatgpt/cli.mjs impact solarSign
node 工具/研究资产_chatgpt/cli.mjs run gt.node.compare.v1 raw
node 工具/研究资产_chatgpt/cli.mjs run gt.node.compare.v1 small
node 工具/研究资产_chatgpt/cli.mjs run gt.node.compare.v1 whole
node 工具/研究资产_chatgpt/cli.mjs run gt.zhengjiao.v1 small --full
node 工具/研究资产_chatgpt/test_assets.mjs
python -X utf8 工具/研究资产_chatgpt/verify_modern_dataset.py
```
gate退出2代表禁止新GZ研究，不是程序故障。lookup按主题找最近20轮精确路径；search通过当前HEAD Git文件树按文件名检索。默认run只能复用；未迁移或未缓存即BLOCKED。--full输出逐行结果；默认只输出摘要。Node运行无需现代星历包。现代验证脚本默认只核哈希。--independent-regression和test_assets.mjs --regression为显式回归选择，普通接续不应反复运行冷回归。
确有新增/迁移原因时，必须登记差异，并执行例如：
```powershell
node 工具/研究资产_chatgpt/cli.mjs run gt.true.phase.v1 raw --allow-new --reason "迁移既有GZ574结果" --publish
```
--publish仅写仓库runs/<signature>.json，不自动提交。核对结果后提交本研究分支；未来程序读取seed和runs，未提交local-cache仅供本地临时试验。不得修改历史seed，若需修订则登记新版本、新键。若缺缓存且没有授权目的，停，不用独立脚本绕开。
## 签名和失效
SHA256(规范序列化的稳定ID、实现版本和相关助手函数/表、相关参数、输入、前置签名、参考系、计算环境、独立数据哈希)。读取验证签名及结果哈希；局部参数变化由依赖传播至必要下游，旧版本仍保留。更换J：只重算节点相位/比较；太阳符号变：太阳朏朒/定相/交会消费者受影响、现代真值与太阴函数不变。改变代码或运行环境时按签名/版本隔离；当前试点限定固定j范围与37中气样本，不能把局部测试写成通用历法引擎完成。
## ChatGPT网页接续
先核实际远端HEAD，再查本目录三个索引、相关旧文档及算子注册。工具不能直接运行GitHub源码时，已固化结果可读取验证；不能假装调用本地CLI。必要本地运行使用已授权工作环境，不自动修改其他分支。每次新研究前先登记NEW/REUSE/REGRESSION/INVALIDATED/BLOCKED并明确新缺口。全局语义迁移未完成，继续优先M02→M05。已存在的七政复原、传承引擎、Bazi Core等先核对应输入合同，直接复用/适配，严禁重写平行引擎。历史证据E4/E5不升级，旧反例不丢。
