#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J28: independent stem-count Nayin generator + three incompatible lodge functions.
Sources: 五行精紀 vol1 論六甲納音法; 唐六典 vol14;
大集經 vol42 九月 black/white lunar half; P4071 930-10-03 Julian.
Historical interpretation is distinct from reproducible arithmetic.
"""
from collections import Counter

STEMS="甲乙丙丁戊己庚辛壬癸"
BRANCHES="子丑寅卯辰巳午未申酉戌亥"
SONG_NAMES=tuple("""
海中金 炉中火 大林木 路旁土 剑锋金 山头火
涧下水 城头土 白蜡金 杨柳木 井泉水 屋上土
霹雳火 松柏木 长流水 沙中金 山下火 平地木
壁上土 金箔金 覆灯火 天河水 大驿土 钗钏金
桑柘木 大溪水 沙中土 天上火 石榴木 大海水
""".split())
# J27 P.Ch.3175 normalized thirty-pair element sequence. Electronic
# witness needs original-image check (e.g., a nonstandard 壬辰癸酉 label).
P3175_ELEMENTS=tuple("""
金 火 木 土 金 火 水 土 金 木 水 土 火 木 水
金 火 木 土 金 火 水 土 金 木 水 土 火 木 水
""".split())
# The six BRANCH classes each choose a target HEAVENLY STEM.
TARGET={0:6,6:6,1:7,7:7,2:4,8:4,3:5,9:5,4:2,10:2,5:3,11:3}
BY_COUNT={1:"土",3:"火",5:"水",7:"金",9:"木"}
NINTH_BLACK="毕 觜 参 井 鬼 柳 星 张 翼 轸 角 亢 氐 房 心".split()
NINTH_WHITE="尾 箕 斗 牛 女 虚 危 室 辟 奎 娄 胃 昴 毕 觜".split()

def ganzhi(i):
    return STEMS[i%10]+BRANCHES[i%12]
def stem_count_and_element(i):
    stem,branch=i%10,i%12
    count=(TARGET[branch]-stem)%10+1  # includes BOTH endpoints
    return count,BY_COUNT[count]
def source_nayin_lodge(month,half,day):
    """The explicit 大集经 table for month=9, not a longitude calculation.
    '辟' is preserved as the scripture reading rather than silently changing
    to standardized '壁' in the source data.
    """
    if month!=9 or half not in ("black","white") or not 1<=day<=15:
        raise ValueError("This program only encodes ninth-month witnessed entries")
    return (NINTH_BLACK if half=="black" else NINTH_WHITE)[day-1]
def phase_from_solar_lunar_longitude(sun,moon):
    elongation=(moon-sun)%360
    if 0<elongation<180: return "white"
    if 180<elongation<360: return "black"
    return "boundary"
def verify():
    assert len(SONG_NAMES)==len(P3175_ELEMENTS)==30
    assert "申" not in STEMS and "申" in BRANCHES
    assert ganzhi(0)=="甲子" and ganzhi(59)=="癸亥"
    results=[]
    for i in range(60):
        n,element=stem_count_and_element(i)
        assert n in (1,3,5,7,9)
        assert element==SONG_NAMES[i//2][-1]
        assert element==P3175_ELEMENTS[i//2]
        assert stem_count_and_element(i)[1]==stem_count_and_element((i+60)%60)[1]
        results.append(element)
    assert all(results[i]==results[i+1] for i in range(0,60,2))
    assert Counter(results)==dict.fromkeys("金火木土水",12)
    assert [stem_count_and_element(i) for i in (0,2,4)]==[(7,"金"),(3,"火"),(9,"木")]
    assert source_nayin_lodge(9,"black",9)=="翼"
    assert source_nayin_lodge(9,"white",9)=="辟"  # 壁 in standardized mansion spelling
    assert source_nayin_lodge(9,"black",14)=="房"
    assert source_nayin_lodge(9,"white",14)=="毕"
    # Rechecked in J28 with Swiss Ephemeris/Moshier 2.10.03, Julian date.
    # Keep built-in regression values for environments without pyswisseph.
    sun=194.6875403437467
    moon=294.8749825684261
    elong=(moon-sun)%360
    assert 99<elong<102 and phase_from_solar_lunar_longitude(sun,moon)=="white"
    assert source_nayin_lodge(9,phase_from_solar_lunar_longitude(sun,moon),9)=="辟"
    assert source_nayin_lodge(9,"black",9)!="辟"
    try:
        import swisseph as swe
    except ImportError:
        print("OPTIONAL Swiss Ephemeris unavailable: saved longitude regression only")
    else:
        jd=swe.julday(930,10,3,9,swe.JUL_CAL)
        m=swe.calc_ut(jd,swe.MOON,swe.FLG_MOSEPH)[0][0]
        s=swe.calc_ut(jd,swe.SUN,swe.FLG_MOSEPH)[0][0]
        assert abs(m-moon)<0.02 and abs(s-sun)<0.02
        assert phase_from_solar_lunar_longitude(s,m)=="white"
    print("PASS: 六微旨論 target-stem inclusive arithmetic yields all 60/60 Song elements")
    print("PASS: J27 normalized P3175 element sequence agrees 30/30 (NOT visual paleography)")
    print("PASS: 9th-month scripture black day9=翼, white day9=辟(壁)")
    print("NEGATIVE: 930-10-03 at UTC09 is waxing/WHITE (elongation %.6f°), not black" % elong)
    print("UNRESOLVED: Indian month-number mapping, 唐六典月之宿 identity, historical copyist")
if __name__=="__main__":
    verify()
