"""Bind two fixed Shendingjing witnesses and build searchable, versioned derivatives."""

import argparse
from collections import defaultdict
from hashlib import sha256
import json
from pathlib import Path
import re
import unicodedata


SCAN = "29fc7660c0d104a8c4379c543ea6e4d77cb832775f78b06bb6c0342a6fab81c6"
TYPE = "1b12eda0beeee39233ac6bf8d218000e57fb84abba048d8f5eb3a1bd722abe34"
VARIANTS = str.maketrans({"佑":"祐", "經":"经", "靈":"灵", "轄":"辖", "歲":"岁", "將":"将", "曆":"历",
                          "釋":"释", "傳":"传", "時":"时", "課":"课", "祿":"禄", "陽":"阳", "陰":"阴",
                          "氣":"气", "爲":"为", "為":"为", "閏":"闰", "圖":"图", "門":"门", "籌":"筹",
                          "遷":"迁", "驛":"驿", "匱":"匮", "龍":"龙", "龜":"龟", "轉":"转"})
HEADING = re.compile(r"^\s*([釋释](?:[^，。？！\s]{1,14}第[一二三四五六七八九十百廿卅]+|日度二十五))\s*$")
TERMS = {
    "历法天文": "历元 崇天历 祟天历 历度 节气 冬至 合宿 宿度 日度 日躔 太阳 月建 月将 六合".split(),
    "时空变量": "天盘 地盘 天地盘 干支 五行 太岁 正时 日干 岁干 寄宫".split(),
    "年命": "本命 行年 年命 小运 壬午 壬戌 壬申".split(),
    "取课传": "四课 三传 发用 涉害 遥克 伏吟 返吟 上神".split(),
    "刑  德": "刑德 七舍 七爻 乾坤 消息 龙战 用爻 十四棋".split(),
    "操作": "次客 次筹 次等 起式 造式 用式 前五 后三 顺行 逆行 假令".split(),
    "引书": "灵辖经 金匮经 集灵经 集神经 曾门经 玉门经 大桡经 玄女 黄帝 乾凿度 五行大义".split(),
    "人名": "杨惟德 杨维德 王颉 王頡 王立 何諶 桓谭 班固 翼奉 京房 郑司农".split(),
}


def compact(s):
    return re.sub(r"\s+", "", unicodedata.normalize("NFKC", s).translate(VARIANTS))


def read_rows(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line]


def write(path, raw):
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        if path.read_bytes() != raw:
            raise ValueError(f"Refusing to change existing artifact at {path}; choose a fresh output directory")
    else:
        with path.open("xb") as f:
            f.write(raw)


def as_json(value):
    return (json.dumps(value, indent=2, ensure_ascii=False) + "\n").encode()


def as_lines(rows):
    return "".join(json.dumps(x, ensure_ascii=False, separators=(",", ":")) + "\n" for x in rows).encode()


