#!/usr/bin/env python3
"""P244: independent tests of historical source-role ambiguity and lunar phase.
E1 numerical conditions; E2 transcripts are NOT original ink S1. No E3/E4/E5 claim.
Swiss Ephemeris 2.10.03 MOSEPH used for CONDITIONAL phase controls, not for
reconstructing a specific uncertain Xinmao historical birthdate.
"""
from itertools import product
from math import isclose
import swisseph as swe
BR = '子丑寅卯辰巳午未申酉戌亥'
IDX = {n:i for i,n in enumerate(BR)}
name = lambda x: BR[x%12]

def role_tests():
    # E2 documented real worked example in Xingxue Dacheng vol 11, person 'Yu xueshi'.
    S,H,L,M=(IDX[x] for x in '酉午戌午')
    old=(S+3-H)%12
    reverse=(S+H-3)%12
    assert old==M and reverse!=M
    print('YU_E2 solar=酉 lunar=戌 hour=午 recorded_M=午, forward_M=',name(old), 'reversed_M=',name(reverse))
    body={
        'D_moon_direct': L,
        'LF_moon_to_you_direction1': (L+9-H)%12,
        'LR_moon_to_you_direction2': (L+H-9)%12,
        'A_opposition_of_M': (M+6)%12,
    }
    assert len(set(body.values()))==4
    for key,value in body.items(): print('YU_BODY_HYPOTHESIS',key,name(value),'NOT independently observed B')
    # Another author's example: explicit birth year/hour and M, but '若日在卯'
    # is conditional, not a verified dated astronomical observation of the Sun.
    print('WANG_E2: M=辰 H=寅 gold=寅; 日卯/月丑 introduced with 若, not an independently fixed solar/lunar birth longitude')
    # Cai: Sun,Moon,Hour given but heading '未宮' alone is insufficient to prove recorded natal M.
    print('CAI_E2: S=子 L=寅 H=申; individual M only implied by section heading; B remains absent')
    assert (IDX['卯']+3-IDX['寅'])%12==IDX['辰']
    print('ROLE_GATE: 0 historical birth cases have an independent source-born body B in this comparison; no E4 full chart')

def ephem_phase(jd):
    flags=swe.FLG_MOSEPH
    Sun=swe.calc_ut(jd,swe.SUN,flags)[0][0]
    Moon=swe.calc_ut(jd,swe.MOON,flags)[0][0]
    return (Moon-Sun+180)%360-180

def lunations(year):
    # Approx Gregorian search sweep near expected 10th Chinese lunar month; no claim
    # to have run a historical Chinese civil almanac or pinned a given lunar date.
    start=swe.julday(year,9,1,0,swe.GREG_CAL)
    end=swe.julday(year+1,1,15,0,swe.GREG_CAL)
    roots=[]
    last_jd=start; last=ephem_phase(last_jd)
    jd=start+0.5
    while jd<=end:
        now=ephem_phase(jd)
        if last<0<=now and now-last<30:
            a,b=last_jd,jd
            for _ in range(40):
                m=(a+b)/2
                if ephem_phase(m)<0:a=m
                else:b=m
            roots.append((a+b)/2)
        last_jd,last=jd,now
        jd+=0.5
    return roots

def astronomical_negative_control():
    # Chinese lunar day15 roughly astronomical new-moon age 13-16d; expanded
    # interval 12-16d deliberately includes uncertainty in civil day and time.
    # The test uses eight possible sexagenary Xinmao years; it is NOT a proof of
    # the correct individual's year, which requires independent biography/almanac.
    candidate_years=(1111,1171,1231,1291,1351,1411,1471,1531)
    result=[]
    for year in candidate_years:
        phases=[]
        nr=lunations(year)
        assert 3<=len(nr)<=6,(year,len(nr))
        for root in nr:
            for q in range(17):
                age=12+q/4
                phases.append(abs(ephem_phase(root+age)))
        smallest=min(phases)
        assert smallest>120,(year,smallest)
        result.append(smallest)
        print('XINMAO_PHASE_CONTROL',year,'candidate_conjunctions',len(nr),
              'min_abs_lunar_solar_longitude_diff_at_age12_16days',f'{smallest:.3f}','deg')
    print('PHASE_GATE: conditional sample min=',f'{min(result):.3f}',
          'deg > maximum 30deg of a single ordinary zodiac sign')
    print('CRITICAL: historical sexagenary year/true 10th month/leap-month rules not independently established')
    print('TEXT_GATE: reading 土月同躔在卯 and 水日在卯 as four natal longitudes at same instant yields a conditional contradiction; do not silently amend ancient characters')
    print('SWISS_VERSION',swe.version,'FLAGS MOSEPH; dates use proleptic Gregorian for sampling only')

def main():
    print('P244 E1/E2 CONDITIONAL -- NO PHYSICAL INK S1, INDEPENDENT BIRTH E3, COMPLETE CHART E4 OR LINEAGE E5')
    role_tests()
    astronomical_negative_control()
    print('RESULT: ROLE_TYPE_AUDIT_PASS / CONDITIONAL_PHASE_NEGATIVE_CONTROL_PASS / HISTORICAL_ATTRIBUTION_BLOCKED')

if __name__=='__main__':main()
