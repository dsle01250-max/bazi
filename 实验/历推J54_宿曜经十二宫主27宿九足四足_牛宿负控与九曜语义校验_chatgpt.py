#!/usr/bin/env python3
"""J54 reconstruction of Buddhist zodiac domiciles and 27-naksatra/pada grid.

Primary T1299, Xuyaojing vol 1, dated on its *received* title/foreword to
759 translation (Amoghavajra) + 764 Yang Jingfeng annotations.
Earlier 720s T1796 Mahavairocana commentary vol4 states 27*4=12*9=108.
Greek Ptolemy Tetrabiblos I.17 and Arabic al-Biruni §440 compare
planetary domiciles, NOT dated horoscopes or real ecliptic longitudes.

The 28 Chinese unequal lodge widths cannot be set to 4 pada each while
retaining 108: 28*4=112. The T1299 opening prologue includes 牛 while
its 27-naksatra/12-sign table omits 牛; preserve this manuscript anomaly.
No materialized historical manuscript, independent natal chart, or sidereal
zero point is verified by this program.
"""
from collections import Counter

# Exact T1299 record order starts with LEO, not Aries.
# (sign, original planetary ruler as canonical Chinese seven-luminary code,
#  [(named naksatra, number of Pada units assigned to this sign),...])
RECORDS=[
 ("狮子","日",[("星",4),("张",4),("翼",1)]),
 ("室女","水",[("翼",3),("轸",4),("角",2)]),
 ("天秤","金",[("角",2),("亢",4),("氐",3)]),
 ("天蝎","火",[("氐",1),("房",4),("心",4)]),
 ("人马","木",[("尾",4),("箕",4),("斗",1)]),
 ("摩羯","土",[("斗",3),("女",4),("虚",2)]),
 ("宝瓶","土",[("虚",2),("危",4),("室",3)]),
 ("双鱼","木",[("室",1),("壁",4),("奎",4)]),
 ("白羊","火",[("娄",4),("胃",4),("昴",1)]),
 ("金牛","金",[("昴",3),("毕",4),("觜",2)]),
 ("双子","水",[("觜",2),("参",4),("井",3)]),
 ("巨蟹","月",[("井",1),("鬼",4),("柳",4)])
]
MANSIONS=list("星张翼轸角亢氐房心尾箕斗女虚危室壁奎娄胃昴毕觜参井鬼柳")
CLASSICAL_RULERS_ARIES_START=list("火金水月日水金火木土土木")
def expand(rows):
    return "".join(star*parts for _,_,members in rows for star,parts in members)
def test():
    assert len(RECORDS)==12 and len(MANSIONS)==27
    assert len(set(MANSIONS))==27 and "牛" not in MANSIONS
    assert [sum(parts for star,parts in members) for _,_,members in RECORDS]==[9]*12
    units=expand(RECORDS)
    assert len(units)==108
    assert units=="".join(s*4 for s in MANSIONS)
    counts=Counter(units)
    assert len(counts)==27 and set(counts.values())=={4}
    assert sum(len("".join(star*part for star,part in r[2])) for r in RECORDS[:6])==54
    assert len(RECORDS)*9==len(MANSIONS)*4==108
    print("UNIT_GRID",len(RECORDS),"signs x9=108",
          len(MANSIONS),"naksatras x4=108",
          "ALL_CONTIGUOUS",True)
    print("OLD_SYSTEM_NEGATIVE_28_LODGES_EQ4",28*4,"!=108",
          "the prologue includes 牛 while tabulation excludes 牛")
    print("GEOMETRY_MODEL_DEGREES", "one_pada",360/108,
          "one_sign",9*360/108,"one_naksatra",4*360/108)
    print("SOLAR_HALF_FIRST6",6*9,"LUNAR_HALF_LAST6",6*9)
    # T1299 Leo first -> Aries begins at 9th sign, 8*9=72 padas.
    aries_start=8*9
    assert units[aries_start:aries_start+4]=="娄"*4
    print("INDIAN_27_GRID_ARIES_ZERO_AT_TABULAR_娄_START",aries_start,
          "pada_out_of_108 (NOT an empirically fixed tropical zero point)")
    aries_order=RECORDS[8:]+RECORDS[:8]
    chinese=[x[1] for x in aries_order]
    assert chinese==CLASSICAL_RULERS_ARIES_START
    cyclic={lag:sum(chinese[i]==CLASSICAL_RULERS_ARIES_START[(i+lag)%12]
                    for i in range(12)) for lag in range(12)}
    assert cyclic[0]==12 and max(cyclic[k] for k in range(1,12))==2
    print("PLANETARY_DOMICILES_GRECO_ARABIC",chinese,"original_alignment",cyclic[0],
          "wrong_cyclic_offsets",cyclic)
    print("HISTORICAL_PROVENANCE: 720s T1796 grid only; received T1299",
          "759/764 version full rulers+quarters; Japanese witnesses can differ")
    print("CONCEPT_NEGATIVE: early T1796 Ketu=COMET, not automatically modern",
          "Vedic descending lunar node; 7 Beidou stars != zodiac domiciles")
    print("EVIDENCE_LIMIT: all arithmetic is same transmitted table self-consistency;",
          "real 759 Sun/Moon position and exact Sanskrit-to-China genealogy UNTESTED")
if __name__=="__main__":
    test()
