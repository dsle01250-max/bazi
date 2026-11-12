#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J55：梵《Bṛhat Saṃhitā》102 vs 唐T1299宫宿足；大陆T1299正月28宿值日负控。
仅复算后世传本文字的离散算法；不推算历史真实天体位置。
运行：python 实验/历推J55_梵唐十二宫宿足同构_28宿宿直循环与错位负控_chatgpt.py
"""
from collections import Counter
from fractions import Fraction
import json

CH27 = "娄 胃 昴 毕 觜 参 井 鬼 柳 星 张 翼 轸 角 亢 氐 房 心 尾 箕 斗 女 虚 危 室 壁 奎".split()
SK27 = """Asvini Bharani Krittika Rohini Mrgasirsa Ardra Punarvasu Pusya Aslesa Magha
PurvaPhalguni UttaraPhalguni Hasta Citra Svati Visakha Anuradha Jyestha Mula
PurvaAsadha UttaraAsadha Sravana Dhanistha Satabhisa PurvaBhadrapada
UttaraBhadrapada Revati""".split()
SIGNS = "Aries Taurus Gemini Cancer Leo Virgo Libra Scorpio Sagittarius Capricorn Aquarius Pisces".split()

# 《宿曜经》原表从Leo起，此处仅为比较而重新排序为Aries首；
# 数值直接逐宫转录T1299卷上，第19–42段。
TANG = [
    [("娄", 4), ("胃", 4), ("昴", 1)],
    [("昴", 3), ("毕", 4), ("觜", 2)],
    [("觜", 2), ("参", 4), ("井", 3)],
    [("井", 1), ("鬼", 4), ("柳", 4)],
    [("星", 4), ("张", 4), ("翼", 1)],
    [("翼", 3), ("轸", 4), ("角", 2)],
    [("角", 2), ("亢", 4), ("氐", 3)],
    [("氐", 1), ("房", 4), ("心", 4)],
    [("尾", 4), ("箕", 4), ("斗", 1)],
    [("斗", 3), ("女", 4), ("虚", 2)],
    [("虚", 2), ("危", 4), ("室", 3)],
    [("室", 1), ("壁", 4), ("奎", 4)],
]

# Sanskrit 《Bṛhat Saṃhitā》102.1–7，独立由英译+梵文转录的
# 三宿+quarter序列誊录；不可从TANG反向生成此表后冒充独立历史证据。
SANSKRIT = [
    [("Asvini", 4), ("Bharani", 4), ("Krittika", 1)],
    [("Krittika", 3), ("Rohini", 4), ("Mrgasirsa", 2)],
    [("Mrgasirsa", 2), ("Ardra", 4), ("Punarvasu", 3)],
    [("Punarvasu", 1), ("Pusya", 4), ("Aslesa", 4)],
    [("Magha", 4), ("PurvaPhalguni", 4), ("UttaraPhalguni", 1)],
    [("UttaraPhalguni", 3), ("Hasta", 4), ("Citra", 2)],
    [("Citra", 2), ("Svati", 4), ("Visakha", 3)],
    [("Visakha", 1), ("Anuradha", 4), ("Jyestha", 4)],
    [("Mula", 4), ("PurvaAsadha", 4), ("UttaraAsadha", 1)],
    [("UttaraAsadha", 3), ("Sravana", 4), ("Dhanistha", 2)],
    [("Dhanistha", 2), ("Satabhisa", 4), ("PurvaBhadrapada", 3)],
    [("PurvaBhadrapada", 1), ("UttaraBhadrapada", 4), ("Revati", 4)],
]
CHI_OF = dict(zip(SK27, CH27))

CH28 = "角 亢 氐 房 心 尾 箕 斗 牛 女 虚 危 室 壁 奎 娄 胃 昴 毕 觜 参 井 鬼 柳 星 张 翼 轸".split()
def mainland_first_month(day):
    """T1299 大陆本〈大唐月建图〉的正月，显式单纯28宿日轮。"""
    assert 1 <= day <= 30
    return CH28[(CH28.index("虚") + day - 1) % 28]

def run():
    assert len(CH27) == len(SK27) == 27
    assert len(CH28) == 28 and "牛" not in CH27
    assert len(TANG) == len(SANSKRIT) == len(SIGNS) == 12
    expected = [[(CHI_OF[n], k) for n, k in sign] for sign in SANSKRIT]
    matches = sum(a == b for a, b in zip(TANG, expected))
    assert matches == 12, ("梵唐宫/宿/足对校失败", matches)
    foots = Counter()
    for sign in TANG:
        assert sum(k for _, k in sign) == 9
        for n, k in sign:
            foots[n] += k
    assert len(foots) == 27 and all(v == 4 for v in foots.values())
    assert sum(foots.values()) == 108
    shifts = {str(s): sum(TANG[i] == expected[(i+s) % 12] for i in range(12)) for s in range(1,12)}
    assert all(v == 0 for v in shifts.values()), shifts
    sample = {str(d): mainland_first_month(d) for d in [1,2,27,28,29,30]}
    assert sample == {"1":"虚","2":"危","27":"牛","28":"女","29":"虚","30":"危"}, sample
    assert 28*4 != 108
    print(json.dumps({
        "type":"E1_MODEL_NOT_HISTORICAL_EPHEMERIS",
        "cross_language_exact_zodiac_signs":matches,
        "zodiac_signs_total":len(SIGNS),
        "quarters_total":sum(foots.values()),
        "each_of_27_nakshatras_has_quarters":4,
        "one_pada_degrees":str(Fraction(360,108)),
        "one_nakshatra_degrees":str(Fraction(360,27)),
        "one_sign_degrees":str(Fraction(360,12)),
        "one_tithi_sun_moon_elongation_degrees":str(Fraction(360,30)),
        "wrong_zodiac_sign_shifts_matches":shifts,
        "t1299_mainland_first_month_days":sample,
        "warning":"No manuscript photo, no historical horoscope, no real solar longitude or provenance of a shared astronomical zero was tested."
    }, ensure_ascii=False, indent=2))
if __name__ == "__main__":
    run()
