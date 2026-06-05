# -*- coding: utf-8 -*-
"""生成 _目录.md 导航。"""
from __future__ import annotations

from pathlib import Path
from typing import List, Tuple

Chapter = Tuple[str, str]


def write_toc(out_dir: Path, toc_name: str, book_name: str, kind: str,
              files_titles_bodies: List[Tuple[str, str, str]]) -> Path:
    """files_titles_bodies: [(filename, title, body), ...]"""
    lines = [f"# 目录导航 — {book_name}（识别为 {kind}）\n"]
    for fname, title, body in files_titles_bodies:
        lines.append(f"- `{fname}` — {title}（约 {len(body)} 字）")
    toc_path = out_dir / toc_name
    toc_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return toc_path
