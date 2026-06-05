# -*- coding: utf-8 -*-
"""真二进制 epub 转换器（ebooklib + BeautifulSoup）。可选依赖，缺失时报 DependencyError。"""
from __future__ import annotations

import warnings
from pathlib import Path
from typing import List

from ..splitter import normalize
from .base import Chapter, Converter, ConvertContext, DependencyError


class EpubConverter(Converter):
    kind = "epub"

    def convert(self, src: Path, ctx: ConvertContext) -> List[Chapter]:
        try:
            import ebooklib
            from ebooklib import epub
            from bs4 import BeautifulSoup
        except ImportError as e:
            raise DependencyError(
                "epub 需要依赖：pip install ebooklib beautifulsoup4 lxml"
            ) from e

        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            book = epub.read_epub(str(src))

        chapters: List[Chapter] = []
        min_chars = int(ctx.split_cfg.get("min_chapter_chars", 20))
        for item in book.get_items_of_type(ebooklib.ITEM_DOCUMENT):
            html = item.get_content().decode("utf-8", errors="replace")
            try:
                soup = BeautifulSoup(html, "lxml")
            except Exception:
                soup = BeautifulSoup(html, "html.parser")
            for t in soup(["script", "style", "nav", "head"]):
                t.decompose()
            for t in soup.find_all(["p", "div", "br", "h1", "h2", "h3", "h4", "li", "tr"]):
                t.append("\n")
            text = normalize(soup.get_text())
            if len(text) < min_chars:
                continue
            h = soup.find(["h1", "h2", "h3", "title"])
            title = (h.get_text(strip=True)[:60] if h and h.get_text(strip=True)
                     else "(无标题)")
            chapters.append((title, text))
        return chapters
