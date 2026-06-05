#!/usr/bin/env bash
# corpus-ingest 示例调用合集
set -euo pipefail
cd "$(dirname "$0")/.."

# 0) 校验配置与依赖
python main.py validate --config config.yaml

# 1) 单文件入库（CLI）
python main.py run --config config.yaml \
  --input "C:/Users/lida/Desktop/桌面-root/命理/吕氏春秋.epub" \
  --name "吕氏春秋"

# 2) GBK 纯文本 + 强制类型 + OCR 提醒
python main.py run --config config.yaml \
  --input "C:/Users/lida/Desktop/白虎通义.txt" \
  --name "白虎通义" --type plain_text

# 3) 批量：从 stdin 传 JSON jobs（OpenClaw / 程序化调用），结果回 stdout
echo '{
  "jobs": [
    {"source": "C:/books/星学大成.epub", "name": "星学大成"},
    {"source": "C:/books/某PDF.pdf", "name": "某PDF", "type": "pdf"}
  ]
}' | python main.py run --config config.yaml --json-input - --json-output -

# 4) 扫描目录批量入库（config.input.scan_dirs 配好后），cron 友好且幂等
python main.py run --config config.yaml --json-output - > last_report.json

# 5) 查看已入库记录
python main.py list --config config.yaml

# 6) 强制重做某文件
python main.py run --config config.yaml --input "C:/books/星学大成.epub" --name "星学大成" --force
