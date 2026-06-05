# -*- coding: utf-8 -*-
"""编排：对每个 job 跑 detect -> convert -> 写章节 -> toc -> 记账。"""
from __future__ import annotations

import time
from pathlib import Path
from typing import Any, Dict, List, Optional

from .config import Config
from .converters import get_converter
from .converters.base import ConvertContext, DependencyError
from .detect import identify
from .logging_setup import get_logger
from .state import Ledger, file_fingerprint
from .toc import write_toc


def _resolve_source(cfg: Config, source: str) -> Path:
    p = Path(source)
    if not p.is_absolute():
        p = (cfg.repo_root / p).resolve()
    return p


def _book_name(job: Dict[str, Any], src: Path) -> str:
    return job.get("name") or src.stem


def run_job(cfg: Config, job: Dict[str, Any], ledger: Ledger) -> Dict[str, Any]:
    log = get_logger()
    t0 = time.time()
    src = _resolve_source(cfg, job["source"])
    name = _book_name(job, src)
    prefix = job.get("prefix", cfg.prefix)
    ocr_note = bool(job.get("ocr_note", False))
    forced_type = job.get("type", "auto")

    # 预设路由（manifest.yaml -> spec.presets）：显式 job.preset 优先，否则按书名自动套用
    preset_ocr_text: Optional[str] = None
    from .presets import Presets
    note_cfg = Presets.load().ocr_note_for(name, job.get("preset"))
    if note_cfg and note_cfg.get("enabled", True):
        preset_ocr_text = (note_cfg.get("text") or "").strip()
        if preset_ocr_text:
            ocr_note = True  # 命中预设即开启 OCR 提醒

    result: Dict[str, Any] = {
        "source": str(src), "name": name, "status": "failed",
        "kind": None, "encoding": None, "chapters": 0,
        "output_dir": None, "toc_path": None, "duration_s": 0.0, "error": None,
    }

    if not src.is_file():
        result["error"] = "源文件不存在"
        result["duration_s"] = round(time.time() - t0, 3)
        log.error("[%s] 源文件不存在: %s", name, src)
        return result

    # 断点续跑
    fp = file_fingerprint(src)
    if not cfg.force and ledger.is_done(src, fp):
        result.update(status="skipped")
        result["duration_s"] = round(time.time() - t0, 3)
        log.info("[%s] 已入库且未变更，跳过", name)
        return result

    # 类型与文本探测
    if forced_type and forced_type != "auto":
        kind = forced_type
        pre_text, pre_enc = None, None
        if kind in ("markdown_text", "plain_text"):
            from .detect import detect_encoding
            pre_text, pre_enc = detect_encoding(src, cfg.encodings)
    else:
        kind, pre_text, pre_enc = identify(src, cfg.encodings)
    result["kind"], result["encoding"] = kind, pre_enc

    ctx = ConvertContext(
        split_cfg=cfg.split, pdf_opts=cfg.pdf_opts, encodings=cfg.encodings,
        pre_text=pre_text, pre_encoding=pre_enc,
    )

    try:
        converter = get_converter(kind)
        chapters = converter.convert(src, ctx)
    except DependencyError as e:
        result["error"] = f"dependency: {e}"
        result["duration_s"] = round(time.time() - t0, 3)
        log.error("[%s] 依赖缺失: %s", name, e)
        return result
    except Exception as e:  # 单本失败不影响整批
        result["error"] = f"{type(e).__name__}: {e}"
        result["duration_s"] = round(time.time() - t0, 3)
        log.exception("[%s] 转换失败", name)
        return result

    if not chapters:
        hint = "（疑似扫描件无文本层，需 OCR）" if kind == "pdf" else ""
        result["error"] = f"未切出有效章节{hint}"
        result["duration_s"] = round(time.time() - t0, 3)
        log.warning("[%s] 无有效章节 %s", name, hint)
        return result

    # 写章节 + toc
    out_dir = cfg.books_dir / name
    out_dir.mkdir(parents=True, exist_ok=True)
    # OCR 提醒文本优先级：预设命中文本 > config.convert.ocr_note.text
    if preset_ocr_text:
        ocr_text = preset_ocr_text
    elif ocr_note and cfg.ocr_note.get("enabled", True):
        ocr_text = cfg.ocr_note.get("text", "")
    else:
        ocr_text = ""
    files_meta: List = []
    for idx, (title, body) in enumerate(chapters, 1):
        fname = cfg.naming.format(prefix=prefix, index=idx)
        head = (ocr_text + "\n\n") if ocr_text else ""
        (out_dir / fname).write_text(
            f"{head}# {title}\n\n{body}\n", encoding="utf-8"
        )
        files_meta.append((fname, title, body))

    toc_path = None
    if cfg.write_toc:
        toc_path = write_toc(out_dir, cfg.toc_name, name, kind, files_meta)

    result.update(
        status="done", chapters=len(chapters),
        output_dir=str(out_dir), toc_path=str(toc_path) if toc_path else None,
    )
    result["duration_s"] = round(time.time() - t0, 3)
    ledger.record(src, name, "done", fp, kind, len(chapters), str(out_dir))
    log.info("[%s] 入库完成：%d 章 → %s", name, len(chapters), out_dir)
    return result


def collect_jobs(cfg: Config, cli_jobs: Optional[List[Dict[str, Any]]]) -> List[Dict[str, Any]]:
    """合并 jobs 来源：CLI/stdin 优先，其次 config.jobs，再加 scan_dirs 扫描结果。"""
    import re

    jobs: List[Dict[str, Any]] = []
    seen = set()

    def add(j: Dict[str, Any]) -> None:
        key = str(_resolve_source(cfg, j["source"]))
        if key not in seen:
            seen.add(key)
            jobs.append(j)

    for j in (cli_jobs or []):
        add(j)
    for j in cfg.jobs:
        add(j)

    if cfg.scan_dirs:
        skip = re.compile(cfg.skip_name_regex) if cfg.skip_name_regex else None
        exts = set(cfg.include_ext)
        for d in cfg.scan_dirs:
            base = Path(d)
            if not base.is_dir():
                continue
            for f in sorted(base.rglob("*")):
                if not f.is_file() or f.suffix.lower() not in exts:
                    continue
                if skip and skip.search(f.name):
                    continue
                add({"source": str(f)})
    return jobs
