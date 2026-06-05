#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""corpus-ingest 统一 CLI 入口。

薄入口：仅把控制权交给 corpus_ingest.cli。所有逻辑在包内，便于测试与维护。

用法概览：
    python main.py run      --config config.yaml [--input FILE --name 书名] [--json-input -] [--json-output -] [--force]
    python main.py validate --config config.yaml
    python main.py list     --config config.yaml [--json-output -]

退出码见 manifest.yaml -> spec.invocation.exit_codes
"""
import sys
from pathlib import Path

# 允许从任意 cwd 运行：把本文件所在目录加入 sys.path
sys.path.insert(0, str(Path(__file__).resolve().parent))

from corpus_ingest.cli import main  # noqa: E402

if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
