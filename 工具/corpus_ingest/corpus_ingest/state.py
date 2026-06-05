# -*- coding: utf-8 -*-
"""断点续跑账本（ledger.jsonl）+ 并发锁。

账本每行一条 JSON，key=源文件绝对路径；记录 hash/mtime/size/status/输出。
重跑时：force=False 且 已 done 且 文件指纹未变 → skip。
"""
from __future__ import annotations

import hashlib
import json
import os
import time
from pathlib import Path
from typing import Dict, Optional


def file_fingerprint(path: Path) -> Dict[str, object]:
    st = path.stat()
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return {"sha256": h.hexdigest(), "mtime": int(st.st_mtime), "size": st.st_size}


class Ledger:
    def __init__(self, path: Path):
        self.path = path
        self._records: Dict[str, dict] = {}
        if path.is_file():
            for line in path.read_text(encoding="utf-8").splitlines():
                line = line.strip()
                if not line:
                    continue
                try:
                    rec = json.loads(line)
                    self._records[rec["source"]] = rec
                except (json.JSONDecodeError, KeyError):
                    continue

    def is_done(self, source: Path, fp: Dict[str, object]) -> bool:
        rec = self._records.get(str(source.resolve()))
        if not rec or rec.get("status") != "done":
            return False
        return rec.get("sha256") == fp["sha256"]

    def record(self, source: Path, name: str, status: str, fp: Dict[str, object],
               kind: str, chapters: int, output_dir: Optional[str]) -> None:
        key = str(source.resolve())
        rec = {
            "source": key, "name": name, "status": status,
            "kind": kind, "chapters": chapters, "output_dir": output_dir,
            "ts": time.strftime("%Y-%m-%dT%H:%M:%S"),
            **fp,
        }
        self._records[key] = rec
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with open(self.path, "a", encoding="utf-8") as f:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")

    def all_records(self):
        return list(self._records.values())


class Lock:
    """简易文件锁，防 cron 并发重入。"""
    def __init__(self, path: Path):
        self.path = path
        self.acquired = False

    def __enter__(self) -> "Lock":
        self.path.parent.mkdir(parents=True, exist_ok=True)
        # 陈旧锁（>6h）自动清除
        if self.path.exists():
            try:
                age = time.time() - self.path.stat().st_mtime
                if age > 6 * 3600:
                    self.path.unlink()
            except OSError:
                pass
        try:
            fd = os.open(str(self.path), os.O_CREAT | os.O_EXCL | os.O_WRONLY)
            os.write(fd, str(os.getpid()).encode())
            os.close(fd)
            self.acquired = True
        except FileExistsError:
            raise RuntimeError(f"已有运行持锁（{self.path}）。如确无并发，删除该文件后重试。")
        return self

    def __exit__(self, *exc) -> None:
        if self.acquired:
            try:
                self.path.unlink()
            except OSError:
                pass
