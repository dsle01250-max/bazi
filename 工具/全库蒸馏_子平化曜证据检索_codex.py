#!/usr/bin/env python3
"""Search every authoritative distillation unit for Zi-ping and transformation evidence."""

from __future__ import annotations

import csv
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
BOOKS = ROOT / "书籍"
MATRIX = BOOKS / "_蒸馏覆盖矩阵_20260830_codex.tsv"
OUT = BOOKS / "_全库蒸馏_子平化曜证据命中_20260830_codex.tsv"

CATEGORIES = {
    "子平核心": r"徐子平|子平法|子平术|子平|日主|日元|月令|月建|用神|格局|十神|四柱|八字",
    "禄命前史": r"禄命|祿命|三命|纳音|納音|年本|年命|胎元|命书|命書|珞琭子|李虚中|李虛中",
    "十干化曜": r"十干化曜|十干变曜|十干變曜|变曜|變曜|化曜|管库星|管庫星|天禄|天祿|天暗|天福|天耗|天荫|天蔭|天贵|天貴|天刑|天印|天囚|天权|天權",
    "星命功能桥": r"事项主星|事項主星|主星|宫主|宮主|度主|飞配|飛配|年主|时间主星|時間主星|significator|lord of|Lot of|lots|七政四余|七政四餘|七曜|九曜|十曜",
    "干支角色路由": r"年干.*(?:配|化|变|變|主)|天干.*(?:配|化|变|變|主)|干化|财官印|財官印|官印食比|五运六气|五運六氣|十神通变|十神通變|五虎遁|五鼠遁",
    "功能隐藏背景": r"禁占|禁断|禁斷|私习天文|私習天文|天文禁|占天|谶纬|讖緯|妖言|犯禁|死刑|收编|收編|隐藏|隱藏|改写|改寫|重键|重鍵|脱耦合|脫耦合",
    "外传接口": r"希腊|希臘|Dorothe|Carmen|Hellenistic|波斯|阿拉伯|印度|吠陀|宿曜|聿斯|灵台经|靈臺經|七曜攘灾|七曜攘災",
}


def reports_from_matrix() -> list[tuple[str, Path]]:
    items: list[tuple[str, Path]] = []
    with MATRIX.open(encoding="utf-8-sig", newline="") as handle:
        for row in csv.DictReader(handle, delimiter="\t"):
            paths = [p.strip() for p in re.split(r"[|｜；]", row["report_paths"]) if p.strip()]
            for rel in paths:
                path = BOOKS / rel
                if path.exists() and path.suffix.lower() == ".md":
                    items.append((row["unit"], path))
    return items


def context(text: str, start: int, end: int, radius: int = 90) -> str:
    sample = text[max(0, start - radius) : min(len(text), end + radius)]
    return re.sub(r"\s+", " ", sample).strip()


def main() -> None:
    reports = reports_from_matrix()
    rows: list[dict[str, object]] = []
    for unit, path in reports:
        text = path.read_text(encoding="utf-8-sig", errors="replace")
        for category, pattern in CATEGORIES.items():
            matches = list(re.finditer(pattern, text, flags=re.IGNORECASE))
            if not matches:
                continue
            rows.append(
                {
                    "unit": unit,
                    "category": category,
                    "hit_count": len(matches),
                    "matched_terms": "|".join(dict.fromkeys(m.group(0) for m in matches))[:500],
                    "first_context": context(text, matches[0].start(), matches[0].end()),
                    "report": path.relative_to(BOOKS).as_posix(),
                }
            )
    rows.sort(key=lambda row: (str(row["category"]), -int(row["hit_count"]), str(row["unit"])))
    with OUT.open("w", encoding="utf-8-sig", newline="") as handle:
        fields = ["unit", "category", "hit_count", "matched_terms", "first_context", "report"]
        writer = csv.DictWriter(handle, fieldnames=fields, delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)
    units = {unit for unit, _ in reports}
    print(f"units={len(units)} reports={len(reports)} hit_rows={len(rows)} out={OUT}")
    for category in CATEGORIES:
        category_rows = [row for row in rows if row["category"] == category]
        print(f"{category}: units={len(category_rows)} hits={sum(int(row['hit_count']) for row in category_rows)}")


if __name__ == "__main__":
    main()
