# -*- coding: utf-8 -*-
"""文件类型与编码探测。

类型：
    epub          —— 真二进制 epub（zip 容器）
    pdf           —— %PDF 魔数
    markdown_text —— 文本且含 `# ` 一级标题（被误名为 epub 的也走这里）
    plain_text    —— 文本但无一级标题
编码：按候选列表逐个尝试，挑「能解码且替换符最少」者；charset-normalizer 可选增强。
"""
from __future__ import annotations

import re
import zipfile
from pathlib import Path
from typing import List, Optional, Tuple


def is_pdf(path: Path) -> bool:
    try:
        with open(path, "rb") as f:
            return f.read(5) == b"%PDF-"
    except OSError:
        return False


def is_zip_epub(path: Path) -> bool:
    # 真 epub 是 zip；但被误名为 .epub 的 markdown 不是 zip
    return zipfile.is_zipfile(path)


def detect_encoding(path: Path, candidates: List[str]) -> Tuple[str, str]:
    """返回 (text, encoding)。优先 charset-normalizer，失败回退候选逐试。"""
    data = path.read_bytes()

    # 1) charset-normalizer（可选）
    try:
        from charset_normalizer import from_bytes  # type: ignore

        best = from_bytes(data).best()
        if best is not None:
            enc = (best.encoding or "").lower()
            # 规整常见别名
            if enc in ("gb2312", "gbk"):
                enc = "gb18030"
            try:
                return data.decode(enc), enc
            except (LookupError, UnicodeDecodeError):
                pass
    except Exception:
        pass

    # 2) 候选逐试，挑替换符最少的
    best_text: Optional[str] = None
    best_enc: Optional[str] = None
    best_bad = 1 << 30
    for enc in candidates:
        try:
            text = data.decode(enc, errors="replace")
        except LookupError:
            continue
        bad = text.count("�")
        if bad < best_bad:
            best_bad, best_text, best_enc = bad, text, enc
            if bad == 0:
                break
    if best_text is None:
        # 兜底
        return data.decode("utf-8", errors="replace"), "utf-8"
    return best_text, best_enc or "utf-8"


_HEADING_RE = re.compile(r"(?m)^#\s+.+$")


def identify(path: Path, encodings: List[str]) -> Tuple[str, Optional[str], Optional[str]]:
    """返回 (kind, text, encoding)。

    kind ∈ {epub, pdf, markdown_text, plain_text}
    text/encoding 仅对文本类型返回；epub/pdf 返回 (None, None)。
    """
    if is_pdf(path):
        return "pdf", None, None
    if is_zip_epub(path):
        return "epub", None, None
    # 文本：探编码后看有无一级标题
    text, enc = detect_encoding(path, encodings)
    kind = "markdown_text" if _HEADING_RE.search(text) else "plain_text"
    return kind, text, enc
