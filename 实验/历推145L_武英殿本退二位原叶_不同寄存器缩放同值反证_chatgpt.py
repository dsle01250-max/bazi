#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推145L｜武英殿本卷77可见书影“各退二位”，与H1候选的寄存器尺度反证
E2 image-leaf evidence:
PDF image page 7, LEFT-HAND LEAF, 1916 commercial facsimile of Qing Qianlong
Wuyingdian edition, NLC / Eisei Bunko copy:
https://commons.wikimedia.org/w/index.php?page=7&title=File:NLC016-HWRB201817020-1836_%E5%AE%8B%E5%8F%B2_%E5%9B%9B%E7%99%BE%E4%B9%9D%E5%8D%81%E5%85%AD%E5%8D%B7%E7%9B%AE%E9%8C%84%E4%B8%89%E5%8D%B7_%E7%AC%AC17%E5%86%8A.pdf
Visual verification: 求朏朒積者各退二位在盈初縮末以三百六十六而一
(古卷77纸叶/版心叶号尚未判定；PDF page counter is 1-based).
Independent manuscript original and CADAL 四库 scan target leaves NOT READ.
Source for electron text alternate '进': https://m.donglishuzhai.net/chapter/4912.html

Do not conflate visually checked edition with Yuan original. Do NOT fit 1097/1103.
"""
from fractions import Fraction as F

D=F(12030)
A=F(88)+F(10958,D)
B=F(93)+F(8552,D)
assert A+B==F(182)+F(7480,D)
EARLY_DIVISOR=F(366)
LATE_DIVISOR=F(407)

def P(x,limit):
    assert 0 <= x <= limit
    return x*(2*limit-x)

def H1_advance_two_places(x,limit,divisor):
    # conditional: input P is already normalized, "进二位" = *100
    return F(100)*P(x,limit)/divisor

def R_scaled_then_retreat(x,limit,divisor,raw_scale):
    # Wuyingdian print reads 退; literal /100 on *UNDETERMINED* raw register R.
    raw=raw_scale*P(x,limit)
    return raw/F(100)/divisor

# Counterexample to an invalid inference:
# "退二位" is not automatically 10,000x weaker when the register scales differ.
# Both operands could each carry *100 scale, product raw has *10,000.
for x,L,q in ((F(1),A,EARLY_DIVISOR),(F(10),A,EARLY_DIVISOR),
              (A,A,EARLY_DIVISOR),(B,B,LATE_DIVISOR)):
    assert H1_advance_two_places(x,L,q)==R_scaled_then_retreat(x,L,q,10000)
    assert H1_advance_two_places(x,L,q)/R_scaled_then_retreat(x,L,q,1)==10000

# The exact scale needed for any candidate S=100P/q via "退二位" is 10^4.
# This demonstrates underidentification, not that the ancient software used 10^4.
def necessary_raw_scale_for_H1():
    x=F(21)
    return H1_advance_two_places(x,A,EARLY_DIVISOR)*EARLY_DIVISOR*100/P(x,A)
assert necessary_raw_scale_for_H1()==10000

if __name__=="__main__":
    print("PASS Wuyingdian '退二位' historical-text witness explicitly recorded.")
    print("H1 at A peak",float(H1_advance_two_places(A,A,EARLY_DIVISOR)),
          "same result by raw 10000*P then retreat two places",
          float(R_scaled_then_retreat(A,A,EARLY_DIVISOR,10000)))
    print("Truly SAME raw register gives 10000x difference",
          float(H1_advance_two_places(A,A,EARLY_DIVISOR)
             /R_scaled_then_retreat(A,A,EARLY_DIVISOR,1)))
    print("NEEDED raw register factor for exact equivalence",necessary_raw_scale_for_H1())
    print("This is a necessary/sufficient algebraic alternative, NOT verified ancient register.")
    print("DAY27 1116/1790 still UNREAD; CADAL target folio still UNREAD.")
