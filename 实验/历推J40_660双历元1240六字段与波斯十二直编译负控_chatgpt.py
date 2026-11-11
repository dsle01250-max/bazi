#!/usr/bin/env python3
"""J40: Historical-calendar source-controlled arithmetic and transregional choice-day modules.

Historical text sources, NOT six independent historical witnesses:
- Takesako, 符天暦法の復元, 数学史研究 223 (2022) pp11-12:
  https://www.kotenmon.com/dld/papers/223.pdf
  Japanese 1240 calendar reverse-side: lunar 10/16 丙午, 木, 參, 水, 危;
  580 years, accumulated 212105 days.  The 1164 seasonal epoch was
  660-02-18 Julian (雨水); the 1240 civil day epoch 660-02-16 Julian.
- Isahaya, The Tarikh-i Qita in the Zij-i Ilkhani, SCIAMVS 14 (2013)
  pp185, 207-208:
  https://www.sciamvs.org/files/SCIAMVS_14_149-258_Isahaya.pdf
  Persian 1272 edited text: 12 建除 duty officers, day choice and a
  SPECIAL repeat-previous-duty rule at specified odd solar-term boundaries.
- 金史/卷21: Jin calendrical constants in day divisions of 5230.

Units: Julian calendar (NOT proleptic Gregorian), JDN integer for civil day.
No astronomical source of the 1113 one-day anomaly is presumed.
All 'boundary' examples below are SYNTHETIC / NON-HISTORICAL DATE tests.
"""
from fractions import Fraction

LODGES28 = tuple("角 亢 氐 房 心 尾 箕 斗 牛 女 虚 危 室 壁 奎 娄 胃 昴 毕 觜 参 井 鬼 柳 星 张 翼 轸".split())
LODGES27 = tuple(x for x in LODGES28 if x != "牛")
MONTH_START27 = dict(enumerate("室 奎 胃 毕 参 鬼 张 角 氐 心 斗 虚".split(), 1))
OFFICERS = tuple("建 除 满 平 定 执 破 危 成 收 开 闭".split())
STEMS = tuple("甲 乙 丙 丁 戊 己 庚 辛 壬 癸".split())
BRANCHES = tuple("子 丑 寅 卯 辰 巳 午 未 申 酉 戌 亥".split())
NAYIN_TARGET_STEM_BY_BRANCH_MOD6 = (6, 7, 4, 5, 2, 3)
NAYIN_ELEM_BY_COUNT = {1:"土", 3:"火", 5:"水", 7:"金", 9:"木"}

def julian_jdn(y, m, d):
    a = (14-m)//12
    Y, M = y+4800-a, m+12*a-3
    return d+(153*M+2)//5+365*Y+Y//4-32083

def gregorian_jdn(y, m, d):
    a = (14-m)//12
    Y, M = y+4800-a, m+12*a-3
    return d+(153*M+2)//5+365*Y+Y//4-Y//100+Y//400-32045

def ganzhi_index(jdn): return (jdn+49)%60
def ganzhi(jdn):
    i = ganzhi_index(jdn)
    return STEMS[i%10]+BRANCHES[i%12]
def weekday(jdn): return tuple("月 火 水 木 金 土 日".split())[jdn%7]
def nayin_element(gz_index):
    stem, branch = gz_index%10, gz_index%12
    target = NAYIN_TARGET_STEM_BY_BRANCH_MOD6[branch%6]
    count = (target-stem)%10+1
    return NAYIN_ELEM_BY_COUNT[count]
def lodge27(lunar_month, day):
    i = LODGES27.index(MONTH_START27[lunar_month])
    return LODGES27[(i+day-1)%27]
def officer(month_builder_branch, day_branch):
    return OFFICERS[(day_branch-month_builder_branch)%12]
def inclusive_accumulated(jdn, epoch):
    return jdn-epoch+1

