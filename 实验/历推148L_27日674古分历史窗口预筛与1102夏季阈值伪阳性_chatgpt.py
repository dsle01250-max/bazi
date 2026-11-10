#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推148L：冻结第27转日两数的鉴别带，实查1092-1103历算覆盖并排除夏季伪阳性。

E1 conditional numerical model only: epoch from 137L, solar H1 from
138/143L, turning period and two choices from 146L; no new fitted constants.
Exact Fraction arithmetic, Gregorian datetime deliberately NOT used.
Current independent book-image collation:
1892 光绪石印《二十四史》第124册, 宋史77, images have been viewed but
the exact day27 cell has NOT been securely read:
https://commons.wikimedia.org/wiki/File:NLC892-312002017339-363629_二十四史_第124冊.pdf
Ming Chenghua imprint metadata open, target folio not accessible:
https://www.digital.archives.go.jp/file/en/3602569
Only proven image of row27=1116: 1916 facsimile of Qing Wuyingdian, p.14:
https://commons.wikimedia.org/w/index.php?page=14&title=File:NLC016-HWRB201817020-1836_宋史_四百九十六卷目錄三卷_第17冊.pdf
Songshi77 *explicitly* has different spring-after-equinox moon-advance rule:
https://zh.wikisource.org/wiki/宋史/卷077
"""
from fractions import Fraction as F

D=12030
Y=4393880
LUN=355253
TURN=F(3314820389,10000)
A=F(88)+F(10958,D)
B=F(93)+F(8552,D)
HALF=A+B
AUTUMN_GATE=F(3*D,4)
DIFFERENCE=674

def mean_for(year,k):
    winter=(5944808+(year-1092)+1)*Y
    mean=winter-winter%LUN+k*LUN
    return winter,mean

def moon_day27(mean):
    phase=F(mean)%TURN
    day=int(phase//D)+1
    if day!=27:return None
    u=(phase%D)/D
    return -(F(1116)-F(1116)*u)

def H1_full_season(x):
    """Entire solstice-to-solstice piecewise extension of UNPROVEN 143L H1.
    It is deliberately not promoted to verified history.
    """
    if not -HALF <= x <= HALF:raise ValueError(x)
    if x<0:
        t=HALF+x
        if t<=B: v,lim,q=t,B,407
        else:v,lim,q=-x,A,366
        sign=-1
    else:
        if x<=A:v,lim,q=x,A,366
        else:v,lim,q=HALF-x,B,407
        sign=1
    f=lambda u:sign*F(100,q)*u*(2*lim-u)
    n=int(v);frac=v-n
    return f(n)*(1-frac)+f(n+1)*frac

def h_for(mean,solar):
    moon=moon_day27(mean)
    assert moon is not None
    return (F(mean%D)+moon+solar)%D

def annotation(z,gate=AUTUMN_GATE):
    d=F(z)
    carry=d//D
    frac=d-carry*D
    return int(carry)+int(frac>=gate)

def discriminates_at_autumn(h):
    # Must only be used on an applicable date, without eclipse or month-length override.
    return annotation(h)!=annotation(h-DIFFERENCE)

all_means={}
for year in range(1092,1104):
    for k in range(-6,7):
        winter,mean=mean_for(year,k)
        if abs(F(mean-winter,D))<=HALF:
            all_means.setdefault(mean,(year,k,winter))
assert len(all_means)==147

rows=[]
for mean,(year,k,winter) in sorted(all_means.items()):
    if moon_day27(mean) is None:continue
    x=F(mean-winter,D)
    h=h_for(mean,H1_full_season(x))
    rows.append(dict(year=year,k=k,x=x,h=h,solar=H1_full_season(x),
                     old_gate_discriminator=discriminates_at_autumn(h)))
assert len(rows)==8
assert [(r["year"],r["k"]) for r in rows]==[
    (1095,-3),(1096,-1),(1097,0),(1098,2),
    (1099,3),(1100,5),(1102,-6),(1103,-4)]
assert not any(r["old_gate_discriminator"] for r in rows)

# There are exactly four day27 cases in the *previously validated only near
# winter* 72-sample set (k=-2,...,+3). No historical data were used to choose.
winter_cases=[r for r in rows if -2<=r["k"]<=3 and abs(r["x"])<=A]
assert [(r["year"],r["k"]) for r in winter_cases]==[
    (1096,-1),(1097,0),(1098,2),(1099,3)]
expected={
    (1096,-1):5607.495708,
    (1097,0):333.247951,
    (1098,2):7498.327603,
    (1099,3):1404.604819,
}
for r in winter_cases:
    assert abs(float(r["h"])-expected[r["year"],r["k"]])<F(1,10)
    assert not discriminates_at_autumn(r["h"])

# A tempting "almost useful" summer example is actually in the SPRING regime.
# H1 summertime elapsed after previous summer solstice is ~1.586 days.
june=[r for r in rows if (r["year"],r["k"])==(1102,-6)][0]
elapsed=HALF+june["x"]
assert F(1)<elapsed<F(2)
assert abs(float(june["h"])-9720.025019786983)<1e-8
assert abs(float(june["h"]-DIFFERENCE)-9046.025019786983)<1e-8
assert june["h"]>AUTUMN_GATE and june["h"]-DIFFERENCE>AUTUMN_GATE
# Since the spring rule's stated correction subtracts from 3/4, if the
# correction is nonnegative both choices remain above the corrected gate:
for spring_correction in (F(0),F(1),F(100),F(1000)):
    spring_gate=AUTUMN_GATE-spring_correction
    assert annotation(june["h"],spring_gate)==annotation(june["h"]-DIFFERENCE,spring_gate)
# This does NOT reconstruct springtime 晨昏差 nor prove the historic threshold.
if __name__=="__main__":
    print("Unique winter-adjacent mean lunations covered:",len(all_means))
    print("day27 candidates over 12 solstitial windows:",len(rows))
    for r in rows:
        print("year",r["year"],"k",r["k"],"winter-day offset",
              round(float(r["x"]),3),"H1 h",round(float(r["h"]),3),
              "WARNING: 3/4 autumn condition only when applicable")
    print("Four prior 72 sample day27 cases:",[(r["year"],r["k"],round(float(r["h"]),3)) for r in winter_cases])
    print("1102 June candidate: elapsed since preceding summer solstice",
          float(elapsed),"days, H1 sun",float(june["solar"]),
          "1116 h",float(june["h"]),"1790 h",float(june["h"]-DIFFERENCE))
    print("PASS mathematical negative controls; no independent source reading 1790.")
    print("SPRING_GATE_NOT_RECONSTRUCTED; H1_FULL_YEAR_IS_CANDIDATE_ONLY.")
