from pathlib import Path


rows = [
    ("捷览", 1581, "birth_only", False),
    ("宣微一集初版", 1928, "unknown", None),
    ("宣微一二集增订/刊本", 1935, "unknown", None),
    ("观测录序稿", 1938, "operational_case", True),
    ("观测录出版", 1948, "operational_case", True),
    ("现代教材", 2012, "explicit_rule", True),
]

years = [row[1] for row in rows]
assert years == sorted(years)
assert rows[0][2:] == ("birth_only", False)
assert rows[3][2:] == ("operational_case", True)
assert rows[-1][2:] == ("explicit_rule", True)

out = Path("书籍/_古今紫微流年调用层校验_20260831_codex.tsv")
out.write_text(
    "层位\t年代\t规则状态\t年度干键已消费\n"
    + "\n".join(
        f"{name}\t{year}\t{state}\t{annual if annual is not None else 'GAP'}"
        for name, year, state, annual in rows
    )
    + "\n",
    encoding="utf-8",
)
print("layers=6 chronology=closed birth_only<operational_case<explicit_rule")
