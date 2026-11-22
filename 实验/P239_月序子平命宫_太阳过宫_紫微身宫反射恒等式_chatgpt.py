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
# Conditional tropical signs / middle-term boundaries. Grade E1 mapping only.
# DELAY are the '中气后N日躔' numbers in Sanming Tonghui vol 2; year-dependent
# historical table values, NOT to be treated as modern high-precision ephemerides.
MONTHS=[
 (1,'大寒',300,'子','宝瓶',6),
 (2,'雨水',330,'亥','双鱼',2),
 (3,'春分',0,'戌','白羊',2),
 (4,'谷雨',30,'酉','金牛',5),
 (5,'小满',60,'申','阴阳',6),
 (6,'夏至',90,'未','巨蟹',5),
 (7,'大暑',120,'午','狮子',4),
 (8,'处暑',150,'巳','双女',5),
 (9,'秋分',180,'辰','天秤',8),
 (10,'霜降',210,'卯','天蝎',9),
 (11,'小雪',240,'寅','人马',7),
 (12,'冬至',270,'丑','磨羯',4),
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
    print('PASS: sign discrepancy δ transfers one-for-one into solar-life vs month-life and breaks complement by δ')
def seasonal_delay():
    seen=set();s=0
    for m,term,lon,branch_name,western,d in MONTHS:
        assert branch_name==BR[(1-m)%12]
        assert lon==(300+30*(m-1))%360
        assert (m,lon) not in seen;seen.add((m,lon))
        # before delayed ingress, Sun is still in previous zodiac sign:
        prev=(N[branch_name]+1)%12
        h=N['午']
        assert (solar_life(prev,h)-ming_month_life(m,h))%12==1
        assert solar_life(N[branch_name],h)==ming_month_life(m,h)
        s+=d
        print(f'ZODIAC m={m:02} midterm={term:<2} λ={lon:03d} sign={western}/{branch_name} lag_days={d}')
    assert s==63
    print('PASS: 12-entry printed lag list sum=63 days; conditional uniform-day model ONLY, not observed calendar fraction')
def main():
    print('P239 SOURCE E2 / MATH E1; not E3 actual-person birth and not E5 cultural transmission')
    source_example_tests()
    exhaustive()
    seasonal_delay()
    print('CAVEAT: lunar month vs 中气-defined operational month vs sidereal/tropical Sun ingress are distinct, and 1582 textual presence in the exact dated physical edition remains S1-unverified.')
if __name__=='__main__':main()
