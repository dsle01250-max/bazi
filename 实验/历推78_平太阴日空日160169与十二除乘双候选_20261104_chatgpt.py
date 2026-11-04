#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推78：平太阴日与民历日分轨、160/169与429压力测试、12除/乘反证。

Source A: 唐《开元占经》卷104 in 书籍/开元占经/ch1974.txt.
Source B: 李淑浩、钮卫星 (2026), 中国科技史杂志 47(2):257-271, notes 1-3.
IMPORTANT: A full historical 657-epoch lunar ephemeris is NOT reconstructed.
The omitted-day mapping is a conditional hypothesis, because the function of
429 in the transmitted text is unresolved. The +429 models are only stress
tests, NOT attested textual emendations or independent epoch readings.
All output numbers are model-internal E1, not observed astronomy E3.
"""
from collections import defaultdict
from fractions import Fraction

DENOM=703
OMITTED_RATE=11
CIRCLE=21600
HALF=10800
MONTH=30

def conditional_omitted_day_map(tithi_index, effective_remainder):
    """Candidate: D=C-floor((11*C+r_eff)/703), remainder modulo 703."""
    omit, remainder=divmod(OMITTED_RATE*tithi_index+effective_remainder,DENOM)
    return tithi_index-omit,omit,remainder

def a25(remainder):
    """Local ambiguity model of 二十五余之, not a confirmed complete operator."""
    return remainder+remainder//25

def mean_sun_candidate(D):
    """Textual order: 12D/900 -> omitted degrees; remainder/15 -> minutes;
    30' constant added, then subtract omitted degrees and minutes."""
    degrees_removed, rem = divmod(12*D,900)
    minutes_removed = rem//15
    return (60*(D-degrees_removed)+30-minutes_removed)%CIRCLE

def apogee_increment_candidate(D):
    """Explicit integer increments from 推高月; epoch apogee offset NOT added."""
    deg,rem=divmod(D,9)
    return (60*deg+(60*rem)//9+D//60)%CIRCLE

def month_age_from_tithi(C):
    return divmod(C,MONTH) # (complete mean months, mean-tithi age)

def mean_elongation_competing(n,remainder):
    # Hmul is the physical phase translation candidate 12° per mean tithi.
    # Hdiv is a naive literal division reading 以十二除之.
    return 720*n+a25(remainder), 60*(n//12)+a25(remainder)

def make_branch(remainder_seed, optional_429=False):
    effective=remainder_seed+(429 if optional_429 else 0)
    by_day=defaultdict(list)
    records=[]
    for C in range(71):
        D,Q,R=conditional_omitted_day_map(C,effective)
        M,n=month_age_from_tithi(C)
        E_mul,E_div=mean_elongation_competing(n,R)
        obj={"C":C,"D":D,"M":M,"n":n,"Q":Q,"r":R,
             "E_mul":E_mul,"E_div":E_div}
        records.append(obj)
        if 0<=D<=60: by_day[D].append(obj)
    return records,by_day

def test():
    assert Fraction(30)*(1-Fraction(11,703))==Fraction(20760,703)
    assert [mean_sun_candidate(d) for d in (0,1,15,30,48,49,60)] == (
        [30,90,918,1806,2872,2931,3582])
    assert [apogee_increment_candidate(d) for d in (0,1,15,30,48,49,60)] == (
        [0,6,100,200,320,326,401])
    assert apogee_increment_candidate(60)==401 # 6°41' over 60 civil days

    observed_dup_locations={}
    phase_changes={}
    for base in (160,169):
        for plus429 in (False,True):
            records,by_day=make_branch(base,plus429)
            label=f"{base}" + (" [+429 stress]" if plus429 else "")
            assert set(by_day)==set(range(61))
            dups=[(d,tuple(row["C"] for row in rows))
                  for d,rows in by_day.items() if len(rows)>1]
            assert len(dups)==1
            if not plus429:
                assert dups==([(49,(49,50))] if base==160
                              else [(48,(48,49))])
            observed_dup_locations[label]=dups
            c0,c15=records[0],records[15]
            phase_div=c15["E_div"]-c0["E_div"]
            phase_mul=c15["E_mul"]-c0["E_mul"]
            phase_changes[label]=(phase_div,phase_mul,c15["D"])
            assert abs(phase_div-HALF)>9000
            assert abs(phase_mul-HALF)<600
    assert phase_changes["160"]==(232,10972,15)
    assert phase_changes["169"]==(232,10972,15)
    assert phase_changes["160 [+429 stress]"]==(-499,10241,14)
    assert phase_changes["169 [+429 stress]"]==(-499,10241,14)

    # Model-independent phase-difference tolerance from reported maxima:
    # moon±296', solar±134' at two endpoints -> <=860' difference.
    assert 2*(296+134)==860
    assert all(abs(pdiv-HALF)>860 for pdiv,pmul,d in phase_changes.values())
    assert all(abs(pmul-HALF)<860 for pdiv,pmul,d in phase_changes.values())

    print("Source month formula: (30-330/703) =",float(Fraction(20760,703)),"civil days")
    print("D | mean_sun_candidate(min) | apogee_increment(min)")
    for D in (0,1,15,30,48,49,60):
        print(D,mean_sun_candidate(D),apogee_increment_candidate(D))
    print("Branch => repeated civil day mapped by two mean-tithi indices:")
    for label,dups in observed_dup_locations.items():
        print(label,dups,"C0 to C15 phase delta (division,multiplication), D15:",
              phase_changes[label])
    print("The +429 branches are STRESS tests, not attested reconstructions.")
    print("No unique 657 lunar longitudes: 429, epoch apogee, tithi operator not fixed.")
    print("PASS conditional E1 and falsification of NAIVE n//12 degree generation.")

if __name__=="__main__":
    test()
