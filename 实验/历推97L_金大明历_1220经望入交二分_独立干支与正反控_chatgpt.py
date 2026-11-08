#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推97L：以《金史》卷21/22的原历元/朔实/交终执行1220经望算例。
用途：证明经望日期、未经校正的入交食分与史料数量级吻合。
不是金《大明历》的【定望/食甚】最终算草；不使用NASA食甚倒灌参数。
全部关键运算以Fraction精确计算，阳历JDN/干支仅作独立日期映射。
作者 ChatGPT-Web | 2026-11-08 | repo dsle01250-max/bazi
出处：金史21 WYG 2b/3a/4a、22 WYG 1b/2a/14a/14b/16b/19b
"""
from fractions import Fraction as Q

DAY = Q(5230)
YEAR_BASE_1180 = 88639656
TARGET_YEAR = 1220
REFERENCE_YEAR = 1180
YEAR_UNITS = Q(1910224)  # 岁实
LUNATION = Q(154445)    # 朔实
FULL_HALF = LUNATION / 2 # 望策 14日,余4002分45秒(秒母90) = 77222.5
NODE_PERIOD = Q(142319) + Q(9368,10000) # 交终 27日余1109秒9368
NODE_SYNODIC_DIFF = LUNATION - NODE_PERIOD
MOON_ECLIPSE_LIMIT = Q(5100)
MOON_ECLIPSE_DENOMINATOR = Q(340)

STEMS="甲乙丙丁戊己庚辛壬癸"
BRANCHES="子丑寅卯辰巳午未申酉戌亥"

def sex_name(i):
    return STEMS[i%10]+BRANCHES[i%12]

def jd_julian(y,m,d):
    a=(14-m)//12; yy=y+4800-a; mm=m+12*a-3
    return d+(153*mm+2)//5+365*yy+yy//4-32083

def jd_gregorian(y,m,d):
    a=(14-m)//12; yy=y+4800-a; mm=m+12*a-3
    return d+(153*mm+2)//5+365*yy+yy//4-yy//100+yy//400-32045

# Independent externally attested anchor 2000-01-01 Gregorian = 戊午日 index54.
ANCHOR_JD = jd_gregorian(2000,1,1)
ANCHOR_SEX = 54

def date_sex_jul(y,m,d):
    return (ANCHOR_SEX+jd_julian(y,m,d)-ANCHOR_JD)%60

def ancient_day_state(t):
    q,rem=divmod(Q(t),DAY)
    return int(q)%60,rem

def clock(rem):
    sec=float(Q(rem)*86400/DAY)
    hh=sec//3600; mm=(sec%3600)//60
    return "%02d:%02d:%06.3f"%(int(hh),int(mm),sec%60)

def ancient_from_year(year):
    # 1220庚辰岁：距1180大定庚子+40；该「天正」在1219岁末。
    y=YEAR_BASE_1180+(year-REFERENCE_YEAR)
    t=Q(y)*YEAR_UNITS
    m0=t-(t%LUNATION) # 天正经朔，先除朔实取余再减积年
    return t,m0

def phase(m0,lunation_number):
    return m0+lunation_number*LUNATION+FULL_HALF

def mean_zhongqi_check(t,m0,month_number):
    # 仅构造平均中气作为候选闰月检查，不是定朔定气最终历史月序。
    start=m0+month_number*LUNATION
    stop=start+LUNATION
    qi=t+month_number*YEAR_UNITS/12
    return start<=qi<stop

def test():
    assert jd_gregorian(2000,1,1)==2451545
    assert date_sex_jul(1219,12,15)==35
    assert date_sex_jul(1220,6,17)==40
    assert NODE_SYNODIC_DIFF == Q(2)*DAY+Q(1665)+Q(632,10000)
    assert FULL_HALF == Q(14)*DAY + Q(4002)+Q(45,90)
    correct_quarter = Q(7)*DAY+Q(2001)+Q(45,2*90)
    wrong_21_transcription = Q(7)*DAY+Q(2002)+Q(45,2*90)
    assert 4*correct_quarter==LUNATION
    assert 2*correct_quarter==FULL_HALF
    assert 2*wrong_21_transcription-FULL_HALF==Q(2)
    # 4 quarters using the "二千二" witness yield 4古分 excess.
    assert 4*wrong_21_transcription-LUNATION==Q(4)

    t,m0=ancient_from_year(TARGET_YEAR)
    wi,wrem=ancient_day_state(t)
    assert wi==35 and wrem==2054
    # Reconstruct the seasonal date from fixed ganzhi anchor, not an eclipse date.
    dec_days=[d for d in range(1,32) if date_sex_jul(1219,12,d)==wi]
    assert dec_days==[15]
    jul_winter_jd=jd_julian(1219,12,15)

    # Month count: 十一月 n0, 十二月 n1, 正月 n2, ... 五月 n6
    # only conditional until true 定朔/无中气 rule is executed.
    assert all(mean_zhongqi_check(t,m0,i) for i in range(7))

    full=phase(m0,6)
    fi,frem=ancient_day_state(full)
    assert fi==40 and frem==Q(7925,2)
    absolute_day_offset=int(full//DAY)-int(t//DAY)
    assert absolute_day_offset==185
    predicted_julian_jd=jul_winter_jd+absolute_day_offset
    assert predicted_julian_jd==jd_julian(1220,6,17)

    # 金史22「求朔望入交」：天正经朔积分依交终减余，
    # each 朔 adds 交朔=朔实−交终, then 望 adds 交望=朔实/2.
    phase_nodal=full%NODE_PERIOD
    from_ancient_node=(m0%NODE_PERIOD+6*NODE_SYNODIC_DIFF+FULL_HALF)%NODE_PERIOD
    assert phase_nodal==from_ancient_node==Q(43419368,10000)
    assert phase_nodal<MOON_ECLIPSE_LIMIT
    # CONDITIONAL uncorrected bridge: do NOT silently identify this raw
    # 经望入交 as the corrected 去交前后分 in the final ancient eclipse formula.
    raw_eclipse_dafen=(MOON_ECLIPSE_LIMIT-phase_nodal)/MOON_ECLIPSE_DENOMINATOR
    assert raw_eclipse_dafen==Q(947579,425000)
    assert Q(2)<raw_eclipse_dafen<Q(5,2)

    print("PASS 1220年天正（1219年冬至）:")
    print("  base year",YEAR_BASE_1180,"+40=",YEAR_BASE_1180+40)
    print("  冬至",sex_name(wi),"古小余",wrem,"换算",clock(wrem),"Julian 1219-12-15")
    print("  不含中途闰月的平均中气候选: 十一→十二→正→二→三→四→五月 7/7")
    print("  五月经望",sex_name(fi),"小余",frem,"换算",clock(frem),
          "Julian 1220-06-17 [no modern eclipse time was used]")
    print("  经望入交",phase_nodal,"古分；节点周期",
          float(NODE_PERIOD/DAY),"日")
    print("  条件未经校正月食大分",float(raw_eclipse_dafen),
          "(reported 2分 is historical text; this is NOT its full derivation)")
    print("  刻本疑点：《金史》21 象策余2002 vs 《金史》22 2001：")
    print("  只有2001满足4象策=朔实, 2象策=望策；2002四象差",
          4*wrong_21_transcription-LUNATION,"古分")
    print("  经望至次日子正尚差古分",DAY-frem,"约时",
          float((DAY-frem)*24/DAY),
          "小时：不能以现代NASA或假设朓朒直接填充")
    print("OPEN: 金史21气表/22转定分表完整原印数据、定望更正、")
    print("      入交定日、金历食甚小余、旧金历参考经度、古历日界")
    print("CAUTION: no stand-alone Jin Daming 1220 finalized eclipse forecast achieved.")

if __name__=="__main__":
    test()
