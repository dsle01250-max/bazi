# -*- coding: utf-8 -*-
"""Markdown/伪 epub 文本转换器：按 `# ` 一级标题切分。

涵盖被误名为 .epub 的《星学大成》《宿曜经》这类文本。
"""
from __future__ import annotations

from pathlib import Path
from typing import List

from ..detect import detect_encoding
from ..splitter import split_text
from .base import Chapter, Converter, ConvertContext


class MarkdownTextConverter(Converter):
    kind = "markdown_text"

    def convert(self, src: Path, ctx: ConvertContext) -> List[Chapter]:
        text = ctx.pre_text
        if text is None:
            text, _ = detect_encoding(src, ctx.encodings)
        return split_text(text, ctx.split_cfg)
