#!/usr/bin/env python3
# coding: utf-8
"""P158 Taiyi three-layer inverse reconstruction and no-pseudoreplication gate.

Evidence grades: E1 finite algebra and E2 electronically transcribed rules.
NOT proof of historical original glyphs, actual birth dates, E3 or transmission.
Run: python3 实验/历推P158_太乙三层逆排_二解与唯一解_证据门禁_chatgpt.py
"""
from __future__ import annotations
from collections import Counter, defaultdict
from dataclasses import dataclass
from itertools import product
import unittest

ZHI = "子丑寅卯辰巳午未申酉戌亥"
HOUSES = ("命宫","兄弟","妻妾","男女","财帛","田宅",
          "官禄","婢仆","疾厄","福德","相貌","父母")
def q(v: int) -> int: return v % 12
def branch(glyph: str) -> int:
    if glyph not in ZHI: raise ValueError("require a BRANCH, not a stem/OCR glyph")
    return ZHI.index(glyph)

@dataclass(frozen=True)
class Context:
    y: int
    d: int
    sigma: int
    polarity_anchor: str
    calendar_adapter: str
    earth_orientation: str
    source_id: str
    def __post_init__(self):
        if not (0 <= self.y < 12 and 0 <= self.d < 12):
            raise ValueError("year/day branch must be integer index 0..11")
        if self.sigma not in (-1,1): raise ValueError("direction +/-1")
        if self.polarity_anchor not in ("YEAR_STEM","DAY_STEM"):
            raise ValueError("explicit year/day stem policy required")
        if self.calendar_adapter not in ("SYMBOLIC_BRANCH_ONLY","HISTORICALLY_VERIFIED"):
            raise ValueError("calendar policy must be named")
        if self.earth_orientation != "ZHI_FORWARD":
            raise ValueError("unsupported original orientation")
        if not self.source_id: raise ValueError("source id required")
    @property
    def symbolic_only(self) -> bool:
        return self.calendar_adapter == "SYMBOLIC_BRANCH_ONLY"

def heaven(m: int,h: int,x: int) -> int:
    return q(m+h-x)
def sky_constant(m: int,h: int) -> int:
    return q(m+h)
def house_positions(ming: int) -> tuple[tuple[str,int],...]:
    return tuple((name,q(ming+i)) for i,name in enumerate(HOUSES))

def forward_T(ctx: Context,m: int,h: int) -> tuple[int,int]:
    return q(ctx.y+ctx.sigma*(h-m)),q(ctx.y+ctx.sigma*(ctx.d-m))
def forward_G(ctx: Context,m: int,h: int) -> tuple[int,int]:
    return q(m+ctx.sigma*(h-ctx.y)),q(ctx.d-ctx.sigma*(h-m))

def inverse_T(ctx: Context,ming: int,shen: int,c: int|None=None):
    """For fixed year/day branches and direction, (M,S) determines (m,h)."""
    m=q(ctx.d-ctx.sigma*(shen-ctx.y))
    h=q(m+ctx.sigma*(ming-ctx.y))
    if c is not None and sky_constant(m,h)!=c:return ()
    return ((m,h),) if forward_T(ctx,m,h)==(ming,shen) else ()

