#!/usr/bin/env python3
"""J42: Western Xia 1210 calendrical registers & Persian 1272 year-fraction identifiability.

Historical sources:
  Zhang Jian (2022), Xi Xia Yan Jiu 3:26-31, summary:
  https://www.fx361.com/page/2022/0910/11577821.shtml
  https://journal.yuanpingjia.com.cn/Journal/ArticleDetails/435819
  Song 1210 lunar month 9/6-9/8 date conversion:
  https://ctext.org/date.pl?day=43&entityid=919747&if=gb&month=9&remap=gb&year=3
  P4071 930 房日兔 frozen anchor from J31.
  Isahaya (2013), SCIAMVS14, pp185-186 (25 Persian year rows):
  https://www.sciamvs.org/files/SCIAMVS_14_149-258_Isahaya.pdf

CRITICAL:
- 1210 dating was produced by an earlier scholar using calendrical evidence;
  whether lodging helped determine the YEAR is not fully audited. Thus
  3/3 is conditional cross-artifact prediction, NOT proven untouched E3 blind test.
- The archived first catalogue has '壬辰金', but Zhang reads the fragment '水'.
  Record raw/edited/algorithm separately; do not silently replace original!
- 25 k rows all in ONE Persian historical table. Solar-year leap-day model
  below has one FITTED phase; compatibility is NOT an independent manuscript
  validation, nor proof k is a modern Gregorian leap day.
- 1113 sunrise-boundary explanation is MODEL_CANDIDATE, NOT historical finding.
"""
from fractions import Fraction

LODGES28=tuple("角 亢 氐 房 心 尾 箕 斗 牛 女 虚 危 室 壁 奎 娄 胃 昴 毕 觜 参 井 鬼 柳 星 张 翼 轸".split())
LODGES27=tuple(x for x in LODGES28 if x!="牛")
OFFICERS=tuple("建 除 满 平 定 执 破 危 成 收 开 闭".split())
STEMS=tuple("甲 乙 丙 丁 戊 己 庚 辛 壬 癸".split())
BRANCHES=tuple("子 丑 寅 卯 辰 巳 午 未 申 酉 戌 亥".split())
WD=tuple("月 火 水 木 金 土 日".split())
TARGET_STEM=(6,7,4,5,2,3)  # 庚辛戊己丙丁 for 子午...巳亥
ELEM={1:"土",3:"火",5:"水",7:"金",9:"木"}

def julian_jdn(year,month,day):
    a=(14-month)//12
    y=year+4800-a; m=month+12*a-3
    return day+(153*m+2)//5+365*y+y//4-32083

def gz(jdn):
    i=(jdn+49)%60
    return STEMS[i%10]+BRANCHES[i%12],i%12,i%10

def nayin(stem,branch):
    n=(TARGET_STEM[branch%6]-stem)%10+1
    return ELEM[n]

def lodge28_fixed(jdn):
    base=julian_jdn(930,10,3)
    return LODGES28[(LODGES28.index("房")+jdn-base)%28]

def lodge27_continuous_control(jdn):
    base=julian_jdn(930,10,3)
    return LODGES27[(LODGES27.index("房")+jdn-base)%27]

# Actual Zhang 2022 reading. Historical raw catalog differs on middle day.
XIA_1210=[
    (25,"辛卯","木","破","女"),
    (26,"壬辰","水","危","虚"),
    (27,"癸巳","水","成","危"),
]
OLDER_CATALOGUE_ELEMENTS=["木","金","水"]

PERSIAN_633_657=(
 ("shīu",1),("pin",0),("chin",0),("chū",0),("pū",0),
 ("pī",1),("chih",0),("khā’ī",0),("pin",0),("chin",1),
 ("man",0),("wī",0),("kin",0),("chih",1),("pī",0),
 ("tin",0),("shīu",0),("man",1),("chin",0),("chū",0),
 ("pū",0),("pī",1),("chih",0),("khā’ī",0),("pin",0)
)
PERSIAN_NAMES=("kin","chū","man","pin","tin","chih","pū","wī","chin","shīu","khā’ī","pī")

