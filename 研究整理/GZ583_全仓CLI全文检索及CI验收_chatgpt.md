# 全仓 CLI、全文检索及 CI 验收（准备阶段，未宣布通过）
2026-12-03｜基线 100b63f105cd670926fd566ecce010fcbe6d3b7f。用户要求真实全仓验收。连接器回读实际远端根树，.github不存在，原push CI运行0；当前本地Node22.16.0/Git2.47.3，直接git ls-remote无法解析github.com，不能伪称全仓checkout。新增真实checkout Node CLI审计入口 full_repo_acceptance.mjs 与仅研究分支push workflow；完整历史 checkout、真实git grep、全部固定HEAD路径和文本命中保存、全51 seed及依赖、档案校验、生命周期、只读回归及负控。CI artifacts保留90天；查询结果尚未人工语义审查，禁止开启GZ583新计算。CI接受范围为研究资产机制，不是全仓旧2178历算实验全重跑，不是LFS二进制内容全文识别，不升级E4/E5。真实CI运行状态须回读，不得以工作流写入当运行成功。main/master不动。

## 首轮真实 CI：失败，已定位
Run 47096325719，job 144218146715，提交 8e854e40862fdcf616e74afcab3138d6b85cc3a3。真实 fetch 成功（全历史），checkout Linux NAME_MAX 失败：历史备忘文件名超过255字节，CLI 未开始；无 artifact。保留原始文件名和 Git blob，不改其他协作者的历史文档。第二版使用完整 Git 对象 fetch、只排除不可物理创建的长名、将其原 blob 完整映射到 artifact 并核验哈希；全仓 git grep 固定 HEAD 不受工作树排除影响。完整原路径 checkout 与完整对象/可逆映射分开登记。已在本地独立真实 Git 长文件名反例验证 sparse checkout、git grep HEAD、blob 读取，第二轮远端结果尚待核验。
