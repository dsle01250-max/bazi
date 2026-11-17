#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P6b: late-Tang/Five Dynasties candidate 大运/小运 inverse chart.

930 P.Ch.4071 transcriptions in Niu 2015, pp419-421 (secondary);
978 Dunhuang S.612 man age1 丙寅, female 壬申 (Niu's quotation).
Chinese small-luck results are nominal-age *candidate*, not a facsimile
confirmation of the missing 930 first-age statement. Season crossings
are MODERN Swiss/Moshier, not reconstructed 930 平气 officials.
"""
from math import floor
import swisseph as swe

STEMS = "甲乙丙丁戊己庚辛壬癸"
BRANCHES = "子丑寅卯辰巳午未申酉戌亥"
LON = 94.66

def gz(i): return STEMS[i%10]+BRANCHES[i%12]
def index_gz(label):
    matches = [i for i in range(60) if gz(i)==label]
    assert len(matches)==1
    return matches[0]
def minor(age, male=True):
    # the S.612 / later ZP specific version
    i=index_gz("丙寅" if male else "壬申")
    return gz((i+(age-1)*(1 if male else -1))%60)
def major(age, first_age=5):
    if age < first_age: return None
    # first luck is birth month 丙戌 advanced one stem+branch, ten-year block
    return gz(index_gz("丁亥")+(age-first_age)//10)
def sun_longitude(jd):return swe.calc_ut(jd,swe.SUN,swe.FLG_MOSEPH)[0][0]%360
def search_jie(longitude,lower,upper):
    jd_lo=swe.julday(*lower,swe.JUL_CAL)
    jd_hi=swe.julday(*upper,swe.JUL_CAL)
    assert sun_longitude(jd_lo)<longitude<sun_longitude(jd_hi)
    for _ in range(48):
        mid=(jd_lo+jd_hi)/2
        if sun_longitude(mid)<longitude:jd_lo=mid
        else:jd_hi=mid
    return (jd_lo+jd_hi)/2
def birth_jd(day):
    return swe.julday(930,10,day,16-LON/15,swe.JUL_CAL)
def main():
    assert [minor(1),minor(50),minor(57)]==["丙寅","乙卯","壬戌"]
    assert [major(a,5) for a in (5,50,54,55)]==["丁亥","辛卯","辛卯","壬辰"]
    assert [major(a,4) for a in (5,50,54,55)]==["丁亥","辛卯","壬辰","壬辰"]
    # The 3 'major' textual anchors are:
    # age5 enters 丁亥 (start-age claim); 50 is 卯; 54 is 辰.
    # In strict literal switching, 5-year start misses the 54-辰 anchor.
    matches5=sum(x==y for x,y in ((major(5,5),"丁亥"),
            (major(50,5)[1],"卯"),(major(54,5)[1],"辰")))
    matches4=sum(x==y for x,y in ((major(5,4),"丁亥"),
            (major(50,4)[1],"卯"),(major(54,4)[1],"辰")))
    assert (matches5,matches4)==(2,3)
    han=search_jie(195,(930,10,3,0),(930,10,5,0))
    dong=search_jie(225,(930,10,25,0),(930,11,15,0))
    assert swe.revjul(dong,swe.JUL_CAL)[0:3]==(930,11,2)
    birth_models={}
    for day in (3,18,19,20):
        jd=birth_jd(day)
        next_jie = han if day==3 else dong
        fixed_to_dong=(dong-jd)/3
        true_next=(next_jie-jd)/3
        birth_models[f"930-10-{day:02d}"]={
            "sun_tropical_deg":round(sun_longitude(jd),6),
            "first_modern_true_jie":"寒露195" if day==3 else "立冬225",
            "days_to_first_jie":round((next_jie-jd),6),
            "age_by_days_div3":round(true_next,6),
            "age_if_from_戌_month_next_立冬":round(fixed_to_dong,6),
        }
    assert .08<birth_models["930-10-03"]["age_by_days_div3"]<.11
    assert 10<birth_models["930-10-03"]["age_if_from_戌_month_next_立冬"]<10.1
    assert 4.9<birth_models["930-10-18"]["age_by_days_div3"]<5.1
    print("SIXTY_CYCLE_GZ age50 minor",minor(50),"age57 minor",minor(57))
    print("MAJOR strict_start5 age5/50/54/55",[major(a,5) for a in (5,50,54,55)])
    print("MAJOR alternate_start4",[major(a,4) for a in (5,50,54,55)])
    print("MAJOR recorded_position_match conditional",matches5,"vs",matches4,
          "BUT latter changes age5 precise switch onset")
    print("JIE_HAN JULIAN_UTC",swe.revjul(han,swe.JUL_CAL))
    print("JIE_DONG JULIAN_UTC",swe.revjul(dong,swe.JUL_CAL))
    print("BIRTH_MODELS",birth_models)
    print("LIMITS: birth Oct18 candidate not observed in original header;",
          "930 solar-birth jie timing is MODERN control, not historical 平气;",
          "no direct S.612 facsimile read; P4071 one versus two clients UNRESOLVED")
if __name__=="__main__":main()
