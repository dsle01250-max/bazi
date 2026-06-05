# -*- coding: utf-8 -*-
"""纯文本（无一级标题）转换器：编码已在探测阶段处理，按 fallback 策略切分。"""
from __future__ import annotations

from pathlib import Path
from typing import List

from ..detect import detect_encoding
from ..splitter import split_text
from .base import Chapter, Converter, ConvertContext


class PlainTextConverter(Converter):
    kind = "plain_text"

    def convert(self, src: Path, ctx: ConvertContext) -> List[Chapter]:
        text = ctx.pre_text
        if text is None:
            text, _ = detect_encoding(src, ctx.encodings)
        return split_text(text, ctx.split_cfg)
