#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J27: Kaiyuan Zhanjing 104 historic worked registers + versioned Nayin/Luming.
Python stdlib only. Any final 欠夜/積日 is a labelled *conditional parsing*,
not a verified ancient result or an actual 714 Gregorian/Julian birth date.
Historical core: 唐六典14; P.Ch.3175; 南宋五行精紀1/10.
"""
from dataclasses import dataclass
from math import lcm

STEMS="甲乙丙丁戊己庚辛壬癸"
BRANCHES="子丑寅卯辰巳午未申酉戌亥"
NAYIN_SONG=tuple("""
海中金 炉中火 大林木 路旁土 剑锋金 山头火
涧下水 城头土 白蜡金 杨柳木 井泉水 屋上土
霹雳火 松柏木 长流水 沙中金 山下火 平地木
壁上土 金箔金 覆灯火 天河水 大驿土 钗钏金
桑柘木 大溪水 沙中土 天上火 石榴木 大海水
""".split())
P3175_ELEMENTS=tuple("""
金 火 木 土 金 火 水 土 金 木
水 土 火 木 水 金 火 木 土 金
火 水 土 金 木 水 土 火 木 水
""".split())
P3175_SELECTED={0:"石中金",1:"申宿火",2:"卧生木"}
# "迸河/湴河/泄河" not adjudicated; "月之宿" not mapped to 27 vs 28.
LIUDIAN_SIX=("禄","命","驿马","纳音","第五项异文","月之宿")

def ganzhi(i):
    i=i%60
    return STEMS[i%10]+BRANCHES[i%12]

def index_of_ganzhi(label):
    names=[ganzhi(i) for i in range(60)]
    return names.index(label)

def nayin(label):
    idx=index_of_ganzhi(label)
    return {"pair_index":idx//2,"element":NAYIN_SONG[idx//2][-1],
            "south_song_image_name":NAYIN_SONG[idx//2]}

@dataclass(frozen=True)
class Ledger:
    years: int
    preleap_months: int
    intercalated_months: int
    intercalation_remainder: int
    accumulated_months: int
    nominal_tithi_days: int

def jiuzhi_known_front(year_register=57):
    """卷104: 开元二年57算，三月五日 adds a month and five lunar day counts."""
    pre=12*year_register+1
    intercalated, rem=divmod(pre*7+132,228)
    months=pre+intercalated
    return Ledger(year_register,pre,intercalated,rem,months,months*30+5)

def conditional_empty_day_model(ledger, reading):
    """Hypothesis H_A: divmod(11*B+429+c,703), c=160 or 169.
    Ancient syntax/placement not verified. This is a sensitivity test ONLY.
    """
    if reading not in (160,169):
        raise ValueError("Only documented rival readings 160/169")
    missing,small=divmod(11*ledger.nominal_tithi_days+429+reading,703)
    return {"reading":reading,"欠夜_if_HA":missing,"小余_if_HA":small,
            "積日_if_HA":ledger.nominal_tithi_days-missing}

def other_parse_model(ledger, reading):
    """Adversarial parsing control: 429 not inside the numerator."""
    missing, small=divmod(11*ledger.nominal_tithi_days+reading,703)
    return ledger.nominal_tithi_days-missing,small

def julian_jdn(y,m,d):
    a=(14-m)//12
    yy,mm=y+4800-a,m+12*a-3
    return d+(153*mm+2)//5+365*yy+yy//4-32083

def test():
    assert len(NAYIN_SONG)==len(P3175_ELEMENTS)==30
    labels=[ganzhi(i) for i in range(60)]
    assert len(set(labels))==60
    assert all(NAYIN_SONG[i][-1]==P3175_ELEMENTS[i] for i in range(30))
    assert len(set(LIUDIAN_SIX))==6
    for i,song in P3175_SELECTED.items():
        assert song!=NAYIN_SONG[i] and song[-1]==NAYIN_SONG[i][-1]
    for i in range(60):
        a=nayin(labels[i])
        assert a==nayin(ganzhi(i+60))
        if i%2==0: assert a==nayin(labels[i+1])
    assert nayin("甲子")["south_song_image_name"]=="海中金"
    assert nayin("己巳")["south_song_image_name"]=="大林木"
    assert nayin("庚午")["south_song_image_name"]=="路旁土"
    assert nayin("壬寅")["south_song_image_name"]=="金箔金"
    # Labels attached to 930/986/1171 are MODERN SONG-TABLE RETROFITS.
    assert ganzhi((julian_jdn(930,10,3)+49)%60)=="己巳"
    assert ganzhi((julian_jdn(986,2,12)+49)%60)=="庚午"
    assert ganzhi((julian_jdn(1171,10,31)+49)%60)=="壬寅"
    x=jiuzhi_known_front(57)
    assert (x.preleap_months,x.intercalated_months,x.intercalation_remainder,
            x.accumulated_months,x.nominal_tithi_days)==(685,21,139,706,21185)
    r160=conditional_empty_day_model(x,160)
    r169=conditional_empty_day_model(x,169)
    assert (r160["欠夜_if_HA"],r160["小余_if_HA"],r160["積日_if_HA"])==(332,228,20853)
    assert (r169["欠夜_if_HA"],r169["小余_if_HA"],r169["積日_if_HA"])==(332,237,20853)
    assert r169["小余_if_HA"]-r160["小余_if_HA"]==9
    assert other_parse_model(x,160)==(20854,502)
    assert other_parse_model(x,169)==(20854,511)
    # The competing "already next 乙卯 year" branch should not be silently merged.
    y=jiuzhi_known_front(58)
    assert (y.preleap_months,y.intercalated_months,y.intercalation_remainder,
            y.accumulated_months,y.nominal_tithi_days)==(697,21,223,718,21545)
    assert conditional_empty_day_model(y,160)["積日_if_HA"]==21208
    assert conditional_empty_day_model(y,169)["小余_if_HA"]==682
    assert lcm(60,7,28)==420
    print("PASS J27 historically EXPLICIT front registers: 685 -> 21 leap -> 706 -> 21185")
    print("H_A ONLY: 57 registers, +429+160/169 => 欠夜332, 小余228/237, 积日20853")
    print("NEGATIVE: moving 429 yields candidate 积日20854; original ancient syntax unresolved")
    print("PASS J27 year-58 rival branch front registers: 697 -> 21 -> 718 -> 21545")
    print("PASS J27 60 Ganzhi, 30 Song Nayin images vs 948 P3175 element labels")
    print("PASS J27 old P3175 examples != Song images despite equal 金/火/木")
    print("NOT PROVEN: 唐六典 月之宿=九执27天文月宿 or 28日宿直")
    print("NOT PROVEN: original P4071 積日22073/實仇日15873 generator, full 714 九执")
if __name__=="__main__":
    test()
