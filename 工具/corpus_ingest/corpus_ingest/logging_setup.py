# -*- coding: utf-8 -*-
"""结构化日志：同时写控制台与按 run_id 命名的日志文件。"""
from __future__ import annotations

import logging
from pathlib import Path

LOGGER_NAME = "corpus_ingest"


def setup_logging(level: str, log_dir: Path, run_id: str) -> logging.Logger:
    log_dir.mkdir(parents=True, exist_ok=True)
    logger = logging.getLogger(LOGGER_NAME)
    logger.setLevel(getattr(logging, str(level).upper(), logging.INFO))
    # 关闭并移除旧 handler，防止文件句柄泄漏（Windows 下会锁定日志文件）
    for h in list(logger.handlers):
        try:
            h.close()
        except Exception:
            pass
        logger.removeHandler(h)

    fmt = logging.Formatter(
        "%(asctime)s | %(levelname)-7s | %(message)s", "%Y-%m-%d %H:%M:%S"
    )

    # 日志写 stderr，保持 stdout 纯净（供 --json-output - 使用）
    import sys
    ch = logging.StreamHandler(stream=sys.stderr)
    ch.setFormatter(fmt)
    logger.addHandler(ch)

    fh = logging.FileHandler(log_dir / f"{run_id}.log", encoding="utf-8")
    fh.setFormatter(fmt)
    logger.addHandler(fh)

    return logger


def get_logger() -> logging.Logger:
    return logging.getLogger(LOGGER_NAME)


def close_logging() -> None:
    """关闭所有 handler 并释放文件句柄（测试/长驻进程收尾用）。"""
    logger = logging.getLogger(LOGGER_NAME)
    for h in list(logger.handlers):
        try:
            h.close()
        except Exception:
            pass
        logger.removeHandler(h)


def prune_old_logs(log_dir: Path, keep: int) -> None:
    if keep <= 0 or not log_dir.is_dir():
        return
    logs = sorted(log_dir.glob("*.log"), key=lambda p: p.stat().st_mtime, reverse=True)
    for old in logs[keep:]:
        try:
            old.unlink()
        except OSError:
            pass
