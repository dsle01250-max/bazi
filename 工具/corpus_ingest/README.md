# corpus-ingest

把**异构文献**（真 epub / 被误名为 epub 的 markdown / GBK 或 UTF-8 纯文本 / 带文本层的 PDF）
批量转换为「**分章纯文本**」并入库到研究仓库；自动探测编码、按规则切分章节、生成 `_目录.md`、
可选插入 OCR 校订提醒。**支持断点续跑、结构化日志、标准化 JSON 输入输出**。

> 由《彝族天文学史》研究仓库的「文献入库 workflow」提炼而成，是 `book2txt.py` 的生产级升级。

---

## 1. 特性

| 要求 | 实现 |
|---|---|
| 脱离对话独立运行 | 纯 Python 包，零 session 依赖；整目录可拷走 |
| 统一 CLI 入口 | `main.py`（`run` / `validate` / `list`） |
| OpenClaw 调用 | `--json-input -`（stdin 读 jobs）+ `--json-output -`（stdout 出报告） |
| cron / scheduler | 幂等 + 文件锁；`run` 重复跑只处理新增/变更 |
| Codex 维护 | 模块化、类型注解、docstring、`tests/` 冒烟测试 |
| 输入输出标准化 | `schemas/input.schema.json` / `schemas/output.schema.json` |
| 配置独立 | `config.yaml`（改路径/规则不动代码） |
| manifest | `manifest.yaml`（自描述清单） |
| 日志与断点续跑 | `.ingest_state/logs/*.log` + `.ingest_state/ledger.jsonl` |
| 模块化 | `corpus_ingest/` 包 + `converters/` 注册表 |

---

## 2. 目录结构

```
corpus_ingest/
├── manifest.yaml              # skill 自描述（供 OpenClaw/调度发现）
├── config.yaml                # 运行配置（路径/切分/编码/日志）
├── main.py                    # 统一 CLI 入口（薄）
├── requirements.txt
├── README.md
├── schemas/
│   ├── input.schema.json      # 输入 JSON Schema
│   └── output.schema.json     # 输出 JSON Schema
├── corpus_ingest/             # 核心包
│   ├── __init__.py
│   ├── cli.py                 # argparse：run/validate/list
│   ├── config.py              # 配置加载与校验
│   ├── logging_setup.py       # 日志（stderr+文件，stdout 留给 JSON）
│   ├── detect.py              # 类型/编码探测
│   ├── splitter.py            # 章节切分 + 文本规整
│   ├── toc.py                 # _目录.md 生成
│   ├── state.py               # 账本(断点续跑) + 文件锁
│   ├── pipeline.py            # 编排：detect→convert→write→record
│   └── converters/            # 转换器（模块化注册表）
│       ├── __init__.py        # REGISTRY: kind→Converter
│       ├── base.py            # Converter 抽象基类
│       ├── epub.py            # 真 epub（ebooklib，可选依赖）
│       ├── markdown_text.py   # 伪 epub / md（按 # 切）
│       ├── plain_text.py      # 纯文本（编码探测+fallback 切）
│       └── pdf.py             # PDF 文本层（pdfminer，可选依赖）
├── tests/test_smoke.py        # 端到端冒烟（含 GBK + 断点续跑）
└── examples/run_examples.sh   # 示例命令
```

---

## 3. 安装

```bash
pip install -r requirements.txt
# 最小可用只需 PyYAML；epub/pdf/编码增强为可选依赖，缺失时对应类型优雅报错。
```

---

## 4. 配置（config.yaml 关键项）

```yaml
repo:
  root: "C:/claude/研究_完整仓库/研究"   # 入库目标仓库
  books_subdir: "书籍"                   # 每本书 → root/书籍/<书名>/
convert:
  prefix: "ch"
  encodings: ["utf-8-sig","utf-8","gb18030","big5"]   # 编码探测候选
  split:
    heading_regex: "^#\\s+(.+)$"   # 一级标题切分
    fallback: "whole"              # 无标题：whole | by_size
  pdf:
    mode: "heading"                # heading | page
    heading_regex: "^(卷[上下].*|第[一二三四五六七八九十百]+[卷章回篇].*)$"
input:
  scan_dirs: ["C:/Users/lida/Desktop/桌面-root/命理"]  # cron 扫描目录
state:
  force: false                     # true=忽略账本强制重做
```

---

## 5. 命令

```bash
python main.py validate --config config.yaml          # 校验配置+依赖体检
python main.py run      --config config.yaml [...]     # 入库
python main.py list     --config config.yaml           # 看已入库记录
```

