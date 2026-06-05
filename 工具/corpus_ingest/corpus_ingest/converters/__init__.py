# -*- coding: utf-8 -*-
"""转换器注册表。

新增类型：写一个 Converter 子类，在 REGISTRY 注册 kind -> class 即可。
"""
from __future__ import annotations

from typing import Dict, Type

from .base import Converter
from .epub import EpubConverter
from .markdown_text import MarkdownTextConverter
from .plain_text import PlainTextConverter
from .pdf import PdfConverter

REGISTRY: Dict[str, Type[Converter]] = {
    "epub": EpubConverter,
    "markdown_text": MarkdownTextConverter,
    "plain_text": PlainTextConverter,
    "pdf": PdfConverter,
}


def get_converter(kind: str) -> Converter:
    cls = REGISTRY.get(kind)
    if cls is None:
        raise KeyError(f"未注册的类型: {kind}")
    return cls()
