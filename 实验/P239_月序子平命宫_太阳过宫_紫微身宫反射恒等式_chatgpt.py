#!/usr/bin/env python3
"""P239: empirical-text-anchored algebra of Ming monthly life houses, solar signs,
and Ziwei body houses. Calculations are E1 conditional structural tests; no claim
that the historical books shared an implementation or calendar convention.

History sources: 1582 Yang Cong 'Xin kan jing ben ...', Hu Wenhuan 'Baijia mingshu'
v27 with the 四月寅时→戌 worked case; Wan Minying 'Sanming tonghui' on 坐命宫
and delayed solar ingress; 'Ziwei doushu quanshu' month/time directions.
"""
from itertools import product
BR='子丑寅卯辰巳午未申酉戌亥'
N={x:i for i,x in enumerate(BR)}
# SOURCE_LAGS = exact historical *月 label* from Sanming Tonghui vol 2.
# Jan=正月 corresponds to 雨水后亥, NOT 大寒后子. This is distinct from
# the normalized 'month-base' life-house phase (正月子, 二月亥, ...).
# λ is a later tropical 30° term index used for cross-system comparison, NOT
# a claim that old '躔次' was calculated at that same tropical boundary.
SOURCE_LAGS=[
 (1,'雨水',330,'亥','双鱼',2),
 (2,'春分',0,'戌','白羊',2),
 (3,'谷雨',30,'酉','金牛',5),
 (4,'小满',60,'申','双子(原文实沈)',6),
 (5,'夏至',90,'未','巨蟹',5),
 (6,'大暑',120,'午','狮子',4),
 (7,'处暑',150,'巳','双女',5),
 (8,'秋分',180,'辰','天秤',8),
 (9,'霜降',210,'卯','天蝎',9),
 (10,'小雪',240,'寅','人马',7),
 (11,'冬至',270,'丑','磨羯',4),
 (12,'大寒',300,'子','宝瓶',6),
]
def ming_month_life(m,h):return (4-m-h)%12
def solar_life(s,h):return (s+3-h)%12
def ziwei_life(m,h):return (m+1-h)%12
def ziwei_body(m,h):return (m+1+h)%12
def branch(v):return BR[v%12]
def source_example_tests():
    # All labels and results originate from documentary examples; no E3 personal facts.
    examples=[
       ('百家名书星学枢要 四月寅时',4,'寅','戌'),
       ('三命通会 甲子年三月戌时',3,'戌','卯'),
       ('游艺录经命理探源转述 甲子年三月酉时',3,'酉','辰'),
       ('命理探源 大寒后视作正月申时',1,'申','未')]
    for source,m,h,target in examples:
        result=branch(ming_month_life(m,N[h]))
        assert result==target,(source,result,target)
        print('WORKED',source,'m',m,'H',h,'computed',result,'source target',target)
def exhaustive():
    n=0
    for m,h in product(range(1,13),range(12)):
        nominal=(1-m)%12
        M=ming_month_life(m,h)
        ZB=ziwei_body(m,h)
        ZM=ziwei_life(m,h)
        assert M==solar_life(nominal,h)
        assert (M+ZB)%12==5 # opposite-index / mirror fingerprint
        assert (M+ZM)%12==(5-2*h)%12
        assert M!=ZM  # 2*m-3 odd, never 0 mod 12
        for delta in (-1,0,1):
            actual=(nominal+delta)%12
            assert (solar_life(actual,h)+ZB-5)%12==delta%12
        n+=1
    assert n==144
    print('PASS: 12 months x 12 hours =',n,'solar/month equivalences when S=(1-m), Ziwei body complement constant=5')
    print('PASS: Ziwei 命 never equals month-derived Ming 命 at same month/hour, without reindexing')
    print('PASS: arbitrary solar-sign delta transfers one-for-one into solar-life vs month-life residual')
def seasonal_delay():
    seen=set(); total_lag=0
    for source_month,term,lon,branch_name,western,days_after in SOURCE_LAGS:
        # In original Sanming Tonghui the numbering starts with 雨水(正月).
        assert branch_name==BR[(-source_month)%12]
        assert lon==(330+30*(source_month-1))%360
        assert (source_month,lon) not in seen
        seen.add((source_month,lon))
        # '正月子' in Ming monthly house is NOT the same as the recorded
        # '正月雨水后亥' solar target. They are one branch apart.
        nominal=(1-source_month)%12
        after_ingress=N[branch_name]
        before_ingress=(after_ingress+1)%12
        assert before_ingress==nominal
        h=N['午']
        assert (solar_life(before_ingress,h)-ming_month_life(source_month,h))%12==0
        assert (solar_life(after_ingress,h)-ming_month_life(source_month,h))%12==11
        # Hence under a *shared month index* and term-started interval:
        # before the historical post-term ingress: residual=0;
        # after the quoted ingress: residual=-1, not +1.
        assert (solar_life(before_ingress,h)+ziwei_body(source_month,h)-5)%12==0
        assert (solar_life(after_ingress,h)+ziwei_body(source_month,h)-5)%12==11
        total_lag+=days_after
        print(f'SOURCE_MONTH={source_month:02} midterm={term} λ(tropical later)={lon:03d} '
              f'after_sign={western}/{branch_name} lag_days={days_after} '
              f'pre_entry_delta=0 post_entry_delta=-1')
    assert total_lag==63
    print('PASS: 12 Sanming source-month aligned lag offsets sum 63 nominal days, NOT historical observed fraction')
    print('PASS: source-month solar phase is one palace behind nominal monthly base AFTER ingress; input calendars remain unspecified')
def main():
    print('P239 SOURCE E2 / MATH E1; not E3 actual-person birth and not E5 cultural transmission')
    source_example_tests()
    exhaustive()
    seasonal_delay()
    print('CAVEAT: lunar month vs 中气-defined operational month vs sidereal/tropical Sun ingress are distinct, and 1582 textual presence in the exact dated physical edition remains S1-unverified.')
if __name__=='__main__':main()
