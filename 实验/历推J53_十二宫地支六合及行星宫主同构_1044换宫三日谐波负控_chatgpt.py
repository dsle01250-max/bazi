#!/usr/bin/env python3
"""J53: Song Liuren Aries=Xu / Greek-Arabic zodiac, separate solar ingress
zero point from zodiac label, and check classical seven-planet domiciles.

Sources:
- Wujing Zongyao (Siku) houji 20: 1044 12 after-mid-qi days, zodiac labels.
- Shen Kuo Mengxi Bitan 7: 六壬合神 vs 太阳过宫 and precession.
- Jin Shi 21: daily solar lodge longitude -> ingression by interpolation.
- Ptolemy Tetrabiblos I.10/14/17, seasonal zodiac and domiciles.
- al-Biruni Kitab al-Tafhim 1029 §§380/440 (1934 Wright edition).
- Wan Minying Xingxue Dacheng v5 and v11-12, planetary sign rulers.

NOT historical multi-civilization blind charts: 12 mappings + 12 domiciles are
within-text structural checks; not 24 historical independent observations.
"""
from math import sin,cos,pi,sqrt,hypot
BRANCHES="子丑寅卯辰巳午未申酉戌亥"
ZODIAC=["白羊","金牛","双子","巨蟹","狮子","室女","天秤","天蝎","人马","摩羯","宝瓶","双鱼"]
CI=["降娄","大梁","实沈","鹑首","鹑火","鹑尾","寿星","大火","析木","星纪","玄枵","娵訾"]
RULERS=["火","金","水","月","日","水","金","火","木","土","土","木"]
MIDQI=["雨水","春分","谷雨","小满","夏至","大暑","处暑","秋分","霜降","小雪","冬至","大寒"]
INGRESS_DELAY_1044=[1,3,5,5,6,3,4,8,10,8,4,1]

def zodiac_to_jiang(i): return BRANCHES[(10-i)%12]
def zodiac_to_yuejian_at_zhongqi(i): return BRANCHES[(3+i)%12]
def seasonal_harmonic(days):
    """First-order illustrative diagnostic, NOT historical solar equation."""
    assert len(days)==12
    mean=sum(days)/12
    c=sum(x*cos(2*pi*i/12) for i,x in enumerate(days))*2/12
    s=sum(x*sin(2*pi*i/12) for i,x in enumerate(days))*2/12
    estimated=[mean+c*cos(2*pi*i/12)+s*sin(2*pi*i/12) for i in range(12)]
    rmse=sqrt(sum((a-b)**2 for a,b in zip(days,estimated))/12)
    mean_rmse=sqrt(sum((v-mean)**2 for v in days)/12)
    return mean,hypot(c,s),rmse,mean_rmse

def run():
    pairs=set()
    for i,(z,ci,planet) in enumerate(zip(ZODIAC,CI,RULERS)):
        month=zodiac_to_yuejian_at_zhongqi(i)
        jiang=zodiac_to_jiang(i)
        assert (BRANCHES.index(month)+BRANCHES.index(jiang))%12==1
        pairs.add(tuple(sorted((month,jiang))))
        print("ZODIAC_PLANET_MAP",i,z,ci,"month_build",month,
              "month_general",jiang,"ruler",planet)
    assert len(pairs)==6 and len(ZODIAC)==len(CI)==len(RULERS)==12
    assert zodiac_to_jiang(0)=="戌" and zodiac_to_jiang(6)=="辰"
    assert (zodiac_to_yuejian_at_zhongqi(0),
            zodiac_to_jiang(0))==("卯","戌")
    # Ptolemy's + al-Biruni's canonical domicile sequence as independent
    # publications preserving ONE broader classical tradition, not two
    # unrelated inventions.
    GRAECO_ARABIC=["火","金","水","月","日","水","金","火","木","土","土","木"]
    assert RULERS==GRAECO_ARABIC
    shifted={k:sum(RULERS[i]==GRAECO_ARABIC[(i+k)%12]
                   for i in range(12)) for k in range(12)}
    assert shifted[0]==12 and max(shifted[k] for k in range(1,12))==2
    print("DOMICILES_TRUE_ALIGNMENT",shifted[0],"/12",
          "OTHER_11_CYCLIC_OFFSETS_MATCHES",shifted,
          "NOT 12 independent cross-language historical witnesses")
    assert len(MIDQI)==12 and len(INGRESS_DELAY_1044)==12
    assert sum(INGRESS_DELAY_1044)==58
    print("1044_RISK_NONZERO_TROPICAL_ZERO_DELAY",
          "spring",INGRESS_DELAY_1044[1],
          "autumn",INGRESS_DELAY_1044[7],
          "both must be 0 if same true equinox and tropical zero")
    # Pair opposite seasons in 6 months. For a uniform shift plus a
    # 1st annual harmonic these sums must all equal twice the mean.
    pair_sums=[INGRESS_DELAY_1044[i]+INGRESS_DELAY_1044[i+6]
               for i in range(6)]
    assert pair_sums==[5,11,15,13,10,4]
    mean,amp,fit_rmse,const_rmse=seasonal_harmonic(INGRESS_DELAY_1044)
    assert abs(mean-4.833333333333333)<1e-12
    assert abs(amp-2.404804205743)<1e-9
    assert abs(fit_rmse-2.060909327192)<1e-9
    assert abs(const_rmse-2.671869923647)<1e-9
    print("1044_DELAY_SUM",sum(INGRESS_DELAY_1044),"mean",mean,
          "opposite_pair_sums",pair_sums,"first_harmonic_amp",round(amp,6),
          "rmse",round(fit_rmse,6),
          "uniform_shift_rmse",round(const_rmse,6))
    print("INTERPRETATION: rules out strict instantaneous tropical=qi for",
          "recorded 1044 +3 and +8; does NOT separately identify precession,",
          "historical mean qi phase, fixed-lodge boundary, or text errors")
    print("JIN_SHI_21: ingress times calculated from star-lodge thresholds",
          "and daily solar motion; this script has NO calibrated Jin ephemeris",
          "nor historically independent source of solar degrees.")
    print("UNREAD: 1044/1045 Liao primary rubbings, authentic Liao qi;",
          "no E5 common Indian/Greek/Arabic/Song ancestor inferred.")
if __name__=="__main__":
    run()
