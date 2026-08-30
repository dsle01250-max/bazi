#!/usr/bin/env python3
"""Extract four Taiyi/Qimen EPUBs in spine order and index every document."""

from __future__ import annotations

import csv
import re
import zipfile
from pathlib import Path, PurePosixPath
from xml.etree import ElementTree as ET

from bs4 import BeautifulSoup


ROOT = Path(__file__).resolve().parents[1]
BOOKS = ROOT / "书籍"
NAMES = ["太乙秘书", "太乙金镜式经", "奇门遁甲全书", "金函玉镜奇门遁甲秘笈全书"]


def local(tag: str) -> str:
    return tag.rsplit("}", 1)[-1]


def extract(epub: Path) -> tuple[dict[str, str], list[dict[str, object]]]:
    with zipfile.ZipFile(epub) as archive:
        container = ET.fromstring(archive.read("META-INF/container.xml"))
        rootfile = next(elem for elem in container.iter() if local(elem.tag) == "rootfile")
        opf_name = rootfile.attrib["full-path"]
        opf = ET.fromstring(archive.read(opf_name))
        base = PurePosixPath(opf_name).parent
        metadata: dict[str, str] = {}
        for elem in opf.iter():
            key = local(elem.tag)
            if key in {"title", "creator", "language", "publisher", "date", "identifier"} and elem.text:
                metadata.setdefault(key, elem.text.strip())
        manifest = {
            elem.attrib["id"]: elem.attrib
            for elem in opf.iter()
            if local(elem.tag) == "item" and "id" in elem.attrib
        }
        spine = [elem.attrib["idref"] for elem in opf.iter() if local(elem.tag) == "itemref"]
        chapters: list[dict[str, object]] = []
        for order, item_id in enumerate(spine, 1):
            item = manifest.get(item_id, {})
            href = item.get("href", "")
            if not href:
                continue
            member = str(base / PurePosixPath(href))
            try:
                raw = archive.read(member)
            except KeyError:
                continue
            soup = BeautifulSoup(raw, "html.parser")
            for tag in soup(["script", "style"]):
                tag.decompose()
            lines = [re.sub(r"\s+", " ", line).strip() for line in soup.get_text("\n").splitlines()]
            lines = [line for line in lines if line]
            heading = soup.find(["h1", "h2", "h3", "title"])
            title = re.sub(r"\s+", " ", heading.get_text(" ").strip()) if heading else ""
            if not title and lines:
                title = lines[0][:100]
            text = "\n".join(lines)
            chapters.append(
                {
                    "order": order,
                    "item_id": item_id,
                    "href": href,
                    "title": title,
                    "chars": len(text),
                    "text": text,
                }
            )
    return metadata, chapters


def main() -> None:
    for name in NAMES:
        directory = BOOKS / name
        epub = directory / f"{name}.epub"
        metadata, chapters = extract(epub)
        text_out = directory / f"{name}_原文提取_codex.txt"
        index_out = directory / f"{name}_章节索引_20260830_codex.tsv"
        with text_out.open("w", encoding="utf-8") as handle:
            handle.write("# metadata\n")
            for key, value in metadata.items():
                handle.write(f"{key}: {value}\n")
            for chapter in chapters:
                handle.write(
                    f"\n=== ch{chapter['order']:03d} | {chapter['href']} | {chapter['title']} ===\n"
                )
                handle.write(str(chapter["text"]) + "\n")
        with index_out.open("w", encoding="utf-8-sig", newline="") as handle:
            fields = ["order", "item_id", "href", "title", "chars", "preview"]
            writer = csv.DictWriter(handle, fieldnames=fields, delimiter="\t")
            writer.writeheader()
            for chapter in chapters:
                writer.writerow(
                    {
                        **{field: chapter[field] for field in fields if field != "preview"},
                        "preview": re.sub(r"\s+", " ", str(chapter["text"]))[:180],
                    }
                )
        print(
            f"book={name} chapters={len(chapters)} chars={sum(int(c['chars']) for c in chapters)} "
            f"metadata={metadata}"
        )


if __name__ == "__main__":
    main()