def inverse_G(ctx: Context,ming: int,shen: int,c: int|None=None):
    """Return all symbolic witnesses; 2, 12 or 0, never fabricate a unique one."""
    y,d,s=ctx.y,ctx.d,ctx.sigma
    if s == 1:
        required_c=q(ming+y)
        if c is not None and c!=required_c:return ()
        rhs=q(required_c+shen-d)  # 2*m = c + S - d (mod 12)
        if rhs % 2:return ()
        ms=(rhs//2,q(rhs//2+6))
        candidates=((m,q(required_c-m)) for m in ms)
    else:
        if q(ming+shen-y-d)!=0:return ()
        if c is None:
            # Only m-h fixed; every m chooses one h.
            candidates=((m,q(m+y-ming)) for m in range(12))
        else:
            rhs=q(c+ming-y)  # 2*m = C + M - y (mod 12)
            if rhs%2:return ()
            ms=(rhs//2,q(rhs//2+6))
            candidates=((m,q(c-m)) for m in ms)
    return tuple(sorted((m,h) for m,h in candidates
                        if forward_G(ctx,m,h)==(ming,shen)
                        and (c is None or sky_constant(m,h)==c)))

def classify(ctx: Context,fn,with_sky: bool):
    groups=defaultdict(list)
    for m,h in product(range(12),repeat=2):
        M,S=fn(ctx,m,h)
        key=(sky_constant(m,h),M,S) if with_sky else (M,S)
        groups[key].append((m,h))
    return len(groups), dict(Counter(len(a) for a in groups.values()))

class Tests(unittest.TestCase):
    def setUp(self):
        self.ct = Context(4,7,1,"DAY_STEM","SYMBOLIC_BRANCH_ONLY",
                          "ZHI_FORWARD","G698_PUBLIC_TRAINING")
    def test_heaven_five_original_text_examples(self):
        pairs={"寅":"巳","丑":"午","子":"未","亥":"申","卯":"辰"}
        for e,t in pairs.items():
            self.assertEqual(heaven(5,2,branch(e)),branch(t))
        self.assertEqual(len({tuple(heaven(m,h,x) for x in range(12))
                              for m,h in product(range(12),repeat=2)}),12)
    def test_house_labels_represent_one_parameter(self):
        locations=house_positions(branch("未"))
        self.assertEqual([ZHI[i] for _,i in locations],
                         list("未申酉戌亥子丑寅卯辰巳午"))
        self.assertEqual(len({house_positions(m) for m in range(12)}),12)
    def test_exact_histograms(self):
        for sign in (+1,-1):
            ctx=Context(4,7,sign,"DAY_STEM","SYMBOLIC_BRANCH_ONLY",
                        "ZHI_FORWARD","G698_PUBLIC_TRAINING")
            self.assertEqual(classify(ctx,forward_T,False),(144,{1:144}))
            self.assertEqual(classify(ctx,forward_T,True),(144,{1:144}))
            self.assertEqual(classify(ctx,forward_G,False),
                             (72,{2:72}) if sign==1 else (12,{12:12}))
            self.assertEqual(classify(ctx,forward_G,True),(72,{2:72}))
    def test_inverse_all_41472_fixed_inputs(self):
        n=0
        for sign in (+1,-1):
          for y,d,m,h in product(range(12),repeat=4):
            ctx=Context(y,d,sign,"DAY_STEM","SYMBOLIC_BRANCH_ONLY",
                        "ZHI_FORWARD","E1_ENUMERATION")
            c=sky_constant(m,h)
            Mt,St=forward_T(ctx,m,h)
            Mg,Sg=forward_G(ctx,m,h)
            self.assertEqual(inverse_T(ctx,Mt,St),((m,h),))
            self.assertEqual(inverse_T(ctx,Mt,St,c),((m,h),))
            gi=inverse_G(ctx,Mg,Sg)
            self.assertIn((m,h),gi)
            self.assertEqual(len(gi),2 if sign==1 else 12)
            gh=inverse_G(ctx,Mg,Sg,c)
            self.assertEqual(len(gh),2)
            self.assertEqual(gh,tuple(sorted(((m,h),(q(m+6),q(h+6))))))
            n+=1
        self.assertEqual(n,41472)
    def test_T_rejects_inconsistent_sky(self):
        ctx=Context(4,7,-1,"DAY_STEM","SYMBOLIC_BRANCH_ONLY",
                    "ZHI_FORWARD","G698_PUBLIC_TRAINING")
        self.assertEqual(inverse_G(ctx,7,4,7),((5,2),(11,8)))
        self.assertEqual(inverse_T(ctx,7,4),((7,4),))
        self.assertEqual(inverse_T(ctx,7,4,7),())
        self.assertEqual(sky_constant(7,4),11)
    def test_evidence_gate_and_invalid_glyph(self):
        with self.assertRaises(ValueError):branch("己") # stem/OCR error
        with self.assertRaises(ValueError):
            Context(4,7,-1,"UNKNOWN","SYMBOLIC_BRANCH_ONLY",
                    "ZHI_FORWARD","G698")
        with self.assertRaises(ValueError):
            Context(4,7,-1,"DAY_STEM","UNKNOWN",
                    "ZHI_FORWARD","G698")
        with self.assertRaises(ValueError):
            Context(4,7,-1,"DAY_STEM","SYMBOLIC_BRANCH_ONLY",
                    "UNKNOWN","G698")

if __name__=="__main__":
    unittest.main(verbosity=2)