def ingest(args):
    from pypdf import PdfReader, __version__

    anchors = json.loads(args.anchors.read_bytes())
    output = args.out
    manifest = {"schema": 1, "date": "2026-12-08", "signed_by": "Codex", "pypdf": __version__,
                "local_storage": "BAZI_SHENDINGJING_ROOT; initial local custody path in README; no PDFs in Git",
                "witnesses": []}
    pages, text_pages, duplicate_groups = [], [], {}
    for key, tag, sha, n, size, role in (
        ("shendingjing-ms.pdf", "ms", SCAN, 321, 25284875, "ten-volume scanned witness; old shelfmark unverified"),
        ("shendingjing-typed.pdf", "ty", TYPE, 14, 266707, "text-layer witness; begins upper, stops at vol. 2 material"),
    ):
        path = args.asset_root / key
        if path.stat().st_size != size or sha256(path.read_bytes()).hexdigest() != sha:
            raise ValueError(f"Unexpected file content: {path}")
        pdf = PdfReader(path)
        if len(pdf.pages) != n:
            raise ValueError(f"Unexpected page count: {key}")
        manifest["witnesses"].append({"id": f"{tag}-{sha[:8]}", "filename": key, "sha256": sha, "bytes": size,
                                     "pages": n, "metadata": {str(k): str(v) for k, v in pdf.metadata.items()},
                                     "pdf_header": pdf.pdf_header, "source": "PDF supplied by user 2026-12-08; prior custody unknown",
                                     "role": role})
        seen = defaultdict(list)
        for number, page in enumerate(pdf.pages, 1):
            addr = f"{tag}-{sha[:8]}:p{number:03}"
            lines = page.extract_text()
            stream = page.get("/Resources", {}).get_object().get("/XObject", {}) if page.get("/Resources") else {}
            images = [sha256(obj.get_object().get_data()).hexdigest() for obj in stream.get_object().values()
                      if obj.get_object().get("/Subtype") == "/Image"] if stream else []
            if images:
                seen[tuple(images)].append(number)
            body = [v["volume"] for v in anchors["volumes"] if v["body"][0] <= number <= v["body"][1]] if tag == "ms" else []
            toc = [v["volume"] for v in anchors["volumes"] if v["toc"][0] <= number <= v["toc"][1]] if tag == "ms" else []
            pages.append({"id": addr, "pdf_page": number, "physical_leaf": None,
                          "body_volumes": body, "toc_volumes": toc,
                          "pt": [float(page.mediabox.width), float(page.mediabox.height)],
                          "rotation": page.rotation, "text_chars": len(lines), "embedded_image_stream_sha256": images})
            if tag == "ty":
                raw = lines.encode()
                path = f"typed-pages/p{number:03}.txt"
                text_pages.append({"id": addr, "path": path, "page": number, "text": lines})
                write(output / path, raw)
        duplicate_groups[tag] = [v for v in seen.values() if len(v) > 1]

    sections, current = [], None
    for row in text_pages:
        for number, line in enumerate(row["text"].splitlines(), 1):
            match = HEADING.fullmatch(line)
            if match:
                current = {"id": f"{row['id']}:l{number:03}", "title": match[1], "start": [row["page"], number],
                           "lines": [], "volume_alias": None}
                sections.append(current)
            if current:
                current["lines"].append(line)
                current["end"] = [row["page"], number]
    volumes = {1: [], 2: []}
    volume = 1
    for section in sections:
        if "第二十一" in section["title"] and section["title"].endswith("第二十一"):
            volume = 2
        section["volume_alias"] = volume
        chapter_file = "typed-sections/" + section["id"].replace(":", "-") + ".txt"
        body = ("\n".join(section.pop("lines")) + "\n").encode()
        section["file"] = chapter_file
        volumes[volume].append(body)
        write(output / chapter_file, body)
    if not all(volumes.values()) or not any("行年" in x["title"] for x in sections):
        raise ValueError("Core typed section boundaries not found")
    for volume, pieces in volumes.items():
        write(output / f"typed-volumes/parallel-v{volume:02}.txt", b"\n".join(pieces))

    rows = [{"id": row["id"], "text_search": compact(row["text"]), "level": "PDF_TEXT_NOT_COLLATED"}
            for row in text_pages]
    ocr = read_rows(args.ocr)
    if ocr[0]["status"] != "UNREVIEWED_NAVIGATION_ONLY" or ocr[0]["pdf_sha256"] != SCAN or [r["page"] for r in ocr[1:]] != list(range(1, 322)):
        raise ValueError("OCR is not bound to the complete fixed scan witness")
    write(output / "manuscript-ocr.jsonl", as_lines(ocr))
    for page in ocr[1:]:
        addr = f"ms-{SCAN[:8]}:p{page['page']:03}"
        rows.append({"id": addr, "text_search": compact("\n".join(x["text"] for x in page["lines"])),
                     "level": "OCR_NAVIGATION_ONLY"})
    hits = {group: {t: [row["id"] for row in rows if compact(t) in row["text_search"]]
                    for t in terms} for group, terms in TERMS.items()}
    write(output / "manifest.json", as_json(manifest))
    write(output / "page-map.jsonl", as_lines(pages))
    write(output / "typed-sections.json", as_json(sections))
    write(output / "search-normalized.jsonl", as_lines(rows))
    write(output / "term-index.json", as_json(hits))
    report = {"pdf_pages": {"ms": 321, "ty": 14}, "typed_pages_extracted": sum(bool(x["text"]) for x in text_pages),
              "typed_sections_detected": len(sections), "manuscript_text_layer_pages": sum(x["text_chars"] > 0 for x in pages[:321]),
              "manuscript_ocr_pages": len(ocr) - 1, "manuscript_ocr_nonempty": sum(bool(x["lines"]) for x in ocr[1:]),
              "exact_same_embedded_image_stream_groups": duplicate_groups,
              "verified_original_leaf_numbers": 0, "manuscript_structural_screened_pages": 321,
              "full_pages_collated": 0, "cover_to_cover_close_reading_pages": 0,
              "manual_target_anchors": len(anchors["anchors"]), "manual_volume_envelopes": len(anchors["volumes"]),
              "manual_collation_records": len(anchors["collation"]), "ocr_engine": ocr[0]}
    write(output / "progress.json", as_json(report))
    print(json.dumps(report, ensure_ascii=False))


