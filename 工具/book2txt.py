#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
book2txt.py — 把书拆成「分章纯文本」，供历法研究的本地 agent 按章读取。
自动识别两种输入：
  · 真二进制 epub (zip)        → 用 ebooklib 解包（你本地的《彝族天文学史》等走这条）
  · 已是文本/markdown 的文件   → 按 `# ` 一级标题切分（项目里被误名为 .epub 的两本走这条）

用法:
    python3 book2txt.py <书文件> <输出目录> [--prefix ch] [--ocr-note]
输出:
    <输出目录>/ch001.txt ...   每章一份
    <输出目录>/_目录.md        章号→标题+字数，做导航
依赖（仅真 epub 需要）: pip install ebooklib beautifulsoup4 lxml
"""
import argparse, os, re, sys, zipfile

OCR_HINT = (
    "<!-- OCR 校订提醒：本书文本层中『彝』字常误识为 拓/舞/醚/珊/二/状/反/莱/葬/磊 等；"
    "引原文前须人工校订，不可直接复制本文件作引文。 -->\n\n"
)

def norm(text: str) -> str:
    text = re.sub(r"[ \t\u00a0\u3000]+", " ", text)
    text = re.sub(r" *\n *", "\n", text)
    text = re.sub(r"\n{3,}", "\n\n", text).strip()
    return text

def split_markdown(path):
    """已是文本：按 ^# 一级标题切分，返回 [(title, body), ...]"""
    raw = open(path, encoding="utf-8", errors="replace").read()
    parts = re.split(r"(?m)^#\s+(.+)$", raw)   # [前言, 标题1, 正文1, 标题2, 正文2, ...]
    chapters = []
    # parts[0] 是首个标题前的内容，通常是空或 BOM，丢弃
    for i in range(1, len(parts), 2):
        title = parts[i].strip()
        body = norm(parts[i + 1]) if i + 1 < len(parts) else ""
        if len(body) >= 20:        # 跳过「简介/目录/版权」这类空壳节
            chapters.append((title[:60], body))
    return chapters

def split_epub(path):
    """真 epub：ebooklib 解包"""
    import ebooklib
    from ebooklib import epub
    from bs4 import BeautifulSoup
    book = epub.read_epub(path)
    chapters = []
    for item in book.get_items_of_type(ebooklib.ITEM_DOCUMENT):
        html = item.get_content().decode("utf-8", errors="replace")
        soup = BeautifulSoup(html, "lxml")
        for t in soup(["script", "style", "nav", "head"]):
            t.decompose()
        for t in soup.find_all(["p", "div", "br", "h1", "h2", "h3", "h4", "li", "tr"]):
            t.append("\n")
        text = norm(soup.get_text())
        if len(text) < 20:
            continue
        h = soup.find(["h1", "h2", "h3", "title"])
        title = (h.get_text(strip=True)[:60] if h and h.get_text(strip=True) else "(无标题)")
        chapters.append((title, text))
    return chapters

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("book_path")
    ap.add_argument("out_dir")
    ap.add_argument("--prefix", default="ch")
    ap.add_argument("--ocr-note", action="store_true")
    a = ap.parse_args()

    if not os.path.isfile(a.book_path):
        sys.exit(f"找不到文件: {a.book_path}")
    os.makedirs(a.out_dir, exist_ok=True)

    if zipfile.is_zipfile(a.book_path):
        kind, chapters = "epub(zip)", split_epub(a.book_path)
    else:
        kind, chapters = "text/markdown", split_markdown(a.book_path)

    toc = [f"# 目录导航 — {os.path.basename(a.book_path)}（识别为 {kind}）\n"]
    for n, (title, body) in enumerate(chapters, 1):
        fname = f"{a.prefix}{n:03d}.txt"
        out = (OCR_HINT if a.ocr_note else "") + f"# {title}\n\n" + body + "\n"
        open(os.path.join(a.out_dir, fname), "w", encoding="utf-8").write(out)
        toc.append(f"- `{fname}` — {title}（约 {len(body)} 字）")
    open(os.path.join(a.out_dir, "_目录.md"), "w", encoding="utf-8").write("\n".join(toc) + "\n")
    print(f"完成：{kind}，{len(chapters)} 章 → {a.out_dir}/（外加 _目录.md）")

if __name__ == "__main__":
    main()
