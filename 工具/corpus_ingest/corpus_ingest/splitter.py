# -*- coding: utf-8 -*-
"""文本规整与章节切分（供 markdown_text / plain_text / pdf-heading 复用）。"""
from __future__ import annotations

import re
from typing import Any, Dict, List, Tuple

Chapter = Tuple[str, str]  # (title, body)


def normalize(text: str) -> str:
    text = re.sub(r"[ \t 　]+", " ", text)
    text = re.sub(r" *\n *", "\n", text)
    text = re.sub(r"\n{3,}", "\n\n", text).strip()
    return text


def split_by_heading(text: str, heading_regex: str, min_chars: int) -> List[Chapter]:
    """按一级标题正则切分。捕获组1=标题；无捕获组时用整行。"""
    pat = re.compile(heading_regex, re.M)
    # 用 finditer 找标题位置，切片正文
    matches = list(pat.finditer(text))
    chapters: List[Chapter] = []
    if not matches:
        return chapters
    for i, m in enumerate(matches):
        title = (m.group(1) if m.groups() else m.group(0)).strip()
        start = m.end()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        body = normalize(text[start:end])
        if len(body) >= min_chars:
            chapters.append((title[:60], body))
    return chapters


def split_by_size(text: str, size: int) -> List[Chapter]:
    """无标题时按字数分块。"""
    body = normalize(text)
    if not body:
        return []
    if len(body) <= size:
        return [("(全文)", body)]
    chunks: List[Chapter] = []
    paras = body.split("\n\n")
    cur, n = [], 0
    idx = 1
    for p in paras:
        cur.append(p)
        n += len(p)
        if n >= size:
            chunks.append((f"(第{idx}段)", "\n\n".join(cur)))
            cur, n = [], 0
            idx += 1
    if cur:
        chunks.append((f"(第{idx}段)", "\n\n".join(cur)))
    return chunks


def split_text(text: str, split_cfg: Dict[str, Any]) -> List[Chapter]:
    heading_regex = split_cfg.get("heading_regex", r"^#\s+(.+)$")
    min_chars = int(split_cfg.get("min_chapter_chars", 20))
    chapters = split_by_heading(text, heading_regex, min_chars)
    if chapters:
        return chapters
    fallback = split_cfg.get("fallback", "whole")
    if fallback == "by_size":
        return split_by_size(text, int(split_cfg.get("by_size_chars", 8000)))
    # whole
    body = normalize(text)
    return [("(全文)", body)] if len(body) >= min_chars else []