def search(args):
    anchors = json.loads((args.index / "anchors.json").read_bytes())
    q = compact(args.query)
    if not q:
        raise ValueError("Missing query")
    fields = ("title", "functions", "roles", "citations") if args.field == "all" else (args.field,)
    semantic = [x for x in anchors["anchors"] if any(q in compact(" ".join(x[f]) if isinstance(x[f], list) else x[f])
                                                     for f in fields)]
    rows = read_rows(args.index / "search-normalized.jsonl") if args.field == "all" else []
    literal = []
    for row in rows:
        at = row["text_search"].find(q)
        if at >= 0:
            literal.append({"id": row["id"], "level": row["level"],
                            "context": row["text_search"][max(0, at-16):at+len(q)+16]})
    print(json.dumps({"query": args.query, "semantic": semantic, "literal_total": len(literal),
                      "literal": literal[:args.limit]}, ensure_ascii=False, indent=2))


def check(args):
    root = args.index
    read = lambda name: json.loads((root / name).read_bytes())

    def require(truth, message):
        if not truth:
            raise ValueError(message)

    pages = read_rows(root / "page-map.jsonl")
    require([r["id"] for r in pages] == [f"{tag}-{sha[:8]}:p{i:03}" for tag, sha, n in
                                        (("ms", SCAN, 321), ("ty", TYPE, 14)) for i in range(1, n+1)], "Bad PDF locator")
    ocr = read_rows(root / "manuscript-ocr.jsonl")
    require(ocr[0]["pdf_sha256"] == SCAN and [r["page"] for r in ocr[1:]] == list(range(1, 322)), "Bad scan OCR provenance")
    norm = read_rows(root / "search-normalized.jsonl")
    indexed = {r["id"]: r for r in norm}
    require(len(norm) == len(indexed) == len(pages) and set(indexed) == {r["id"] for r in pages}, "Index mismatch")
    sections = read("typed-sections.json")
    require(len(sections) == 39 and any(x["title"] == "释日度二十五" for x in sections), "Typed chapter coverage")
    for s in sections:
        page, line = s["start"]
        original = (root / f"typed-pages/p{page:03}.txt").read_text(encoding="utf-8").splitlines()[line-1]
        derived = (root / s["file"]).read_text(encoding="utf-8").splitlines()[0]
        require(original.strip() == derived.strip() == s["title"], "Heading not traceable to page and line")
    anchors = read("anchors.json")
    require([v["volume"] for v in anchors["volumes"]] == list(range(1, 11)), "Missing manuscript volume")
    for a in anchors["anchors"]:
        require(a["volume"] in pages[a["page"]-1]["body_volumes"], "Semantic anchor outside volume")
    for r in pages:
        require(r["physical_leaf"] is None, "Do not guess original folio numbers")
    require(not any(root.rglob("*.pdf")), "External source PDF must not appear in Git payload")
    print(json.dumps({"verified": True, "pages": len(pages), "typed_sections": len(sections),
                      "manual_anchors": len(anchors["anchors"])}, ensure_ascii=False))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("build")
    for flag in ("asset-root", "ocr", "anchors", "out"):
        b.add_argument("--" + flag, type=Path, required=True)
    s = sub.add_parser("search")
    s.add_argument("index", type=Path)
    s.add_argument("query")
    s.add_argument("--field", choices=("all", "functions", "roles", "citations", "title"), default="all")
    s.add_argument("--limit", type=int, default=20)
    sub.add_parser("check").add_argument("index", type=Path)
    args = p.parse_args()
    {"build": ingest, "search": search, "check": check}[args.cmd](args)
