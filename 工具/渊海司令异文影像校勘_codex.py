from __future__ import annotations

import csv
import hashlib
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCAN_DIR = ROOT / "书籍/渊海子平（全本）/影像校勘_20260830_codex"
OUT = ROOT / "书籍/_渊海司令异文校勘_20260830_codex.tsv"

SOURCES = {
    "NLC_薛注渊海子平卷一.pdf": (
        6429274,
        "FCA66E109AAE987A5A04DC623E5168680D227542E13B56CDD7C39B62E55B605F",
        "版系A",
        "PDF52-53；内叶34-35",
    ),
    "NTL_评注渊海子平卷一.pdf": (
        90837030,
        "664BCCD1EA4706C609DF8EA6CD69A4565DB97DC277E876FC22EB125EA41DCC9F",
        "版系A",
        "PDF52-53；与NLC薛注同版式同文本，不另计独立见证",
    ),
    "NLC_增补渊海子平音义评注.pdf": (
        13474114,
        "BEC8B389191895F7D95E194B8F4F6D1E2ADE15F8A97B0D9751BF65DDF593995E",
        "版系B",
        "PDF32暗藏总诀；PDF33又论节气歌",
    ),
}

ROWS = (
    ("惊蛰", "乙木未用事", "乙未正相当", "乙木未用事/乙木正相当", "乙未正相当", "否", "乙未可理解为乙木之讹或省字，但两句仍不给完整日界"),
    ("芒种", "中停七日土高张", "中停七日土高张", "中停七日火高张", "土高张", "否", "纠正火/土可改主气，却不能补出本月全部边界"),
    ("夏至", "丙丁火旺有土张", "丙丁火旺有土张", "丙丁火旺有主张", "有土张", "否", "主/土属转录问题；原句仍无可执行日数"),
    ("小雪", "八日甲木又芬芳", "八日甲木又芬芳", "八日甲水又芬芳", "甲木", "是但不影响闭合", "亥月本已可由7癸+15壬+8甲闭合"),
    ("白露", "八日辛兮祇独行", "八日辛兮祇独行", "八日辛兮只独行", "祇/只", "否", "正俗字差异，不改变算法"),
    ("大寒", "大寒十日己土胜", "大寒十日己土胜", "大寒十日己土黄", "胜/黄", "否", "可校正文句，但丑月合计仍只有25日"),
)


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest().upper()


def validate() -> None:
    present = 0
    for name, (size, expected_hash, _, _) in SOURCES.items():
        path = SCAN_DIR / name
        if path.is_file():
            present += 1
            assert path.stat().st_size == size, name
            assert sha256(path) == expected_hash, name
    # 仓库只保存关键页；完整PDF可按来源清单下载后接受同一哈希校验。
    assert present in (0, len(SOURCES)), "扫描PDF必须全有或全无，不能混用残缺缓存"
    key_pages = SCAN_DIR / "关键页"
    assert len(list(key_pages.glob("*.jpg"))) == 6
    # 两文件同版式只能合并为一个版系；第三文件构成第二版系。
    assert len({item[2] for item in SOURCES.values()}) == 2
    # 异文校正不能把九个不闭合月份改写成完整30日表。
    assert sum(row[5] == "是但不影响闭合" for row in ROWS) == 1


def main() -> None:
    validate()
    with OUT.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
        writer.writerow(("节令", "版系A影像", "版系B影像", "本地电子文本", "校勘裁决", "能否补足月表", "功能判定"))
        writer.writerows(ROWS)
    print(f"source_files={len(SOURCES)} witness_families=2 variants={len(ROWS)} closes_missing_months=0")


if __name__ == "__main__":
    main()
