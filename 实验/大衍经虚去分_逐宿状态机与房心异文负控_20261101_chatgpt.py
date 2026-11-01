#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历法推理27：唐《大衍历》经虚去分逐宿状态机、严格有理数负控、黄道版本异文。
Python>=3.9 stdlib only; reuses already frozen day24 numeric experiment in same directory.
The equivalence is conditional on the explicit Xu9/full-28-width interpretation.
No modern star positions; do not select parameters by historical output matching.
"""
from __future__ import annotations
from fractions import Fraction as F
from pathlib import Path
import importlib.util
import random

D,S=3040,1110343
K=F(4441519,4)
XU=F(3119,12160)
P=K/D
ORDER=list("斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸角亢氐房心尾箕")
BASE=[26,8,12,10,17,16,9,16,12,14,11,17,1,10,
      33,3,15,7,18,18,17,12,9,15,5,5,18,11]
WIDTHS=[F(v) for v in BASE]
WIDTHS[3]+=XU
assert len(ORDER)==28 and sum(WIDTHS)==P
XU_START=3
XU_NINE=F(55)
TICKS=F(1,12160)

def locate(global_degree:F)->tuple[int,F]:
    """Half-open interval convention: exact end of mansion goes to next."""
    residue=global_degree % P
    for i,width in enumerate(WIDTHS):
        if residue<width:
            return i,residue
        residue-=width
    raise AssertionError("position outside complete circle")

def modulo_reference(arc:F)->tuple[int,F]:
    return locate(XU_NINE + arc)

def ancient_walk(arc:F)->tuple[int,F,int]:
    """Explicit stepper: when crossing Xu, count virtual fraction ONCE.
    Do not invoke whole-circle modulo of an already converted global position.
    """
    left=arc%P
    i=XU_START
    position=F(9)
    number_of_xu_crossings=0
    for _ in range(30):
        available=F(BASE[i])-position
        if i==XU_START:
            available+=XU
        if left<available:
            return i,position+left,number_of_xu_crossings
        left-=available
        if i==XU_START:
            number_of_xu_crossings+=1
        i=(i+1)%28
        position=F(0)
    raise AssertionError("mansion traversal did not converge")

def accum_arc(n:int)->F:
    return F((n*S)%K,D)

def compare_huangdao_versions():
    """Frozen day24 experiment; NOT a source for calibrating current algorithm."""
    source=Path(__file__).resolve().parent/"大衍历_全28宿_虚分与斗十斗九半_20261101_chatgpt.py"
    spec=importlib.util.spec_from_file_location("dayan24_frozen",source)
    if spec is None or spec.loader is None:
        raise FileNotFoundError(source)
    old=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(old)
    new_tang_target=old.YELLOW
    siku_target=list(new_tang_target)
    siku_target[ORDER.index("房")]=5.75
    siku_target[ORDER.index("心")]=4.0
    def score_with(winter_dou,target):
        pred,_,_,_=old.run(float(winter_dou),True)
        wrong=[ORDER[i] for i,p in enumerate(pred) if round(4*p)/4!=target[i]]
        return 28-len(wrong),wrong
    raw=modulo_reference(accum_arc(96961740))
    assert ORDER[raw[0]]=="斗"
    true_zero=raw[1]
    for label,dou in [("新唐积日原始位置",true_zero),("唐斗十",F(10)),("元后出斗九半",F(19,2))]:
        normal=score_with(dou,new_tang_target)
        siku=score_with(dou,siku_target)
        print(label,"新唐目标",normal,"四库电子转录目标",siku)
    assert score_with(true_zero,new_tang_target)[0]==25
    assert score_with(true_zero,siku_target)[0]==23
    assert score_with(F(10),new_tang_target)==(27,["娄"])
    assert score_with(F(10),siku_target)==(25,["娄","房","心"])
    assert score_with(F(19,2),new_tang_target)==(28,[])
    assert score_with(F(19,2),siku_target)==(26,["房","心"])
    assert abs(sum(siku_target)-sum(new_tang_target))<1e-10

def main():
    values=[F(0),F(1),F(1)+XU-TICKS,F(1)+XU,
            F(1)+XU+TICKS,P-TICKS,P,P+XU]
    values += [F(k,120) for k in range(-200,200)]
    values += [accum_arc(n) for n in
               (96661740,96961740,97961740,96961741,96960740)]
    rng=random.Random(27)
    values += [F(rng.randrange(0,int(P*12160)),12160)
               for _ in range(10000)]
    assert len(values)==10413
    for r in values:
        i,inner,crossings=ancient_walk(r)
        assert (i,inner)==modulo_reference(r),(r,ancient_walk(r),modulo_reference(r))
        assert crossings<=1
    print("PASS stepper==mod P on",len(values),"strict rational inputs")
    for r in (F(0),F(1),F(1)+XU,accum_arc(96961740)):
        i,x,crosses=ancient_walk(r)
        wrong=locate(XU_NINE+r-XU)
        print("  arc",round(float(r),8),
              "correct",ORDER[i],round(float(x),8),"crossesXu",crosses,
              "unjustified_extra_subtraction",ORDER[wrong[0]],round(float(wrong[1]),8))
    i,inner,_=ancient_walk(accum_arc(96961740))
    assert ORDER[i]=="斗" and abs(float(inner)-10.484457236842106)<1e-11
    assert ancient_walk(F(1)+XU)[:2]==(ORDER.index("危"),F(0))
    assert ancient_walk(F(0))[:2]==(XU_START,F(9))
    compare_huangdao_versions()
    print("PASS: no extra virtual subtraction, distinct mansion-table witnesses kept.")

if __name__=="__main__":
    main()
