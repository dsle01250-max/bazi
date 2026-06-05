# -*- coding: utf-8 -*-
"""PDF（带文本层）转换器：pdfminer.six 提取文本，按页或按标题正则切分。

⚠ 无文本层（纯扫描图像）的 PDF 会得到空/乱码文本——本转换器会返回空章节，
   pipeline 将该 job 标记为 failed 并提示"疑似扫描件，需 OCR"。
"""
from __future__ import annotations

import re
from pathlib import Path
from typing import List

from ..splitter import normalize, split_by_heading
from .base import Chapter, Converter, ConvertContext, DependencyError


class PdfConverter(Converter):
    kind = "pdf"

    def convert(self, src: Path, ctx: ConvertContext) -> List[Chapter]:
        try:
            from pdfminer.high_level import extract_text
        except ImportError as e:
            raise DependencyError(
                "pdf 需要依赖：pip install pdfminer.six"
            ) from e

        mode = ctx.pdf_opts.get("mode", "heading")
        min_chars = int(ctx.split_cfg.get("min_chapter_chars", 20))

        if mode == "page":
            return self._by_page(src, extract_text, min_chars)

        # heading 模式：整篇提取后按标题正则切
        full = extract_text(str(src)) or ""
        heading_regex = ctx.pdf_opts.get("heading_regex", r"^(卷.*|第.*)$")
        chapters = split_by_heading(full, heading_regex, min_chars)
        if chapters:
            return chapters
        # 无标题命中：退化为整篇一章（若有文本）
        body = normalize(full)
        return [("(全文)", body)] if len(body) >= min_chars else []

    @staticmethod
    def _by_page(src: Path, extract_text, min_chars: int) -> List[Chapter]:
        from pdfminer.high_level import extract_pages  # noqa
        # 简化：用 extract_text 的 page 分隔（form feed \x0c）
        full = extract_text(str(src)) or ""
        pages = full.split("\x0c")
        chapters: List[Chapter] = []
        for i, pg in enumerate(pages, 1):
            body = normalize(pg)
            if len(body) >= min_chars:
                chapters.append((f"第{i}页", body))
        return chapters