def test():
    civil_epoch=julian_jdn(660,2,16)
    qi_epoch=julian_jdn(660,2,18)
    eclipse_day=julian_jdn(1240,11,1)
    late_japan=julian_jdn(1268,8,6)
    early_japan=julian_jdn(1113,1,14)
    assert (civil_epoch,qi_epoch,eclipse_day,late_japan,early_japan)==(
        1962169,1962171,2174273,2184413,2127595)
    assert qi_epoch-civil_epoch==2
    assert inclusive_accumulated(eclipse_day,civil_epoch)==212105
    assert inclusive_accumulated(eclipse_day,qi_epoch)==212103
    assert inclusive_accumulated(late_japan,civil_epoch)==222245
    assert inclusive_accumulated(early_japan,civil_epoch)==165427
    assert 165428-inclusive_accumulated(early_japan,civil_epoch)==1
    assert late_japan-eclipse_day==222245-212105==10140
    assert early_japan-eclipse_day==165427-212105 # one-day residual remains
    assert gregorian_jdn(1240,11,1)!=eclipse_day
    assert ganzhi(civil_epoch)=="壬寅" and weekday(civil_epoch)=="日"
    assert ganzhi(eclipse_day)=="丙午" and weekday(eclipse_day)=="木"
    assert ganzhi_index(eclipse_day)==42
    assert lodge27(10,1)=="心"
    assert lodge27(10,16)=="参"
    assert nayin_element(ganzhi_index(eclipse_day))=="水"
    assert officer(11,6)=="危"  # Month 10 建亥 / day 丙午 branch 午
    print("E1/B 1240 six fields: accumulated 212105; 丙午; 木; 参; 水; 危")
    print("Epoch negative control: civil + inclusive 212105, qi-rainwater + inclusive 212103")
    print("1113 one-day disagreement PRESERVED: original 165428 vs predicted 165427")

    # Sun-year arithmetic from 1164 author's reading; NOT same constants by fiat.
    assert 504*Fraction(3652450,10000)==Fraction(18408348,100)
    assert 504*(Fraction(3652450,10000)-Fraction(3652448,10000))==Fraction(63,625)
    # Three successive independent regime labels: arithmetic JDN, monthly 27 mansion,
    # monthly 12 duties, and code-derived Nayin.

    jin_year=Fraction(1910224,5230)
    jin_lunation=Fraction(154445,5230)
    persian_year=Fraction(3652436,10000)
    persian_lunation=Fraction(295306,10000)
    assert jin_year==365+Fraction(1274,5230)
    assert jin_lunation==29+Fraction(2775,5230)
    assert persian_year-jin_year==Fraction(7,1307500)
    assert persian_lunation-jin_lunation==Fraction(19,2615000)
    assert round(float(jin_year),4)==float(persian_year)
    assert round(float(jin_lunation),4)==float(persian_lunation)
    print("Jin to Persian 10000-day parts: year and lunation both round correctly")
    print("year residual seconds",float((persian_year-jin_year)*86400))
    print("lunation residual seconds",float((persian_lunation-jin_lunation)*86400))
    # Auxiliary 248/9 day per period is not identical to 27.5546.
    assert Fraction(248,9)-Fraction(275546,10000)==Fraction(43,45000)
    print("distinct anomalistic counters: 248/9 - 27.5546 =",
          float(Fraction(43,45000)*86400),"seconds")

    assert len(OFFICERS)==12 and OFFICERS[7]=="危"
    # The Persian 12 duties include preference categories, preserved in source.
    colors={"black":("建","满","平","收"),
            "yellow":("除","定","执","危"),
            "white":("成","开"),
            "inauspicious":("破","闭")}
    assert set.union(*(set(v) for v in colors.values()))==set(OFFICERS)
    assert sum(len(v) for v in colors.values())==12

    # Illustrative recurrence only. No actual 1272 dates are being fabricated.
    previous=OFFICERS.index("危")
    odd_solar_term_boundary=previous # exceptional repeat of previous officer
    following_day=(odd_solar_term_boundary+1)%12
    unmodified_day=(previous+1)%12
    assert OFFICERS[odd_solar_term_boundary]=="危"
    assert OFFICERS[unmodified_day]=="成"
    assert OFFICERS[following_day]=="成"
    assert odd_solar_term_boundary!=unmodified_day
    print("SYNTHETIC odd-Jie boundary: 危->危(repeat)->成; normal 危->成")
    print("No original 1094 Western-Xia accumulated-day number has been read.")
    print("J40 historical provenance: academic transcriptions; no artifact scan eye-verified.")

if __name__=="__main__":
    test()
