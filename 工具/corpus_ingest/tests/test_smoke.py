# -*- coding: utf-8 -*-
"""冒烟测试：不依赖 epub/pdf，只验证文本管线端到端 + 断点续跑。

运行：python -m pytest tests/ -q   （或直接 python tests/test_smoke.py）
"""
import json
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from corpus_ingest.cli import main  # noqa: E402


def _write(p: Path, text: str, encoding="utf-8"):
    p.write_text(text, encoding=encoding)


def run_case():
    with tempfile.TemporaryDirectory() as d:
        d = Path(d)
        repo = d / "repo"
        repo.mkdir()
        # 准备一本 markdown 文本书
        book = d / "测试书.txt"
        _write(book, "# 第一章\n内容内容内容内容内容内容内容内容内容内容内容内容\n\n"
                     "# 第二章\n更多内容更多内容更多内容更多内容更多内容更多内容\n")
        # GBK 书
        gbk = d / "gbk书.txt"
        gbk.write_bytes("# 卷一\n这是一段中文内容用于测试编码探测功能正常工作\n".encode("gb18030"))

        cfg = d / "config.yaml"
        _write(cfg, f"""
version: 1
repo:
  root: "{repo.as_posix()}"
  books_subdir: "书籍"
input:
  jobs: []
  scan_dirs: []
  include_ext: [".txt"]
convert:
  prefix: "ch"
  encodings: ["utf-8-sig","utf-8","gb18030","big5"]
  split:
    heading_regex: "^#\\\\s+(.+)$"
    min_chapter_chars: 5
    fallback: "whole"
output:
  write_toc: true
  toc_name: "_目录.md"
state:
  ledger_path: ".ingest_state/ledger.jsonl"
logging:
  level: "INFO"
  dir: ".ingest_state/logs"
""")
        out = d / "report.json"
        # 第一次：应 done
        rc = main(["run", "--config", str(cfg), "--input", str(book),
                   "--name", "测试书", "--json-output", str(out)])
        rep = json.loads(out.read_text(encoding="utf-8"))
        assert rc == 0, rep
        assert rep["summary"]["done"] == 1, rep
        assert (repo / "书籍" / "测试书" / "ch001.txt").exists()
        assert (repo / "书籍" / "测试书" / "_目录.md").exists()

        # 第二次：断点续跑应 skip
        rc2 = main(["run", "--config", str(cfg), "--input", str(book),
                    "--name", "测试书", "--json-output", str(out)])
        rep2 = json.loads(out.read_text(encoding="utf-8"))
        assert rc2 == 0 and rep2["summary"]["skipped"] == 1, rep2

        # GBK 书：编码探测
        rc3 = main(["run", "--config", str(cfg), "--input", str(gbk),
                    "--name", "gbk书", "--json-output", str(out)])
        rep3 = json.loads(out.read_text(encoding="utf-8"))
        assert rc3 == 0 and rep3["jobs"][0]["status"] == "done", rep3
        content = (repo / "书籍" / "gbk书" / "ch001.txt").read_text(encoding="utf-8")
        assert "中文内容" in content, content

        # 关闭日志句柄，确保 Windows 能清理临时目录
        from corpus_ingest.logging_setup import close_logging
        close_logging()
        print("SMOKE OK")


def test_smoke():
    run_case()


if __name__ == "__main__":
    run_case()
