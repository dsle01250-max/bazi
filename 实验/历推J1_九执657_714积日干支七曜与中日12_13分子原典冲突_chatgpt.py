#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""九执历J1：独立积日→干支/七曜→太阳中日十二相，12/900与13/900文献冲突。
E1精确有理数；E2：《开元占经》卷104、《新唐书》卷28下、《畴人传》卷十三。
这不是实测太阳黄经，‘657春分’仅作各方案同一相位基准；
不把唐朝行用历的同名二月朔与九执历闰月默认等同。
参：
https://zh.wikisource.org/wiki/唐開元占經_(四庫全書本)/卷104
https://zh.wikisource.org/wiki/新唐書/卷028下
https://www.chengxua.com/lishi/table_period.html?period=tang5
"""
from fractions import Fraction as F

EPOCH=(657,3,20)             # Julian, 中国二月初一／己未
JDN_EPOCH=1961106
REF_YEAR=F(3652422,10000)   # 仅用于季节等速零点控制，非古历天文星历
STEMS="甲乙丙丁戊己庚辛壬癸"
BRANCHES="子丑寅卯辰巳午未申酉戌亥"
WEEK=("月","火","水","木","金","土","日")

def jd_julian(y,m,d):
    a=(14-m)//12
    z=y+4800-a
    j=m+12*a-3
    return d+(153*j+2)//5+365*z+z//4-32083

def julian_from_jdn(J):
    # Julian calendar inverse; use standard integer algorithm.
    c=J+32082
    d=(4*c+3)//1461
    e=c-(1461*d)//4
    m=(5*e+2)//153
    day=e-(153*m+2)//5+1
    month=m+3-12*(m//10)
    year=d-4800+m//10
    return (year,month,day)

def accum(years,months_since_first=0,day_offset=0,small_constant=429):
    """按卷104：积年*12+入年经过月；7*月+132/228得闰；
       积月30日+当月经过日，再11乘、加差常数/703得小月。
       day_offset=0为历元首日零经过；原文另有一算起月日歧义。
       原文'四百二十九、一百六十九'尚有C版本歧义。
    """
    first=12*years+months_since_first
    leaps=(7*first+132)//228
    months=first+leaps
    before_short=30*months+day_offset
    short=(11*before_short+small_constant)//703
    return before_short-short,leaps,short

def mean_sun(N,numer):
    """文本'推中日'：每积日应减没度q=floor(numer*N/900),
    没分=(rem//15 +30)/60，余度模360后折相（30度）。
    13是《新唐书》‘日去没分九百分度之十三’的对照替换，
    并非声称卷104古刻实字应写13。
    """
    q,rem=divmod(numer*N,900)
    frac=F(rem//15+30,60)
    unwrapped=F(N)-q-frac
    degree=unwrapped%360
    return degree,int(degree//30),unwrapped

def gan_zhi_from_elapsed(N):
    # 657-03-20 己未，按'第一算庚申'则零位是上一日己未。
    k=(55+N)%60
    return STEMS[k%10]+BRANCHES[k%12]

def current_week_from_elapsed(N):
    # 657-03-20 周一；《九执》‘一算荧惑’对应第二日周二。
    return WEEK[N%7]

def spring_sun_ref(N):
    return (F(360)*N/REF_YEAR)%360

def cyclic_diff(a,b):
    return (a-b+180)%360-180

def test():
    assert jd_julian(*EPOCH)==JDN_EPOCH
    assert JDN_EPOCH%7==0   # Julian JDN integer Monday=0
    assert gan_zhi_from_elapsed(0)=="己未"
    assert current_week_from_elapsed(0)=="月"
    assert gan_zhi_from_elapsed(1)=="庚申"
    assert current_week_from_elapsed(1)=="火"
    assert julian_from_jdn(JDN_EPOCH)==EPOCH
    # 不同‘小月加差’候选在此样本不能决定版本
    n57,a,b=accum(57,small_constant=429)
    n57_169,_,_=accum(57,small_constant=169)
    assert n57==n57_169==20819
    assert a==21 and b==331
    assert julian_from_jdn(JDN_EPOCH+n57)==(714,3,20)
    assert gan_zhi_from_elapsed(n57)=="戊午"
    assert current_week_from_elapsed(n57)=="火"
    assert n57%60==59 and n57%7==1
    # 唐朝行用历714常月二月一日：714-02-19己丑周一。
    official_day=jd_julian(714,2,19)-JDN_EPOCH
    assert official_day==20790
    assert gan_zhi_from_elapsed(official_day)=="己丑"
    assert current_week_from_elapsed(official_day)=="月"
    assert official_day!=n57 and n57-official_day==29
    assert mean_sun(n57,12)[0]==F(1255,60)
    assert mean_sun(n57,13)[0]==F(21467,60)
    # 春分附近十天后：两个中日公式会赋予相差一个十二相的区间。
    N=n57+10
    l12,s12,_=mean_sun(N,12)
    l13,s13,_=mean_sun(N,13)
    assert s12==1 and s13==0
    assert 30<l12<31 and 7<l13<8
    assert 9<spring_sun_ref(N)<11
    year_lunar=(F(12)+F(12*7,228))*30*(1-F(11,703))
    year12=360/(1-F(12,900))
    year13=360/(1-F(13,900))
    assert abs(year_lunar-year13)<F(3,100)
    assert abs(year_lunar-year12)>F(38,100)
    # 源于历史词项的相位消融，固定同一个分母、无重新拟合历元。
    for y in (0,1,7,28,57,143,443,793):
        days,*_=accum(y)
        for numerator in (12,13):
            longitude,sign,uncut=mean_sun(days,numerator)
            assert 0<=longitude<360 and sign==int(longitude//30)
    print("PASS | 657-03-20 Julian = 己未 / Monday (conditional zero-based epoch)")
    print("PASS | 714-02-19 Julian = 己丑 / Monday; 唐官方二月初一")
    print("PASS | 57-year 九执 accumulated =",n57, "days -> 714-03-20 戊午/Tuesday")
    print("PASS | intermediate intercalations=",a,"short months=",b)
    print("PASS | historical mean sun (12/900)=",float(mean_sun(n57,12)[0]))
    print("PASS | alternative (13/900)=",float(mean_sun(n57,13)[0]))
    print("PASS | 714-03-30 mean sun 12=",float(l12),"sign0=",s12,
          "; 13=",float(l13),"sign0=",s13)
    print("PASS | reference seasonal solar longitude=",float(spring_sun_ref(N)))
    print("MEAN YEAR (Jiuzhi month operators)=",float(year_lunar))
    print("MEAN YEAR (solar 12/900,13/900)=",float(year12),float(year13))
    for y in (7,28,57,143,443,793):
        n,*_=accum(y)
        reference=spring_sun_ref(n)
        q12=mean_sun(n,12)[0]+F(1,2)
        q13=mean_sun(n,13)[0]+F(1,2)
        print(f"EXTRAPOLATION years={y}, N={n}, drift12={float(cyclic_diff(q12,reference)):.3f}, drift13={float(cyclic_diff(q13,reference)):.3f}")
    print("STOP | historical 'first day' inclusive convention, 429/169 textual variant,")
    print("       solar true-longitude equation, original zero-sign rāśi,")
    print("       and 657-vs-714 epoch attribution remain independently unproven")

if __name__=="__main__":
    test()