`run` 的 job 来源（可叠加，按源路径去重）：
1. `--input FILE --name 书名`（单文件）
2. `--json-input -`（stdin JSON，OpenClaw 用）
3. `config.input.jobs`（固定任务）
4. `config.input.scan_dirs`（扫描目录，cron 用）

---

## 6. 输入 / 输出 schema

**输入**（`schemas/input.schema.json`）：
```json
{ "jobs": [
  { "source": "C:/books/某书.epub", "name": "某书", "prefix": "ch",
    "type": "auto", "ocr_note": false }
] }
```

**输出**（`schemas/output.schema.json`，run report）：
```json
{
  "run_id": "20260601-153000-ab12cd",
  "started_at": "2026-06-01T15:30:00",
  "finished_at": "2026-06-01T15:30:12",
  "exit_code": 0,
  "summary": { "total": 2, "done": 1, "skipped": 1, "failed": 0 },
  "jobs": [
    { "source": "...", "name": "某书", "status": "done", "kind": "epub",
      "encoding": null, "chapters": 29, "output_dir": ".../书籍/某书",
      "toc_path": ".../书籍/某书/_目录.md", "duration_s": 3.1, "error": null }
  ]
}
```

退出码：`0` 成功 / `1` 部分失败 / `2` 配置错误 / `3` 依赖错误。

---

## 7. 集成

**OpenClaw（程序化）**
```bash
echo '{"jobs":[{"source":"C:/books/星学大成.epub","name":"星学大成"}]}' \
  | python main.py run --config config.yaml --json-input - --json-output -
```
读 stdin 的 jobs，把 run report JSON 写 stdout，日志走 stderr（互不污染）。

**cron / scheduler**（每 30 分钟扫描入库，幂等安全）
```
*/30 * * * * cd /path/corpus_ingest && python main.py run --config config.yaml --json-output - >> cron.jsonl 2>> cron.err
```
文件锁 `.ingest_state/lock` 防并发；账本保证只处理新增/变更文件。

**Windows 计划任务**
```
程序: python
参数: main.py run --config config.yaml
起始于: <corpus_ingest 目录>
```

---

## 8. 断点续跑

- 账本 `.ingest_state/ledger.jsonl`：每源文件一条（sha256+mtime+size+status）。
- 重跑：`force=false` 且源文件指纹未变且上次 `done` → **skip**。
- 强制重做：`--force` 或源文件内容变化（hash 变）自动重做。

---

## 8.5 预设（本研究仓库专用 OCR/标注）

预设定义在 `manifest.yaml -> spec.presets`，命中后**自动在每章顶部插入标注头并开启 ocr_note**，
优先级高于 `config.convert.ocr_note`。内置三个：

| 预设 | 用途 | 注入的标注头 |
|---|---|---|
| `yi_research` | 彝族天文学史/阴阳五行八卦起源新说（扫描-OCR）| ⚠ 「彝」字常误识为 拓/舞/醚/珊/二/状/反/莱/葬/磊，引原文须人工校订 |
| `pre_qin_classics` | 洪范/管子/淮南子/春秋繁露/白虎通义/吕氏春秋等先秦汉一手原典 | 一手原典=最高引用优先级，须标版本/篇章 |
| `symbol_layer` | 七政四余/子平/紫微/六壬/择吉等符号层文献 | ⚠ 隔离区史料(CLAUDE.md §2 红线#6)，仅作查证地图 |

**两种启用方式**：

1. 显式指定：job 里 `"preset": "yi_research"`
   ```bash
   echo '{"jobs":[{"source":"X.epub","name":"X","preset":"yi_research"}]}' \
     | python main.py run --config config.yaml --json-input -
   ```
2. 自动路由：书名命中 `manifest.yaml -> spec.preset_routing_hint` 的关键词即自动套用。
   例如 `--name "彝族天文学史"` 会自动套 `yi_research`，无需显式指定。

实现：`corpus_ingest/presets.py`（从 manifest 加载）→ `pipeline.run_job` 解析路由。
新增/修改预设只改 `manifest.yaml`，不动代码。

---

## 9. 扩展新文件类型（给 Codex）

1. 在 `corpus_ingest/converters/` 新建 `mytype.py`，写 `class MyConverter(Converter)` 实现 `convert(src, ctx) -> List[(title, body)]`。
2. 在 `converters/__init__.py` 的 `REGISTRY` 注册 `"mytype": MyConverter`。
3. 若需自动探测，在 `detect.identify()` 增加判定分支。
4. 跑 `python tests/test_smoke.py` 确认未回归。

---

## 10. 测试

```bash
python tests/test_smoke.py        # 直接跑
# 或
python -m pytest tests/ -q
```
覆盖：markdown 切分、GBK 编码探测、`_目录.md` 生成、断点续跑 skip。
