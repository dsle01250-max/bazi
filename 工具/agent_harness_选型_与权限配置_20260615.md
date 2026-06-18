# Agent harness 选型 + 权限配置（基础设施 note，2026-06-15）

> ⚠ 这是**基础设施**记录（怎么跑 agent / 怎么约束权限），**不是命理研究内容**。
> 刻意**不写进** `状态.md` / `research-log.md` / `凭证/`，以免污染研究主线的"单一你在这里"。
> 跨会话主记录在 Claude 记忆 `agent-harness-selection.md`（每次开工自动加载）。本份是仓库内的全文备份。

## 一、问题
评估「部署 **Hermes Agent** 还是 **OpenClaw**」哪个适合，以及怎么约束二者权限。

## 二、结论：两者现在都可用、都可约束，选型未最终拍板，按口味定

### OpenClaw
- 形态：无人值守批处理执行器（与 Codex/cron 并列）。`pdf-epub-repair` skill 自带 `examples/openclaw.job.json`，**已接好**。
- 约束：job spec 钉死 `command` + `artifacts` 白名单；架构自带 **workspace fencing** 隔离。
- 适用：**确定性 CLI 批处理**（转书、`工具/七政四余复原引擎/qizheng_engine.py` 跑历元算盘）。
- 不适用：需要人逐条判级的命理对照分析（人在环里的活，见研究纪律）。

### Hermes Agent（Nous Research）
- 平台：v0.15.2（2026-06-02）起有**原生 Windows 10/11 .exe**（Electron+React+Python，跑同一 agent core）。
  注意：① 安装包未代码签名，首启被 SmartScreen 拦（More info → Run anyway）；② GUI 内嵌终端面板因 Windows 无 POSIX PTY 不原生，但 agent 经后端执行命令不受影响。
- 卖点：单个**自我改进** agent + **原生持久跨会话记忆**（直击会话死、要手写接续凭证的历史痛点）。
- 约束手段（`~/.hermes/config.yaml`，全部坐实自官方文档）：
  - `agent.enabled_toolsets` / `agent.disabled_toolsets` —— 工具白名单（给 enabled 就只放这些）；另有 `command_allowlist`、`plugins.enabled`。
  - `skills.write_approval: true` + `memory.write_approval: true` —— **把"自我改进/自动造 skill/写记忆"关进人工审核**。这条直接解决"自我改进把错配（如已撤回的 化曜=firdaria）复利式固化进记忆"的顾虑。
  - `approvals.mode: manual`（默认，危险命令先问）+ 不可绕过硬黑名单。
  - `terminal.backend: docker`（`--cap-drop ALL`/`no-new-privileges`/CPU·内存·进程上限）+ `terminal.cwd` 锁工作目录。
  - `security.website_blocklist` + 默认 SSRF 防护；`env_passthrough` 凭证白名单。
  - **短板**：文档无"按字节拦超大写入"现成开关 → 靠下面 Claude Code 的 hook 补。
- 倾向：只装一个且看重跨会话不丢记忆 → **Hermes 现在站得住**，前提用 `*_write_approval` 关住自我改进；纯批处理副线 → OpenClaw 更简单。两者安全性基本打平。

## 三、已落地的两份权限配置（OpenClaw / Claude Code 侧，均实测）

1. **超大写入闸门** `C:\Users\lida\.claude\hooks\guard-large-write.ps1`
   - 全局 PreToolUse hook。拦 Write/Edit/MultiEdit/NotebookEdit 单次 >60000 字符（env `HERMES_MAX_WRITE_CHARS` 可调），退出码 2 阻断并提示分块。
   - 治"畸形超大调用 → max_tokens 截断 → 畸形 JSON → 死循环"老毛病（命理研究1/2/4 转录死因）。
   - 诚实边界：兜底而已；生成途中就被截断的调用在 hook 看到前已失败，那种仍靠小步纪律。
   - 实测：BIG(7万字符)=exit 2 + 提示；SMALL(500)=exit 0；BASH=exit 0。

2. **项目级权限** `C:\claude\研究_完整仓库\研究\.claude\settings.json`
   - `permissions.deny`：出网（WebFetch / WebSearch / curl / wget / iwr / irm）——契合"对照本地源典、防编造"。
   - `permissions.ask`：rm / Remove-Item / git push。
   - `hooks.PreToolUse`：注册上面的 guard-large-write，matcher = `Write|Edit|MultiEdit|NotebookEdit`。
   - **仅本研究项目生效**，不碰别处 Claude Code；首次启动会要求确认信任 hook（安全机制，正常）。要查网就把对应项移出 `deny`。

## 四、来源
Hermes 官方文档（hermes-agent.nousresearch.com/docs：security / configuration / tools）、MarkTechPost v0.15.2 发布报道、Composio/Kanaries/MindStudio 的 Hermes-vs-OpenClaw 对比。OpenClaw 信息来自本机 `pdf-epub-repair` skill 的 SKILL.md 与 openclaw.job.json。
