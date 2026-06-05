# -*- coding: utf-8 -*-
"""配置加载与校验。"""
from __future__ import annotations

import dataclasses
from pathlib import Path
from typing import Any, Dict, List

import yaml


class ConfigError(Exception):
    """配置或参数错误（对应退出码 2）。"""


@dataclasses.dataclass
class Config:
    raw: Dict[str, Any]
    config_path: Path

    # ---- 便捷访问器 ----
    @property
    def repo_root(self) -> Path:
        root = self._get("repo", "root")
        p = Path(root)
        if not p.is_absolute():
            p = (self.config_path.parent / p).resolve()
        return p

    @property
    def books_dir(self) -> Path:
        return self.repo_root / self._get("repo", "books_subdir", default="书籍")

    @property
    def prefix(self) -> str:
        return self._get("convert", "prefix", default="ch")

    @property
    def encodings(self) -> List[str]:
        return self._get("convert", "encodings",
                         default=["utf-8-sig", "utf-8", "gb18030", "big5"])

    @property
    def split(self) -> Dict[str, Any]:
        return self._get("convert", "split", default={})

    @property
    def ocr_note(self) -> Dict[str, Any]:
        return self._get("convert", "ocr_note", default={"enabled": False, "text": ""})

    @property
    def pdf_opts(self) -> Dict[str, Any]:
        return self._get("convert", "pdf", default={"mode": "heading", "heading_regex": r"^(卷.*|第.*)$"})

    @property
    def naming(self) -> str:
        return self._get("output", "naming", default="{prefix}{index:03d}.txt")

    @property
    def write_toc(self) -> bool:
        return bool(self._get("output", "write_toc", default=True))

    @property
    def toc_name(self) -> str:
        return self._get("output", "toc_name", default="_目录.md")

    @property
    def ledger_path(self) -> Path:
        return self.repo_root / self._get("state", "ledger_path",
                                          default=".ingest_state/ledger.jsonl")

    @property
    def force(self) -> bool:
        return bool(self._get("state", "force", default=False))

    @property
    def log_level(self) -> str:
        return self._get("logging", "level", default="INFO")

    @property
    def log_dir(self) -> Path:
        return self.repo_root / self._get("logging", "dir", default=".ingest_state/logs")

    @property
    def lock_path(self) -> Path:
        return self.repo_root / ".ingest_state" / "lock"

    @property
    def jobs(self) -> List[Dict[str, Any]]:
        return list(self._get("input", "jobs", default=[]) or [])

    @property
    def scan_dirs(self) -> List[str]:
        return list(self._get("input", "scan_dirs", default=[]) or [])

    @property
    def include_ext(self) -> List[str]:
        return [e.lower() for e in self._get("input", "include_ext",
                default=[".epub", ".txt", ".md", ".pdf"])]

    @property
    def skip_name_regex(self) -> str:
        return self._get("input", "skip_name_regex", default=r"(^_|^\.)")

    # ---- 内部 ----
    def _get(self, *keys: str, default: Any = "__required__") -> Any:
        node: Any = self.raw
        for k in keys:
            if not isinstance(node, dict) or k not in node:
                if default == "__required__":
                    raise ConfigError(f"配置缺少必填项: {'.'.join(keys)}")
                return default
            node = node[k]
        return node


def load_config(path: str | Path) -> Config:
    p = Path(path)
    if not p.is_file():
        raise ConfigError(f"找不到配置文件: {p}")
    try:
        raw = yaml.safe_load(p.read_text(encoding="utf-8")) or {}
    except yaml.YAMLError as e:  # pragma: no cover
        raise ConfigError(f"config.yaml 解析失败: {e}") from e
    cfg = Config(raw=raw, config_path=p.resolve())
    # 触发必填校验
    _ = cfg.repo_root
    _ = cfg.books_dir
    return cfg
