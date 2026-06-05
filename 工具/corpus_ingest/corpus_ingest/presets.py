# -*- coding: utf-8 -*-
"""预设加载与路由。

预设定义在 manifest.yaml -> spec.presets（本研究仓库专用 OCR/标注预设）。
job 可显式 "preset": "<name>"；或按书名经 preset_routing_hint 自动套用。
预设命中后：用预设的 ocr_note.text 覆盖 config，并强制 ocr_note=on。
"""
from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, List, Optional

import yaml

# 包根的上一级即 skill 根（main.py 同级），manifest.yaml 在此
_SKILL_ROOT = Path(__file__).resolve().parents[1]
_MANIFEST = _SKILL_ROOT / "manifest.yaml"


class Presets:
    def __init__(self, presets: Dict[str, Any], routing: Dict[str, List[str]]):
        self._presets = presets or {}
        self._routing = routing or {}

    @classmethod
    def load(cls, manifest_path: Optional[Path] = None) -> "Presets":
        path = manifest_path or _MANIFEST
        if not path.is_file():
            return cls({}, {})
        try:
            m = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
        except yaml.YAMLError:
            return cls({}, {})
        spec = m.get("spec", {})
        return cls(spec.get("presets", {}), spec.get("preset_routing_hint", {}))

    def names(self) -> List[str]:
        return list(self._presets.keys())

    def resolve(self, book_name: str, explicit: Optional[str]) -> Optional[Dict[str, Any]]:
        """返回命中的预设 dict（含 ocr_note），未命中返回 None。"""
        if explicit:
            return self._presets.get(explicit)
        # 按书名子串自动路由
        for preset_name, keys in self._routing.items():
            for k in keys:
                if k and k in book_name:
                    return self._presets.get(preset_name)
        return None

    def ocr_note_for(self, book_name: str, explicit: Optional[str]) -> Optional[Dict[str, Any]]:
        p = self.resolve(book_name, explicit)
        if not p:
            return None
        return p.get("ocr_note")
