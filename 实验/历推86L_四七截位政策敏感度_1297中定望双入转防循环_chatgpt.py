#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推86L：四七日朓朒的除商舍位敏感度 + 1297中望/定望两时点防循环负控。

E1 精确有理数测试；不假称确认古代实际截位或原版印本字形。
E2 金史22、元史56原文皆规定“如日法而一”“如初数而一”“如末数而一”；
元另有秒母一万、微母一百，故必须把古法逐级保余待考与纯整数舍商
当作不同 HYPOTHESES。来自61L冻结历元/绝对日号锚，复现64L1297条件模型。
作者：ChatGPT-Web；2026-11-08；标准库，仅一次独立手算回归。
"""
from fractions import Fraction as F

D=5230
TURN=F("144110.60206")
NODE=F("142319.93062")
YEAR=1910224
SYNODIC=154445
EPOCH=20275270
STEP=26*F(SYNODIC,4)
JDN_ANCHOR=2166831

SPECIAL={
 14:dict(start=403, a=4065, b=1165, p=-403, q=-117),
 21:dict(start=-2124, a=3483, b=1747, p=-27, q=11)
}
def floorq(z):
    return z.numerator//z.denominator

def nearestq(z):
    return floorq(z+F(1,2))

def signed_piece(day,x):
    """朓正/朒负；输入x可为任意有理古日法分；端点连续。"""
    z=SPECIAL[day]
    x=F(x)
    assert 0<=x<=D
    if x<=z["a"]:
        return F(z["start"])+F(z["p"]*x,z["a"])
    return F(z["start"]+z["p"])+F(z["q"]*(x-z["a"]),z["b"])

def staged_quotient(day,x,method):
    """仅作条件反事实：将每一步正数除商立即截到整数，再按符号加减。
    金元古文本并未独立证明有这种整个古分的即时截位政策。
    """
    z=SPECIAL[day]
    x=F(x)
    assert 0<=x<=D
    if x<=z["a"]:
        q=method(F(abs(z["p"])*x,z["a"]))
        return F(z["start"])+(q if z["p"]>0 else -q)
    q=method(F(abs(z["q"])*(x-z["a"]),z["b"]))
    return F(z["start"]+z["p"])+(q if z["q"]>0 else -q)

def ancient_seconds(parts):
    return F(parts)*F(86400,D)

def version_tests():
    assert signed_piece(14,4064)==F(403,4065)
    assert staged_quotient(14,4064,floorq)==1
    assert staged_quotient(14,4064,nearestq)==0
    assert signed_piece(14,4065)==0
    assert signed_piece(14,4066)==-F(117,1165)
    assert staged_quotient(14,4070,nearestq)==-1
    assert signed_piece(21,3482)==-F(2124)-F(27*3482,3483)
    assert staged_quotient(21,3482,floorq)==-2150
    assert staged_quotient(21,3482,nearestq)==-2151
    assert signed_piece(21,3483)==-2151
    assert staged_quotient(21,3563,nearestq)==-2150

    # exhaustive grid is a sensitivity audit, not independent ancient event data
    for day,expected in ((14,2614),(21,2601)):
        different=[x for x in range(D+1) if
            staged_quotient(day,x,floorq)!=staged_quotient(day,x,nearestq)]
        assert len(different)==expected
        assert max(abs(staged_quotient(day,x,floorq)
                       -staged_quotient(day,x,nearestq)) for x in range(D+1))==1
        print("SYNTHETIC",day,len(different),"/",D+1,"integer x produce 1-part split")
    assert ancient_seconds(1)==F(86400,5230)
    print("TIME 1 ancient part:",float(ancient_seconds(1)),"s")
    print("IF retained 1/10000 part:",float(ancient_seconds(F(1,10000))),"s")
    print("IF retained 1/1000000 part:",float(ancient_seconds(F(1,1000000))),"s")

def julian_from_jdn(j):
    a=j+32082
    bb=(4*a+3)//1461
    cc=a-(1461*bb)//4
    dd=(5*cc+2)//153
    return (bb-4800+dd//10, dd+3-12*(dd//10), cc-(153*dd+2)//5+1)

def frozen_1297_mean():
    # 61L exact historical mean phase generator: no new ephemeris fitting.
    root=EPOCH*YEAR
    ref=root-root%SYNODIC+STEP
    matches=[]
    for year in range(1296,1299):
        t=(EPOCH+year-1220)*YEAR
        base=t-t%SYNODIC
        for k in range(-2,18):
            m=base+(4*k+2)*F(SYNODIC,4)
            jdn=JDN_ANCHOR+m//D-ref//D
            if julian_from_jdn(jdn)==(1297,10,2):
                matches.append(m)
    # 61L scans sliding year windows; adjacent windows may return the SAME
    # astronomical mean moon more than once. Deduplicate by exact ancient integral.
    # For 1297-10-02, windows 1297(k=10) and 1298(k=-2) coincide.
    unique=set(matches)
    assert len(matches)==2 and len(unique)==1
    m=next(iter(unique))
    assert m==F(77460911958705,2)
    return m

def locked_1297_solar(m):
    # Original frozen61L SUN table row19: 寒露, r0=3.8576, 日差=.2245,
    # 气初累计=911, 下降；no time-base readjustment.
    phase=(m-(EPOCH+1297-1220)*YEAR)%YEAR
    term=F(YEAR,24)
    qi=int(phase//term)
    assert qi==19
    u=phase-qi*term
    n=int(u//D)
    f=F(u%D,D)
    r0=F("3.8576")
    delta=F(".2245")
    # trend=-1; sign_change=+1 for decreasing half-year.
    acc=F(911)-(n*r0+delta*n*(n-1)/2+f*(r0+delta*n))
    assert F(0)<=acc<=940
    return -acc

def nearest_node(x):
    return min(x,NODE-x,abs(x-NODE/2))

def anchored_1297():
    m=frozen_1297_mean()
    phase=m%TURN
    assert phase==F("26200.84138")
    middle_day=int(phase//D)+1
    middle_x=phase%D
    assert (middle_day,middle_x)==(6,F("50.84138"))
    # Gold/Yuan electronic day6 朓積1968, 益141.
    moon_signed=F(1968)+F(141)*middle_x/D
    A=-moon_signed  # Original prescribed convention: 朓减朒加
    S=locked_1297_solar(m)
    corrected=(m+S+A)%TURN
    corrected_day=int(corrected//D)+1
    corrected_x=corrected%D
    assert corrected_day==5
    assert abs(float(corrected_x)-2415.899892550032)<1e-10
    assert abs(float(S)-(-895.5708116220522))<1e-10
    assert abs(float(A)-(-1969.3706758279159))<1e-10

    # WRONG: using corrected day5 to compute the lunar phase correction A
    # and re-solving its own definition is a causality/circular dependency.
    # Corrected day5 is for *downstream* eclipse geometry, not initial A.
    q_floor=F(floorq(moon_signed))
    q_near=F(nearestq(moon_signed))
    assert q_floor==q_near==1969
    A_integer=-q_floor
    delta_A=A_integer-A
    assert F(0)<delta_A<1
    assert abs(float(ancient_seconds(delta_A))-6.123593027137891)<1e-11
    new_corrected=(m+S+A_integer)%TURN
    assert int(new_corrected//D)+1==5
    assert new_corrected%D-corrected_x==delta_A

    Dexact=nearest_node((m%NODE+S+F(10,127)*A)%NODE)
    Dinteger=nearest_node((m%NODE+S+F(10,127)*A_integer)%NODE)
    assert abs(float(Dexact)-4263.780018773857)<1e-9
    assert abs(float(Dinteger)-4263.750831700792)<1e-9
    assert abs(float(Dexact-Dinteger)-float(delta_A*F(10,127)))<1e-10
    print("FROZEN1297 mean entrance",middle_day,float(middle_x),
          "mean moon-C",float(moon_signed),"A",float(A))
    print("FROZEN1297 S",float(S),"corrected eclipse-table entrance",
          corrected_day,float(corrected_x))
    print("FROZEN1297 integer ancient-part quotient alters A by",
          float(delta_A),"ancient parts =",float(ancient_seconds(delta_A)),"sec")
    print("FROZEN1297 eclipse D exact / conditionally integer A",
          float(Dexact),float(Dinteger))
    print("CAUTION 1297 date is conditional 61L Julian model, not attested Yuan official almanac.")

if __name__=="__main__":
    version_tests()
    anchored_1297()
    print("PASS: fractional input; 14/21 two-piece; stage-rounding sensitivity")
    print("PASS: 1297 two disjoint calculation states; no double applied li difference")
    print("OPEN: historical early-print quotient retention; original locale; Yuan seconds/micro order")
