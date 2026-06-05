# -*- coding: utf-8 -*-
"""转换器基类与上下文。"""
from __future__ import annotations

import abc
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

Chapter = Tuple[str, str]  # (title, body)


class DependencyError(Exception):
    """缺少可选依赖（对应退出码 3）。"""


@dataclass
class ConvertContext:
    """转换所需上下文，由 pipeline 注入。"""
    split_cfg: Dict[str, Any]
    pdf_opts: Dict[str, Any]
    encodings: List[str]
    # 探测阶段已读出的文本（文本类型可复用，避免重复读盘）
    pre_text: Optional[str] = None
    pre_encoding: Optional[str] = None


class Converter(abc.ABC):
    """所有转换器的接口：把源文件 → 章节列表。"""

    kind: str = "base"

    @abc.abstractmethod
    def convert(self, src: Path, ctx: ConvertContext) -> List[Chapter]:
        ...
