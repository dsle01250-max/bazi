#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推65：原典整数算法、429算位两种候选、657月首和714历首分账。

This is an arithmetic reconstruction, NOT native Jiuzhi astronomical event
times, NOT a proof that the Qing/Song historical calendar equals Jiuzhi.
Source: 开元占经卷104, 新唐书卷028下.
- Ancient Jiuzhi epoch label = 657-03-20 JULIAN (JDN=1961106).
- '429 in numerator' is an explicitly competing interpretation, NOT fact.
- Gregorian/Julian must not be mixed.
- Chinese Tang monthly dates are external comparison data; models do not fit
  their parameters to these dates.
"""
from __future__ import annotations
from collections import Counter

STEMS="甲乙丙丁戊己庚辛壬癸"
BRANCHES="子丑寅卯辰巳午未申酉戌亥"
WESTERN_WEEKDAYS=("Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday")
JULIAN_EPOCH=(657,3,20)
CHINESE_OFFICIAL_MONTH_STARTS=[
    ("二月", (657,3,20)),
    ("三月", (657,4,19)),
    ("四月", (657,5,18)),
    ("五月", (657,6,17)),
    ("六月", (657,7,17)),
    ("七月", (657,8,15)),
    ("八月", (657,9,14)),
    ("九月", (657,10,13)),
    ("十月", (657,11,12)),
    ("十一月",(657,12,11)),
    ("十二月",(658,1,10)),
]

def jdn_jul(y:int,m:int,d:int)->int:
    a=(14-m)//12
    yy=y+4800-a
    mm=m+12*a-3
    return d+(153*mm+2)//5+365*yy+yy//4-32083

def julian_from_jdn(jdn:int)->tuple[int,int,int]:
    c=jdn+32082
    d=(4*c+3)//1461
    e=c-(1461*d)//4
    m=(5*e+2)//153
    return (d-4800+m//10,m+3-12*(m//10),e-(153*m+2)//5+1)

def sexagenary_from_jdn(jdn:int)->str:
    index=(jdn+49)%60
    return STEMS[index%10]+BRANCHES[index%12]

def jz(n:int, extra_in_numerator:int=0)->tuple[int,int,int]:
    """Candidate q=(11*n+169+extra)//703; accumulated days=n-q."""
    q,r=divmod(11*n+169+extra_in_numerator,703)
    return (n-q,q,r)

def test() -> None:
    epoch=jdn_jul(*JULIAN_EPOCH)
    assert epoch==1961106
    assert sexagenary_from_jdn(epoch)=="己未"
    assert WESTERN_WEEKDAYS[epoch%7]=="Monday"
    assert 30*692==703*29+373  # New Tang History's mean lunar month.

    scores={0:0,429:0}
    for i,(name,official) in enumerate(CHINESE_OFFICIAL_MONTH_STARTS):
        n=30*i
        expected=jdn_jul(*official)
        dates=[]
        for extra in (0,429):
            day,q,r=jz(n,extra)
            calculated=epoch+day
            if calculated==expected:
                scores[extra]+=1
            dates.append(str(julian_from_jdn(calculated)))
        print(name,"official",official,"N",n,
              "A(169)",dates[0],"B(169+429)",dates[1],
              "A-small-day",jz(n)[1],"A-remainder",jz(n)[2])
    assert scores=={0:9,429:2},scores

    # Negative control: lunar-start fitting alone cannot identify unique 169.
    empirical_scores=Counter()
    best_offsets=[]
    for c in range(703):
        correct=sum(
            epoch+jz(30*i,extra_in_numerator=c-169)[0]
            ==jdn_jul(*date)
            for i,(_,date) in enumerate(CHINESE_OFFICIAL_MONTH_STARTS)
        )
        empirical_scores[correct]+=1
        if correct==11:
            best_offsets.append(c)
    assert len(best_offsets)==43 and best_offsets[0]==43 and best_offsets[-1]==85
    # Inverse test: if New Tang History's '朔虚分126' refers to this same
    # remainder register at the N=21150 epoch, it uniquely fixes c=169.
    n_epoch=21150
    inverse_c=(126-(11*n_epoch)%703)%703
    assert inverse_c==169
    # Alternative manuscript reading '160' happens to fit 9/11 month starts,
    # but fails the independent 714 fraction check.
    assert sum(
        epoch+jz(30*i,extra_in_numerator=160-169)[0]
        == jdn_jul(*date)
        for i,(_,date) in enumerate(CHINESE_OFFICIAL_MONTH_STARTS)
    )==9
    assert (11*n_epoch+160)%703==117
    assert (11*n_epoch+429)%703==386
    assert (11*n_epoch+598)%703==555

    assert sum(empirical_scores.values())==703

    # 657->714 accumulated years and intercalations are native Jiuzhi counters.
    years=57
    civil_month_slots=12*years
    leap_months=(7*civil_month_slots+132)//228
    all_months=civil_month_slots+leap_months
    n=30*all_months
    d,q,r=jz(n)
    assert (civil_month_slots,leap_months,all_months,n)==(684,21,705,21150)
    assert (d,q,r)==(20819,331,126)
    assert julian_from_jdn(epoch+d)==(714,3,20)
    assert jdn_jul(714,3,20)+1==jdn_jul(714,3,21)
    # Other 429 reading has identical INTEGER quotient at this late epoch,
    # but an incompatible fractional remainder.
    assert jz(n,429)==(20819,331,555)
    # New Tang History: "历首有朔虚分百二十六".
    assert r==126

    # From 657 己未, residue D mod60=0→己未, 1→庚申.
    # Manuscript's "从庚申算上" thus uses first count 1=庚申,
    # not count 0=庚申. Weekdays count 0=Moon (Monday), 1=Mars (Tuesday).
    assert d%60==59 and (epoch+d)%7==1
    assert sexagenary_from_jdn(epoch+d)=="戊午"
    assert jz(n+30)==(20849,331,456)
    assert julian_from_jdn(epoch+20849)==(714,4,19)
    # Tang OFFICIAL dates: normal 二月初一 Feb19, leap 二月初一 Mar21,
    # 三月初一 Apr19. This is a different month labelling/inserted leap month.
    assert julian_from_jdn(epoch+d+1)==(714,3,21)
    print("score",{k:v for k,v in scores.items()},
          "11/11-fit offsets",best_offsets[0],"...",best_offsets[-1],
          "count",len(best_offsets))
    print("57yr",{"leaps":leap_months,"N":n,"empty":q,"fraction":r,
                  "elapsed":d,"date":julian_from_jdn(epoch+d),
                  "Ganzhi":sexagenary_from_jdn(epoch+d)})
    print("PASS: exact arithmetic and negative controls; historical 429 register unresolved.")

if __name__=="__main__":
    test()
