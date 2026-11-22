#!/usr/bin/env python3
"""P246 historic SOURCE-typed counterexample and independently recomputed new moon.

E2: 星命溯源卷四 辛卯十月十五戌時: 月與土在卯; 水日在卯; 命畢十三.
    Same volume 《玄武引驾》 defines 水在日前. Birth Sun/Moon role still OPEN.
E2: 邢雲路 古今律歷考卷43 己亥歲 壬辰申初一刻 太阳巳->辰,
    source-calculated 64.2962 百刻 from local midnight. Civil mapping to 1599-10-04
    proleptic Gregorian is a prior P229 provisional alignment.
E1: Swiss Ephemeris2 MOSEPH true geocentric new moon, NOT a reconstruction of
    明代大統曆 official 朔日, nor independent historian's natal birth E3/E4.
"""
from decimal import Decimal, getcontext
from itertools import product
from math import floor
import swisseph as swe

getcontext().prec=25
BR = '子丑寅卯辰巳午未申酉戌亥'
ST = '甲乙丙丁戊己庚辛壬癸'
idx = BR.index

def solar_life(S,R,H): return (S+R-H)%12

def old_solar_ingress_source():
    q=(Decimal('10.0599')-Decimal('9.41244979'))/Decimal('1.006979')*100
    printed=Decimal('64.2962')
    assert abs(q-printed)<Decimal('.0002')
    hour=printed*Decimal('24')/100
    print('OLD_INGRESS_SourceE2 己亥歲 壬辰申初一刻 巳宮->辰宮; printed_百刻',printed)
    print('OLD_INGRESS_ArithmeticE1 reconstructed_百刻',q,'source_local_hour',hour)
    # Unix/UTC not yet established from the old local mean solar time.
    y,mo,day=1599,10,4
    jd=swe.julday(y,mo,day,0,swe.GREG_CAL)
    jdn=floor(jd+.5)
    day_no=(jdn+49)%60
    ganzi=ST[day_no%10]+BR[day_no%12]
    assert ganzi=='壬辰',(jdn,ganzi)
    print('DATE_MAP_E1 proleptic_Gregorian 1599-10-04 JDN',jdn,'day_cycle',ganzi,
          'but source locality/历元 not independently locked')
    return jd

def phase(jd):
    sun=swe.calc_ut(jd,swe.SUN,swe.FLG_MOSEPH)[0][0]
    moon=swe.calc_ut(jd,swe.MOON,swe.FLG_MOSEPH)[0][0]
    return (moon-sun+180)%360-180

def nearest_new_moons(jd):
    # Sweep 50 d in each direction at 6 h grid, find 0° conjunction only.
    moons=[]
    for i in range(-200,200):
        l=jd+i/4; r=l+.25
        f1,f2=phase(l),phase(r)
        if f1<0<=f2 and f2-f1<45:
            for _ in range(45):
                m=(l+r)/2
                if phase(m)<0: l=m
                else: r=m
            root=(l+r)/2
            moons.append(root)
    moons.sort(key=lambda v:abs(v-jd))
    assert len(moons)>=3
    pre=max(v for v in moons if v<jd)
    post=min(v for v in moons if v>jd)
    assert 14.4<jd-pre<14.6 and 15.1<post-jd<15.3
    e=abs(phase(jd))
    assert e>170
    print('ASTRO_E1 Swiss',swe.version,'MOSEPH at 1599-10-04 00UT: |moon-sun_ecliptic_diff|',f'{e:.6f}','deg')
    for label,root in [('PREVIOUS_NEW_MOON',pre),('NEXT_NEW_MOON',post)]:
        y,m,d,h=swe.revjul(root,swe.GREG_CAL)
        hour=int(h); minute=int((h-hour)*60); sec=((h-hour)*60-minute)*60
        print(label,f'{y:04}-{m:02}-{d:02}',f'{hour:02}:{minute:02}:{sec:06.3f}',
              'UT','delta_days_from_1599-10-04_00UT',f'{root-jd:+.6f}')
    print('CHRONOLOGY_E1 newmoon(Sept19) < Xiang_old_ingress(Oct04) < newmoon(Oct19);'
          ' 14-15 day separation, not same-day solar/lunar boundary')
    print('HISTORY_GATE actual 1599 大統曆平朔/闰月/月序 mZ not computed; historical birth sample E3/E4 absent')

def chrono_triple():
    # Three (not four!) combinations in a single time-ordered pair of discontinuities.
    # Let n be an arbitrary Chinese lunar month index, temporarily pretend it increments
    # at the modern conjunction; in an inserted leap month the mZ policy can differ.
    S_pre, S_post = idx('巳'),idx('辰')
    assert (S_pre-S_post)%12==1
    n=8  # dummy, RESULT DELTAS INVARIANT TO n
    states=[('1599-09-20_to_10-04_early',S_pre,n),
            ('1599-10-04_late_to_10-18',S_post,n),
            ('1599-10-19_after_new_moon',S_post,n+1)]
    base=(S_pre+n-1)%12
    deltas=[]
    for label,S,mZ in states:
        res=(S+mZ-1)%12
        shift=(res-base)%12
        deltas.append(shift)
        print('THREE_OBSERVABLE_STATES_E1_CONDITIONAL',label,'S',BR[S],
              'mZ_symbol',mZ,'residual_shift_mod12',shift)
    assert deltas==[0,11,0]
    print('2x2_IDENTIFICATION_GATE PASS only 3 of 4 binary combinations accessible in this one ordered history;'
          ' 4th corner requires a different season/year or counterfactual control')

def natal_reading_test():
    H,S,M=(idx(x) for x in '戌卯酉')
    candidates={BR[R]:BR[solar_life(S,R,H)] for R in (idx('寅'),idx('卯'),idx('辰'))}
    assert candidates=={'寅':'未','卯':'申','辰':'酉'}
    print('XINMAO_E2_CONDITIONAL sun_natal卯 hour戌 命畢->酉;'
          '  solar_rise_R_predictions',candidates)
    print('SOURCE_INTERNAL_E2 同卷玄武引駕條=水在日前; implies planetary relative ordering,'
          ' but does NOT fix 水日在卯 to natal or age-progression time layer')
    good=0
    for sun_natal,moon_natal in product((False,True),repeat=2):
        if sun_natal and moon_natal:
            outcome='ASTRONOMICAL_FULLMOON_CONFLICT_if_same_zodiac'
        elif sun_natal:
            outcome='R=辰_CANDIDATE_only; Moon_original_birth_role_UNVERIFIED'
        else:
            outcome='natal_S_UNKNOWN; R_NOT_IDENTIFIED'
        print('SOURCE_ROLE_GATE','sun_natal',sun_natal,'moon_natal',moon_natal,'outcome',outcome)
        good += int(outcome=='R=辰_CANDIDATE_only; Moon_original_birth_role_UNVERIFIED')
    assert good==1
    print('SELECTIVE_FIT_NEGATIVE_CONTROL only a conditional branch favors R辰;'
          ' must not count as historical validation until both role and lunar calendar checks pass')

if __name__=='__main__':
    print('P246 SOURCE-P/T/R and E1/E2 gates; NO CLAIM to S1 original ink / historical birth E3 or natal B E4')
    old_solar_jd=old_solar_ingress_source()
    nearest_new_moons(old_solar_jd)
    chrono_triple()
    natal_reading_test()
    print('P246 PASS_SOURCE_TYPED_CONDITIONAL; S1_BLOCKED E3_0 E4_0 E5_OPEN')
