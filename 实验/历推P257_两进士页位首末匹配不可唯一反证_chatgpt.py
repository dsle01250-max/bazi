#!/usr/bin/env python3
"""P257: Falsify uniqueness of P256 Jinshi scan-side inference.
These are *synthetic* catalogue-error controls, NOT claims about a manuscript.
"""
BASE_COUNT=113
BASE_IDX={"first_kong":1,"first_zilu":2,"first_yan":3,
          "B_jinshi":98,"juren":99,"A_jinshi":100,"nashu":101,"last_zhang":113}

def slot(n):
    assert 1<=n<=114
    return (193,"L") if n==1 else (193+n//2,"R" if n%2==0 else "L")

# A documented missing '子产' (+1 before target) can coexist with a separate
# omitted catalogue record and a separate duplicate, without changing total 114.
# In each control, the additional +1 and -1 are placed outside the B--juren--A
# adjacency and after the first 3 known chart identities.
SCENARIOS={
  "H0-only-子产-omitted": (+1,0),
  "H1-extra-omission-before-target-and-duplicate-after": (+2,-1),
  "H2-duplicate-before-target-and-extra-omission-after": (0,+1),
}
print("P257 conditional catalogue error models; no target original image has been seen")
for name,(prefix,postfix) in SCENARIOS.items():
    assert prefix+postfix==1
    indices={name:base+ (0 if name.startswith("first_") else (prefix if name!="last_zhang" else prefix+postfix)) for name,base in BASE_IDX.items()}
    assert all(slot(indices[k])==s for k,s in [("first_kong",(193,"L")),("first_zilu",(194,"R")),("first_yan",(194,"L")),("last_zhang",(250,"R"))])
    assert indices["juren"]==indices["B_jinshi"]+1
    assert indices["A_jinshi"]==indices["juren"]+1
    assert indices["nashu"]==indices["A_jinshi"]+1
    assert BASE_COUNT + prefix + postfix == 114
    print(name, "B",slot(indices["B_jinshi"]),"Juren",slot(indices["juren"]),"A",slot(indices["A_jinshi"]),"end",slot(indices["last_zhang"]))
assert len({slot(BASE_IDX["A_jinshi"]+v[0]) for v in SCENARIOS.values()})==3
print("E1 PASS: three internally consistent catalogue histories produce same book-end anchors but DIFFERENT Jinshi halves")
print("P256 242-L / 243-L is UNIQUE ONLY IF '子产' is the sole omission/duplicate discrepancy")
print("S1_JINSHI_A=0, S1_JINSHI_B=0, E3_BIRTH=0, E4_FULL=0, E5_LINEAGE=OPEN")
