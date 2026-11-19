#!/usr/bin/env python3
"""P73: catalog witness differentiation and J/Z/Q typing."""
from dataclasses import dataclass
@dataclass(frozen=True)
class Witness:
    name: str
    catalog: str
    year: int | None
w=[
 Witness("Shimoura-NIJL","BID100228807 13-471 シ060039002",None),
 Witness("Kyoto-1673-CiNii","BB0654866X Q||59 196082BH",1673),
 Witness("Kyoto-Kaido-Kyowa","rb00015429 藏/16/ヒ/2",1801),
 Witness("Sakai-photo-index","6117-4",1122),
]
assert len({x.catalog for x in w})==len(w)
assert w[1].catalog!=w[2].catalog
j_to_z={("雨水",1):"雙魚",("春分",3):"白羊"}
assert j_to_z[("雨水",1)]=="雙魚"
assert j_to_z[("春分",3)]=="白羊"
q_origin_known=False
assert not q_origin_known
print("PASS: separate witnesses, explicit J→Z anchors, Q absolute epoch remains OPEN")
