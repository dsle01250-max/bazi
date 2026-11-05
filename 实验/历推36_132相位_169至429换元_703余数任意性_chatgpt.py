#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推36：三常数132/169/429的最短相位换元与19年章任意性反证。

仅验证整数等式(E1)；不作史书断句、不证明具体历史传承(E3/E5)。
资料见 备忘/增量备忘_20261105_历推36_132_169_429最小换元与19年章负对照_chatgpt.md
"""
from fractions import Fraction
from math import gcd

DEN_LEAP=228
DEN_AVAMA=703

def leap_romaka(m):
    return (7*m)//DEN_LEAP

def leap_jiuzhi(m):
    return (7*m+132)//DEN_LEAP

def nth_tithi(m,t,leaps):
    return 30*(m+leaps(m))+t

def div_omitted(N,c):
    return divmod(11*N+c,DEN_AVAMA)

def civil_days(N,c):
    return N-div_omitted(N,c)[0]

def main():
    # 置闰相位132唯一确定最小非负代表k=84。
    solutions=[k for k in range(DEN_LEAP) if (7*k)%DEN_LEAP==132]
    assert solutions==[84]
    k=solutions[0]
    h=leap_romaka(k)
    assert h==2
    assert 7*k==h*DEN_LEAP+132
    N0=30*(k+h)
    assert N0==2580
    whole, shifted=divmod(11*N0+169,DEN_AVAMA)
    assert (whole,shifted)==(40,429)
    assert divmod(11*N0+165,DEN_AVAMA)==(40,425)

    # 校全部跨月与月内平tithi：余数完全相同、商差40、民日差2540。
    for m in range(10000):
        assert leap_jiuzhi(m)==leap_romaka(m+84)-2
        for t in (0,1,5,29):
            Nc=nth_tithi(m,t,leap_jiuzhi)
            Nr=nth_tithi(m+84,t,leap_romaka)
            assert Nr-Nc==2580
            qr,rr=div_omitted(Nr,169)
            qc,rc=div_omitted(Nc,429)
            assert qr-qc==40
            assert rr==rc
            assert civil_days(Nr,169)-civil_days(Nc,429)==2540

    # 505->657八个19年章：514重基成165，不能直接重基成169。
    m152=152*12
    assert (m152,leap_romaka(m152))==(1824,56)
    N152=nth_tithi(m152,0,leap_romaka)
    assert N152==56400
    assert div_omitted(N152,514)==(883,165)
    assert (165+11*N0)%DEN_AVAMA==425
    assert (169+11*N0)%DEN_AVAMA==429
    assert (429-425)==(169-165)==4

    # 657至714同一九执月序57年：仅169得《新唐书》朔虚126。
    N57=nth_tithi(57*12,0,leap_jiuzhi)
    assert N57==21150
    assert div_omitted(N57,169)==(331,126)
    assert div_omitted(N57,429)==(331,386)

    # 19年章自由移动的完整负对照：本来可得到703种任意初余。
    chapter_N=30*(228+7)
    per_chapter=(11*chapter_N)%DEN_AVAMA
    assert (chapter_N,per_chapter)==(7050,220)
    assert gcd(220,DEN_AVAMA)==1
    phases={(429+per_chapter*j)%DEN_AVAMA for j in range(DEN_AVAMA)}
    assert phases==set(range(DEN_AVAMA))
    for j in (0,1,2,17,702):
        kj=84+228*j
        h_j=leap_romaka(kj)
        assert (7*kj)%DEN_LEAP==132
        assert (169+11*30*(kj+h_j))%DEN_AVAMA==(429+220*j)%DEN_AVAMA

    # 429-169不是仅由亚历山大↔长安现代地理经差直接得到。
    raw_time_min=Fraction(429-169,703)*24*60
    longitude_time_min=(108.958-29.9187)*4
    assert abs(float(raw_time_min)-532.57468)<0.00001
    assert abs(longitude_time_min-316.1572)<0.00001

    print("PASS 132 -> 唯一最短月序平移84; 含2闰, N0=2580")
    print("PASS 11*2580+169=40*703+429; 10000个月序和4类月内t全恒等")
    print("PASS 空日商差40/民日差2540/余数完全一致")
    print("PASS Romaka 505->657初余514->165; 再相位换元425，距429仍差4")
    print("PASS 657->714同一月序余169->126；若初余429则->386")
    print("PASS 长章任意性负对照：附加19年章令余数遍历全部703值")
    print("HOLD 429/169文本算位、真实日界、历史七年偏移及传播归属未经证实")

if __name__=="__main__":
    main()
