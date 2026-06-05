#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
pdf_ocr.py —— 扫描版 PDF 的 OCR（fitz 渲染 + rapidocr），生成带页标的粗文本，断点续跑。
用途：把无文本层的扫描古籍（如《殷历谱》1940 影印）转成**可检索粗文本**做索引；
准确引文仍须对页图视觉精读/人工校订（OCR ~85%，1940 糊扫不可直接作引文）。

用法：
  python pdf_ocr.py --pdf "<path>" --out "书籍/<名>/_OCR粗文本.txt" [--zoom 2.3] [--start 1] [--end N]
机制：逐页 fitz 渲染→rapidocr→写 per-page 到 <out>.pages/pNNN.txt（已存在则跳过=续跑）；
     收尾把 per-page 合并为 <out>，每页前置 "=== pNNN ===" 页标。
依赖：PyMuPDF(fitz) + rapidocr_onnxruntime + pillow + numpy。
守 §4：输出标注「未校订粗稿，引文须对原图校」。
"""
import argparse, os, sys, glob, time

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pdf", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--zoom", type=float, default=2.3)
    ap.add_argument("--start", type=int, default=1)     # 1-based PDF 页
    ap.add_argument("--end", type=int, default=0)        # 0=到末页
    args = ap.parse_args()

    import fitz, numpy as np
    from rapidocr_onnxruntime import RapidOCR
    sys.stdout.reconfigure(encoding="utf-8")

    doc = fitz.open(args.pdf)
    n = doc.page_count
    end = args.end or n
    pages_dir = args.out + ".pages"
    os.makedirs(pages_dir, exist_ok=True)
    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    ocr = RapidOCR()
    mat = fitz.Matrix(args.zoom, args.zoom)

    t0 = time.time()
    for i in range(args.start - 1, end):
        pp = os.path.join(pages_dir, f"p{i+1:04d}.txt")
        if os.path.exists(pp):
            continue
        pix = doc[i].get_pixmap(matrix=mat)
        img = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width, pix.n)
        if pix.n == 4:
            img = img[:, :, :3]
        res, _ = ocr(img)
        txt = "\n".join(line[1] for line in res) if res else ""
        with open(pp, "w", encoding="utf-8") as f:
            f.write(txt)
        if (i + 1) % 10 == 0:
            el = time.time() - t0
            print(f"  …p{i+1}/{end}  ({el:.0f}s, {el/max(1,i+2-args.start):.1f}s/p)", flush=True)

    # 合并
    header = ("<!-- 未校订 OCR 粗稿（rapidocr，扫描古籍 ~85%）。仅供检索定位；"
              "引原文必须对页图视觉精读/人工校订，不可直接复制本文件作引文。-->\n\n")
    with open(args.out, "w", encoding="utf-8") as out:
        out.write(header)
        for pp in sorted(glob.glob(os.path.join(pages_dir, "p*.txt"))):
            num = os.path.basename(pp)[1:-4]
            out.write(f"\n=== p{num} ===\n")
            out.write(open(pp, encoding="utf-8").read())
            out.write("\n")
    print(f"DONE → {args.out}  ({end-args.start+1} 页, {time.time()-t0:.0f}s)", flush=True)

if __name__ == "__main__":
    main()
