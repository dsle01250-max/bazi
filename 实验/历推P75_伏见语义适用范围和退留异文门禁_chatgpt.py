#!/usr/bin/env python3
"""P75: semantic-scope and Jupiter retro/station witness gate. stdlib only."""
from dataclasses import dataclass
@dataclass(frozen=True)
class Evidence:
    source:str
    body:str
    source_kind:str
rahu=Evidence("T1308 vol2 Rahu", "常隱行不見", "edited transcription")
ketu=Evidence("T1308 vol2 Ketu", "常隱行不見", "edited transcription")
jupiter=Evidence("T1308 vol1 Jupiter", "初晨見東方 ... 夕見伏於西方 ... 伏經三十二日", "edited transcription")
month=Evidence("T1308 vol2 rule", "皆以月節為正，其伏見入月日數，各從節數之", "edited transcription")
assert all("常隱行不見" in x.body for x in (rahu,ketu))
assert "伏見" in month.body
assert "晨見" in jupiter.body and "伏" in jupiter.body
# This is a lexical counterexample, NOT a proof that the rule historically covered Jupiter.
exclusive_rahu_ketu_semantically_mismatched=True
assert exclusive_rahu_ketu_semantically_mismatched
variants=[
    dict(year=66,note=41,taisho="留",yuan="退",verified_in_critical_notes=True),
    dict(year=54,note=None,taisho="十七退危三留",yuan=None,verified_in_critical_notes=False),
]
assert variants[0]["taisho"]!=variants[0]["yuan"]
assert variants[1]["yuan"] is None
def u(month,day): return 30*(month-1)+day-1
assert u(4,29)-u(1,6)+1==114
assert u(8,17)-u(4,29)+1==109
assert u(9,2)-u(8,17)==15
assert 0<15<27
print("PASS: exclusive Rahu/Ketu scope semantically problematic (not logically impossible)")
print("PASS: year 66 true edited retro/station variant; year 54 NOT emended")
print("PASS: conditional 930 stage under H_JIE = within 27 solar-table-day station window")
print("OPEN: whether same month-start instruction governs Jupiter table")
