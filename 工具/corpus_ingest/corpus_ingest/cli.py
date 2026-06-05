# -*- coding: utf-8 -*-
"""命令行：run / validate / list。

退出码：0 成功；1 部分失败；2 配置错误；3 依赖错误。
"""
from __future__ import annotations

import argparse
import json
import sys
import time
import uuid
from pathlib import Path
from typing import Any, Dict, List, Optional

from .config import ConfigError, load_config
from .logging_setup import get_logger, prune_old_logs, setup_logging
from .pipeline import collect_jobs, run_job
from .state import Ledger, Lock


def _new_run_id() -> str:
    return time.strftime("%Y%m%d-%H%M%S-") + uuid.uuid4().hex[:6]


def _read_json_input(arg: str) -> List[Dict[str, Any]]:
    if arg == "-":
        # 显式按 UTF-8 解码 stdin 二进制，避免 Windows 本地编码(GBK)破坏中文路径
        raw = sys.stdin.buffer.read().decode("utf-8")
    else:
        raw = Path(arg).read_text(encoding="utf-8")
    data = json.loads(raw)
    jobs = data.get("jobs", data if isinstance(data, list) else [])
    if not isinstance(jobs, list):
        raise ConfigError("JSON 输入须含 jobs 数组")
    return jobs


def _emit(report: Dict[str, Any], json_output: Optional[str]) -> None:
    if not json_output:
        return
    text = json.dumps(report, ensure_ascii=False, indent=2)
    if json_output == "-":
        # 显式 UTF-8 写 stdout 二进制，避免 Windows 本地编码无法编码中文
        sys.stdout.buffer.write((text + "\n").encode("utf-8"))
        sys.stdout.buffer.flush()
    else:
        Path(json_output).write_text(text + "\n", encoding="utf-8")


def cmd_run(args: argparse.Namespace) -> int:
    cfg = load_config(args.config)
    if args.force:
        cfg.raw.setdefault("state", {})["force"] = True

    run_id = _new_run_id()
    log = setup_logging(cfg.log_level, cfg.log_dir, run_id)
    prune_old_logs(cfg.log_dir, int(cfg.raw.get("logging", {}).get("keep_runs", 50)))

    # 组装 jobs
    cli_jobs: List[Dict[str, Any]] = []
    if args.json_input:
        cli_jobs.extend(_read_json_input(args.json_input))
    if args.input:
        job: Dict[str, Any] = {"source": args.input}
        if args.name:
            job["name"] = args.name
        if args.prefix:
            job["prefix"] = args.prefix
        if args.ocr_note:
            job["ocr_note"] = True
        if args.type:
            job["type"] = args.type
        cli_jobs.append(job)

    jobs = collect_jobs(cfg, cli_jobs)
    started = time.strftime("%Y-%m-%dT%H:%M:%S")
    log.info("run_id=%s 待处理 %d 个 job", run_id, len(jobs))

    results: List[Dict[str, Any]] = []
    try:
        with Lock(cfg.lock_path):
            ledger = Ledger(cfg.ledger_path)
            for job in jobs:
                results.append(run_job(cfg, job, ledger))
    except RuntimeError as e:  # 锁冲突
        log.error("%s", e)
        report = _report(run_id, started, args.config, results, exit_code=2)
        _emit(report, args.json_output)
        return 2

    done = sum(1 for r in results if r["status"] == "done")
    skipped = sum(1 for r in results if r["status"] == "skipped")
    failed = sum(1 for r in results if r["status"] == "failed")
    exit_code = 1 if failed else 0
    report = _report(run_id, started, args.config, results, exit_code)
    log.info("完成：done=%d skipped=%d failed=%d", done, skipped, failed)
    _emit(report, args.json_output)
    return exit_code


def _report(run_id, started, config_path, results, exit_code) -> Dict[str, Any]:
    return {
        "run_id": run_id,
        "started_at": started,
        "finished_at": time.strftime("%Y-%m-%dT%H:%M:%S"),
        "config_path": str(config_path),
        "exit_code": exit_code,
        "summary": {
            "total": len(results),
            "done": sum(1 for r in results if r["status"] == "done"),
            "skipped": sum(1 for r in results if r["status"] == "skipped"),
            "failed": sum(1 for r in results if r["status"] == "failed"),
        },
        "jobs": results,
    }


def cmd_validate(args: argparse.Namespace) -> int:
    try:
        cfg = load_config(args.config)
    except ConfigError as e:
        print(f"[config_error] {e}", file=sys.stderr)
        return 2
    print(f"配置 OK：repo_root={cfg.repo_root}")
    print(f"books_dir={cfg.books_dir}")
    # 依赖体检
    deps = {
        "PyYAML": "yaml",
        "ebooklib(epub)": "ebooklib",
        "beautifulsoup4(epub)": "bs4",
        "lxml(epub)": "lxml",
        "pdfminer.six(pdf)": "pdfminer",
        "charset-normalizer(detect)": "charset_normalizer",
    }
    import importlib
    for label, mod in deps.items():
        try:
            importlib.import_module(mod)
            print(f"  [ok] {label}")
        except ImportError:
            print(f"  [--] {label}  (可选，未安装)")
    return 0


def cmd_list(args: argparse.Namespace) -> int:
    cfg = load_config(args.config)
    ledger = Ledger(cfg.ledger_path)
    recs = ledger.all_records()
    if args.json_output:
        _emit({"records": recs}, args.json_output)
    else:
        for r in recs:
            print(f"{r.get('status'):7} | {r.get('chapters'):>4}章 | "
                  f"{r.get('name')} | {r.get('output_dir')}")
        print(f"共 {len(recs)} 条记录")
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="corpus-ingest",
                                description="异构文献批量入库（epub/pdf/txt→分章txt）")
    sub = p.add_subparsers(dest="cmd", required=True)

    pr = sub.add_parser("run", help="执行入库")
    pr.add_argument("--config", required=True)
    pr.add_argument("--input", help="单文件源路径")
    pr.add_argument("--name", help="入库书名（配合 --input）")
    pr.add_argument("--prefix", help="章节前缀（默认取 config）")
    pr.add_argument("--type", choices=["auto", "epub", "markdown_text", "plain_text", "pdf"])
    pr.add_argument("--ocr-note", dest="ocr_note", action="store_true")
    pr.add_argument("--json-input", help="从文件或 '-'(stdin) 读 JSON jobs")
    pr.add_argument("--json-output", help="把 run report 写到文件或 '-'(stdout)")
    pr.add_argument("--force", action="store_true", help="忽略账本强制重做")
    pr.set_defaults(func=cmd_run)

    pv = sub.add_parser("validate", help="校验配置与依赖")
    pv.add_argument("--config", required=True)
    pv.set_defaults(func=cmd_validate)

    pl = sub.add_parser("list", help="列出已入库记录")
    pl.add_argument("--config", required=True)
    pl.add_argument("--json-output")
    pl.set_defaults(func=cmd_list)
    return p


def main(argv: List[str]) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        return args.func(args)
    except ConfigError as e:
        print(f"[config_error] {e}", file=sys.stderr)
        return 2
    except KeyboardInterrupt:
        print("已中断", file=sys.stderr)
        return 1