def year_k_pattern(year_fraction,phase):
    """A *hypothesis*: k marks floor accumulator carry of SOLAR year fraction."""
    return tuple(int((phase+(n+1)*year_fraction)//1-(phase+n*year_fraction)//1)
                 for n in range(24))

def possible_phase_intervals(frac,k_flags):
    """Exact search: all possible f change their carry at -n*frac (mod 1)."""
    assert Fraction(0)<frac<Fraction(1)
    breakpoints=sorted({Fraction(0),Fraction(1)} |
                       {(-n*frac)%1 for n in range(26)})
    return [(lo,hi) for lo,hi in zip(breakpoints,breakpoints[1:])
            if year_k_pattern(frac,(lo+hi)/2)==k_flags]

def test():
    assert julian_jdn(930,10,3)==2061016
    assert julian_jdn(1210,9,20)==2163273
    assert [julian_jdn(1210,9,d) for d in (25,26,27)]==[
        2163278,2163279,2163280]
    assert (2163278-2061016)%28==6
    true_labels=[]; old_errors=0
    for d,gz_source,elem_source,officer_source,lodge_source in XIA_1210:
        jd=julian_jdn(1210,9,d)
        g,branch,stem=gz(jd)
        el=nayin(stem,branch)
        inferred_month_builder=(branch-OFFICERS.index(officer_source))%12
        assert g==gz_source
        assert el==elem_source
        assert inferred_month_builder==9 # 酉, not 農曆 month IX => 戌!
        assert lodge28_fixed(jd)==lodge_source
        assert lodge27_continuous_control(jd)!=lodge_source
        true_labels.append(el)
        print("XIA_ONE_FRAGMENT",d,"JUL1210-09-%02d"%d,"JDN",jd,g,
              "NAYIN",el,"JIANCHU",officer_source,"MONTH_BUILD",BRANCHES[inferred_month_builder],
              "SOURCE_LODGE",lodge_source,
              "28_930_FROZEN",lodge28_fixed(jd),
              "27_CONTINUOUS_CONTROL",lodge27_continuous_control(jd))
    assert true_labels==["木","水","水"]
    assert sum(s==t for s,t in zip(true_labels,OLDER_CATALOGUE_ELEMENTS))==2
    assert [lodge27_continuous_control(julian_jdn(1210,9,d)) for d in (25,26,27)]==["昴","毕","觜"]
    assert [lodge28_fixed(julian_jdn(1210,9,d+1)) for d in (25,26,27)]!=["女","虚","危"]
    print("XIA 3/3 28-ANCHOR CONDITIONAL; old catalogue Nayin 2/3 vs Zhang corrected 3/3.")
    print("XIA chronology: CText Song month9 alignment, Xia month label NOT read.")
    print("NOT E3 blind: Zhang's 1210 dating MAY have used mansion sequence.")

    flags=tuple(int(flag) for name,flag in PERSIAN_633_657[:24])
    assert len(PERSIAN_633_657)==25 and sum(flags)==6
    assert [633+n for n,x in enumerate(flags) if x]==[633,638,642,646,650,654]
    for n,(name,flag) in enumerate(PERSIAN_633_657[:-1]):
        observed=(PERSIAN_NAMES.index(PERSIAN_633_657[n+1][0])-
                  PERSIAN_NAMES.index(name))%12
        assert observed==5+flag
    assert 24==sum(1 for _ in range(24))
    print("PERSIA 24/24 within-text +5/+6 transitions, ONE document.")
    tests=(
        (Fraction(609,2500),[(Fraction(1891,2500),Fraction(391,500))]),
        (Fraction(637,2615),[(Fraction(1978,2615),Fraction(409,523))]),
        (Fraction(97,400),[(Fraction(303,400),Fraction(63,80))]),
        (Fraction(1,4),[])
    )
    for alpha,want in tests:
        got=possible_phase_intervals(alpha,flags)
        assert got==want,(alpha,got)
        print("PERSIAN_FRACTION_TEST",str(365+alpha),"phase_intervals",got)
    print("NON-IDENTIFIABILITY: 365.2436, Jin 365.2435946 and 365.2425 all fit with phase; quarter-year does not.")
    print("k as solar leap day is CONDITIONAL model, not proven source definition.")

    jan14=julian_jdn(1113,1,14); jan15=julian_jdn(1113,1,15)
    assert (jan14,jan15)==(2127595,2127596)
    assert gz(jan14)[0]=="戊申" and gz(jan15)[0]=="己酉"
    assert WD[jan14%7]=="火" and WD[jan15%7]=="水"
    ep=julian_jdn(660,2,16)
    assert jan14-ep+1==165427 and jan15-ep+1==165428
    print("1113 RAW DATE: Jan14 戊申 Tue(火) 165427; next civil Jan15 己酉 Wed(水) 165428.")
    print("HYPOTHETICAL predawn split: Jan15 02:00 uses Jan14 old gan-zhi but Jan15 civil JDN; historical use UNPROVEN.")
    print("UNREAD: 1094 original Xia accumulated day, 1240-10-30 original 十二直 ink.")

    try:
        import swisseph as swe
    except ImportError:
        print("SKIP optional modern solar-angle check (pyswisseph unavailable).")
        return
    solar=[]
    for d in (25,26,27):
        jd=swe.julday(1210,9,d,12-105.0/15.0,swe.JUL_CAL)
        longitude=swe.calc_ut(jd,swe.SUN,swe.FLG_MOSEPH)[0][0]%360
        solar.append(longitude)
        assert 165<longitude<195
    assert [round(x,3) for x in solar]==[188.679,189.671,190.663]
    print("MODERN solar tropical ecliptic longitudes (1210 Sep25-27 JUL):",
          [round(x,3) for x in solar],"; seasonal 酉 not lunar month name 戌.")
    print("REMINDER: modern true Sun is not Xia historical algorithm directly.")

if __name__=="__main__":
    test()
