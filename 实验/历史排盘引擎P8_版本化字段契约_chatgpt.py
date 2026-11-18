#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P8 historical natal-chart reconstruction workbench (Python stdlib only).

It generates *field-level conditional reconstructions*, not a claim that
lost full historical horoscopes have been recovered. Its evidence ledger
is part of every output. None of the present sources is a blinded E3 test.

Run: python 历史排盘引擎P8_版本化字段契约_chatgpt.py --case 930-to-978
     python 历史排盘引擎P8_版本化字段契约_chatgpt.py --case 1268
     python 历史排盘引擎P8_版本化字段契约_chatgpt.py --case 930-to-978 --lunar-month 8 --lunar-day 1

Historical calendar input is explicit: Julian dates are not proleptic
Gregorian dates; lunar dates are civil labels, not computed modern new moons.
No physical ephemerides are silently called. 'Male' in the 930 case is a
scholar's inference and all sex-dependent results are conditional.
"""
from __future__ import annotations

import argparse
import json
from dataclasses import asdict, dataclass
from typing import Any, Optional

STEMS = "甲乙丙丁戊己庚辛壬癸"
BRANCHES = "子丑寅卯辰巳午未申酉戌亥"
ZODIAC = "白羊 金牛 双子 巨蟹 狮子 室女 天秤 天蝎 人马 摩羯 宝瓶 双鱼".split()
TOPICS = "命宫 财帛 兄弟 田宅 男女 僮仆 夫妻身宫 疾厄 迁移 官禄 福德 困穷".split()
# Received T1299's sign/27-mansion quarters; the lodge quarter is a model unit,
# NOT an empirical Chinese 28-mansion unequal-width stellar boundary.
T1299_QUARTERS = [
    ("狮子", [("星",4),("张",4),("翼",1)]),
    ("室女", [("翼",3),("轸",4),("角",2)]),
    ("天秤", [("角",2),("亢",4),("氐",3)]),
    ("天蝎", [("氐",1),("房",4),("心",4)]),
    ("人马", [("尾",4),("箕",4),("斗",1)]),
    ("摩羯", [("斗",3),("女",4),("虚",2)]),
    ("宝瓶", [("虚",2),("危",4),("室",3)]),
    ("双鱼", [("室",1),("壁",4),("奎",4)]),
    ("白羊", [("娄",4),("胃",4),("昴",1)]),
    ("金牛", [("昴",3),("毕",4),("觜",2)]),
    ("双子", [("觜",2),("参",4),("井",3)]),
    ("巨蟹", [("井",1),("鬼",4),("柳",4)])
]

SOURCE_IDS = {
    "P4071": {"witness": "BnF Pelliot chinois 4071 (one manuscript)",
              "layer": "ancient original; birth text via Niu 2015 / Ge 2025 scholarly transcription",
              "url": "https://gallica.bnf.fr/ark:/12148/btv1b83002045"},
    "S612": {"witness": "British Library Or.8210/S.612, year 978",
             "layer": "ancient original; current readings from edited electronic transcription",
             "url": "https://www.shidianguji.com/book/S00612/chapter/1m5vbwpcl144b"},
    "NIU2015": {"witness": "钮卫星 2015 自然科学史研究 34(4):411–424",
                "layer": "scholarly interpretation/quotation of P4071 and S612",
                "url": "https://www.scribd.com/document/747493610/%E6%95%A6%E7%85%8C%E9%81%97%E4%B9%A6%E5%BC%80%E5%AE%9D%E4%B8%83%E5%B9%B4%E6%98%9F%E5%91%BD%E4%B9%A6-P-4071-%E4%B8%AD%E7%9A%84%E5%8D%81%E4%B8%80%E6%9B%9C%E8%A1%8C%E5%BA%A6%E5%8F%8A%E7%9B%B8%E5%85%B3%E9%97%AE%E9%A2%98%E7%A0%94%E7%A9%B6"},
    "GE2025": {"witness": "葛业静 2025 敦煌研究 2025(5):100–109, Table 1",
               "layer": "retrospective reconstruction; NOT original complete ancient chart",
               "url": "https://www.researchgate.net/publication/398421805"},
    "T1299": {"witness": "宿曜经 T1299 received text: 27-lodge quarters and 12 signs",
              "layer": "received canonical text; no inspected eighth-century autograph",
              "url": "https://book.bshf.org.cn/reader/T1299/1"},
    "KOTYK2018": {"witness": "Kotyk 2018 Japanese Buddhist Astrology and Astral Magic, pp.64–71",
                  "layer": "scholarly interpretation; 1268 natal-house glyph NOT available",
                  "url": "https://nirc.nanzan-u.ac.jp/journal/6/article/1472/pdf/download"},
    "ISAHAYA2017": {"witness": "Isahaya & Lin 2017 Historia Scientiarum 26(3):153–171",
                    "layer": "scholarly transcription for 1113/1268 birthday/time",
                    "url": "https://www.jstage.jst.go.jp/article/historiascientiarum/26/3/26_153/_pdf/-char/en"},
    "LIXUZHONG_RECEIVED": {"witness": "《李虚中命书》今本卷三/仓库 ch003：‘一日建子，子时当为一日之首’",
                  "layer": "received composite text; 四库提要明确今本唐宋杂糅，四柱/宋代阑入明显；不得归为唐李虚中原说",
                  "url": "https://zh.wikisource.org/zh-hans/%E6%9D%8E%E8%99%9B%E4%B8%AD%E5%91%BD%E6%9B%B8_(%E5%9B%9B%E5%BA%AB%E5%85%A8%E6%9B%B8%E6%9C%AC)/%E5%85%A8%E8%A6%BD"},
    "WUXINGJINGJI": {"witness": "《五行精纪》卷十六：欧阳永叔丁未年丁未月丙辰日庚寅时（紫虚局）",
                  "layer": "Southern Song compilation; 周必大1196序前已成书；该命例所据‘紫虚局’具体年代/独立性未定",
                  "url": "https://www.shidianguji.com/book/NGJ892411999013122114408/chapter/1lmyja9vsz2mz"},
    "OUYANG_BIRTH_CRITIQUE": {"witness": "王瑞来《欧阳脩生日考辨》据欧阳修《于役志》、胡柯年谱、周必大书信",
                  "layer": "modern critical study quoting Song materials; confirms 六月二十一日寅时 and argues 景德四年六月二十一日应为乙卯、丙辰为下一日",
                  "url": "https://www.aisixiang.com/data/104732.html"},
    "HANZHUANGMIN_YISHI": {"witness": "《韩庄敏遗事》佚文，经朱翌《猗觉寮杂记》保存：己未七月九日生，寅时",
                  "layer": "family biography by Han Zhen's son Han Zongwu, surviving as Southern Song quotation; direct autograph lost",
                  "url": "https://www.shidianguji.com/book/CADAL02035775/chapter/1lch0sjdsctgz"},
    "WENCHANG_ZALU": {"witness": "《文昌杂录》卷六：左仆射王公珪，己未七月初九日生",
                  "layer": "independent same-day corroboration for Wang Gui; does NOT independently state Han Zhen's birth",
                  "url": "https://ctext.org/datawiki.pl?if=gb&remap=gb&res=533428"},
    "SANMINGTONGHUI": {"witness": "《三命通会》卷八：‘韩琦丞相’己未壬申甲子丙寅",
                  "layer": "Ming technical chart witness; named identity conflicts with Han Qi's securely 1008 birth; possible misattribution to Han Zhen remains hypothesis",
                  "url": "https://zh.wikisource.org/zh-hans/%E4%B8%89%E5%91%BD%E9%80%9A%E6%9C%83_(%E5%9B%9B%E5%BA%AB%E5%85%A8%E6%9B%B8%E6%9C%AC)/%E5%8D%B708"},
    "HANGQI_BIRTH": {"witness": "Han Qi historical birth: 大中祥符元年七月初二 (1008), not 己未1019",
                  "layer": "biographical control; used only to refute literal identification of the Sanming chart as Han Qi",
                  "url": "https://ctext.org/datawiki.pl?if=gb&remap=gb&res=945296"},
    "CAL_1019": {"witness": "1019 天禧三年七月朔=丙辰; 初九=甲子",
                  "layer": "calendar cross-check; Ctext date table / reconstructed calendar",
                  "url": "https://ctext.org/date.pl?day=21&entityid=27110&if=en&month=7&year=3"},
    "ALQABISI": {"witness": "al-Qabisi, Introduction IV.8 (Dykes translation 2010)",
                 "layer": "independent algorithm comparison, NOT 930 provenance",
                 "url": "https://agriculturaceleste.com/wp-content/uploads/2025/06/Introductions-to-Traditional-Astrology-Abu-Ma-Shar-Al-Qabisi-B-Dykes-Ed.pdf"},
}

@dataclass(frozen=True)
class Field:
    field_id: str
    operator_version: str
    input_domain: str
    calculated: Any
    attested: Any
    status: str
    source_ids: tuple[str, ...]
    evidence_grade: str
    notes: str = ""

    def record(self) -> dict[str, Any]:
        obj = asdict(self)
        obj["source_ids"] = list(self.source_ids)
        return obj


def stem_branch(index: int) -> str:
    return STEMS[index % 10] + BRANCHES[index % 12]


def cycle_year_pillar(year: int) -> str:
    # 1984 = 甲子; use only for dates securely after that year's lunar New Year.
    # We need the historical year-boundary contract before generalizing it.
    return stem_branch(year-1984)


def index_of_stem_branch(text: str) -> int:
    v = [i for i in range(60) if stem_branch(i) == text]
    if len(v) != 1:
        raise ValueError(f"Not a valid sexagenary pair: {text}")
    return v[0]


def julian_jdn(year: int, month: int, day: int) -> int:
    """Integer noon-based JDN for a Julian-calendar civil date."""
    if not 1 <= month <= 12 or not 1 <= day <= 31:
        raise ValueError("Invalid Julian date components")
    a = (14 - month) // 12
    y = year + 4800 - a
    m = month + 12*a - 3
    return day + (153*m+2)//5 + 365*y + y//4 - 32083


def day_stem_branch(year: int, month: int, day: int) -> str:
    # Anchored to modern sexagenary 2000-01-01 Gregorian 戊午,
    # midday JDN2451545: day index54. This is day-count arithmetic.
    return stem_branch(julian_jdn(year,month,day)-2451545+54)


FIRST_MONTH_STEM = {"甲":"丙", "己":"丙", "乙":"戊", "庚":"戊",
                    "丙":"庚", "辛":"庚", "丁":"壬", "壬":"壬",
                    "戊":"甲", "癸":"甲"}


def month_pillar(year_stem: str, lunar_month: int) -> str:
    if year_stem not in FIRST_MONTH_STEM or not 1 <= lunar_month <= 12:
        raise ValueError("Need a valid stem and lunar month 1..12")
    start = STEMS.index(FIRST_MONTH_STEM[year_stem])
    return STEMS[(start+lunar_month-1)%10] + BRANCHES[(lunar_month+1)%12]


def hour_pillar(day_stem: str, hour_branch: str) -> str:
    if day_stem not in STEMS or hour_branch not in BRANCHES:
        raise ValueError("Invalid stem or branch")
    h = BRANCHES.index(hour_branch)
    return STEMS[(2*(STEMS.index(day_stem)%5)+h)%10]+hour_branch


def shift_stem_branch(text: str, day_offset: int) -> str:
    """Shift a sexagenary day explicitly; never infer a boundary from clock time."""
    return stem_branch(index_of_stem_branch(text)+day_offset)


def technical_hour_pillar(record_day: str, hour_branch: str, technical_day_offset: int) -> str:
    """Generate an hour pillar from an EXPLICIT technical-day offset.

    Historical record_date and technical_day are separate registers.  This
    function refuses to decide whether 子/丑/寅 belongs to which day; callers
    must provide the source-versioned offset first.
    """
    technical=shift_stem_branch(record_day,technical_day_offset)
    return hour_pillar(technical[0],hour_branch)


def temporal_registers(record_day: str, hour_branch: str, technical_day_offset: int,
                       boundary_operator: str, status: str, notes: str="",
                       hour_stem_operator: Optional[str]="five_rat") -> dict[str,Any]:
    if technical_day_offset not in (-1,0,1):
        raise ValueError("Historical day-register offset must be explicit and within -1/0/+1 here")
    technical=shift_stem_branch(record_day,technical_day_offset)
    if hour_stem_operator is None:
        technical_hour=None
    elif hour_stem_operator=="five_rat":
        technical_hour=hour_pillar(technical[0],hour_branch)
    else:
        raise ValueError("Unknown hour_stem_operator; historical operator must be explicit")
    return {
        "record_sexagenary_day":record_day,
        "hour_branch":hour_branch,
        "technical_day_offset_from_record":technical_day_offset,
        "technical_sexagenary_day":technical,
        "technical_hour_pillar":technical_hour,
        "hour_stem_operator":hour_stem_operator,
        "boundary_operator":boundary_operator,
        "status":status,
        "notes":notes,
    }

def sexagenary_from_month_start(month_start_day: str, lunar_day: int) -> str:
    if not 1 <= lunar_day <= 30:
        raise ValueError("lunar_day must be 1..30")
    return shift_stem_branch(month_start_day,lunar_day-1)


def sign_to_branch(sign: str) -> str:
    return BRANCHES[(10-ZODIAC.index(sign))%12]


def zodiac_for_lodge(lodge: str) -> list[str]:
    # May be TWO signs for a mansion crossing a sign boundary (角, 氐 etc).
    results=[]
    for sign,members in T1299_QUARTERS:
        if any(name==lodge for name,quarters in members) and sign not in results:
            results.append(sign)
    if not results:
        raise ValueError(f"Not in T1299 27-mansion grid: {lodge}")
    return results


def arabic_degree_profection(sign: str, degree_in_sign: float, completed_solar_years: int) -> tuple[str,float]:
    # Separate comparison operator: this does NOT describe P4071's attested method.
    if sign not in ZODIAC or not 0<=degree_in_sign<30 or completed_solar_years<0:
        raise ValueError("Invalid natal point, sign degree, or completed solar years")
    return (ZODIAC[(ZODIAC.index(sign)+completed_solar_years)%12],degree_in_sign)


def natal_whole_sign_houses(start_sign: str) -> list[dict[str, Any]]:
    base = ZODIAC.index(start_sign)
    return [{"house_no": i+1, "topic": TOPICS[i],
             "zodiac": ZODIAC[(base+i)%12],
             "branch": sign_to_branch(ZODIAC[(base+i)%12])}
            for i in range(12)]


def year_progression(start_sign: str, ordinal_age: int) -> str:
    if ordinal_age < 1:
        raise ValueError("Ordinal annual ages start from one")
    return ZODIAC[(ZODIAC.index(start_sign)+ordinal_age-1)%12]


def nine_palace(age: int, sex: str) -> int:
    if age < 1 or sex not in ("男", "女"):
        raise ValueError("Positive age and 男 or 女 required")
    return (age % 9)+1 if sex == "男" else ((1-age)%9)+1


def minor_luck(age: int, sex: str) -> str:
    if age < 1 or sex not in ("男", "女"):
        raise ValueError("Positive age and 男 or 女 required")
    first, direction = ("丙寅", +1) if sex == "男" else ("壬申", -1)
    return stem_branch(index_of_stem_branch(first)+(age-1)*direction)


def major_luck(age: int, first_age: int = 5, first_pillar: str = "丁亥") -> Optional[str]:
    if age < first_age:
        return None
    return stem_branch(index_of_stem_branch(first_pillar)+(age-first_age)//10)


def birthday_year(query_year: int, query_lunar_month: int, query_lunar_day: int,
                  birth_year: int = 930, birth_month: int = 9, birth_day: int = 9) -> int:
    if not 1 <= query_lunar_month <= 12 or not 1 <= query_lunar_day <= 30:
        raise ValueError("Lunar month 1..12 and day 1..30 required; no leap-month model")
    # Only a *civil month/day ordinal* model. Do not equate to Gregorian dates.
    return query_year-birth_year+(1 if (query_lunar_month,query_lunar_day)>=(birth_month,birth_day) else 0)


def branch_only_match(pillar: str, target_branch: str) -> bool:
    return pillar[1] == target_branch


def make_field(field_id: str, operator: str, domain: str, calculated: Any,
               attested: Any, sources: tuple[str,...], grade: str, notes: str = "",
               status: Optional[str] = None) -> Field:
    if not sources or not set(sources).issubset(SOURCE_IDS):
        raise ValueError(f"Unregistered provenance for {field_id}")
    if status is None:
        status = "unattested" if attested is None else ("match" if calculated == attested else "counterexample")
    return Field(field_id,operator,domain,calculated,attested,status,sources,grade,notes)


def p4071_s612(query_year: int=978, sex: str="男",
               query_lunar_month: Optional[int]=None, query_lunar_day: Optional[int]=None) -> dict[str,Any]:
    """930 P4071 birth + 978 S612 query is a RETROSPECTIVE join, not one chart."""
    if sex not in ("男","女"):
        raise ValueError("sex must be 男 or 女")
    if query_year < 930:
        raise ValueError("query_year must not predate the 930 witness birth")
    if (query_lunar_month is None) != (query_lunar_day is None):
        raise ValueError("Provide lunar month and day together, or neither")
    nominal_age = query_year-930+1
    fields:list[Field] = []
    add=fields.append
    add(make_field("birth.year_pillar", "P4071_header_transcription", "historical year label",
                   cycle_year_pillar(930), "庚寅", ("P4071","NIU2015"),"E1+E2", "1984 甲子 cycle back-calculation; does NOT resolve historical annual new-year boundary"))
    add(make_field("birth.lunar_month_pillar", "S612_978_wuzi_yuanzheng", "year stem 庚, civil lunar month 9",
                   month_pillar("庚",9),"丙戌",("S612","P4071"),"E1+E2",
                   "Later 978 source used retrospectively; does not prove 930 month/day boundary"))
    add(make_field("birth.julian_day_pillar", "absolute_jdn_day_2000_anchor", "930-10-03 Julian, noon JDN",
                   day_stem_branch(930,10,3), "己巳", ("P4071","NIU2015"),"E1+E2",
                   "930 Julian civil day; traditional local change-of-day may differ"))
    add(make_field("birth.hour_branch", "P4071_original_branch", "historical branch not true solar degree",
                   "申","申",("P4071","NIU2015"),"E2",
                   "Scholars emend 辰 for ascendant hypothesis; original 申 preserved", "observed_transcription"))
    add(make_field("birth.hour_pillar_hypothesis", "later_five_rat_formula", "己日/申时",
                   hour_pillar("己","申"),None,("P4071",),"E1 conditional",
                   "P4071 does NOT attest 壬申 hour stem; never report as an observed ancient pillar"))
    add(make_field("birth.duty_mansion", "P4071_born_under_28_animal", "reported 房日兔",
                   "房","房",("P4071","GE2025"),"E2",
                   "Do not confuse 28-animal weekday and a geometrical true lunar longitude", "observed_transcription"))
    add(make_field("birth.natal_sign_from_lodge", "T1299_27_lodge_four_quarters", "房宿 four padas",
                   zodiac_for_lodge("房")[0],"天蝎",("T1299","P4071","GE2025"),"E1+E2",
                   "Same manuscript lodge and natal sign: internal concordance, NOT E3"))
    add(make_field("birth.sun_sign_text", "P4071_section_2_sun_sign", "太阳角八度（scholarly reconstruction）",
                   "天秤","天秤",("P4071","NIU2015"),"E2",
                   "Text's '命宫' can refer to Sun sign here, not always natal first house", "observed_transcription"))
    add(make_field("birth.moon_text_at_yi", "P4071_section_1_different_moon_register", "太阴在翼/双女",
                   "室女", "室女",("P4071","GE2025"),"E2",
                   "Separate from 房 duty mansion, not modern true Moon", "observed_transcription"))
    add(make_field("birth.true_ascendant", "historical_ascendant_not_resolved", "birthplace/time convention missing",
                   None,None,("P4071",),"unknown",
                   "Do not silently replace 申 with 辰 or assume Kyoto/Dunhuang coordinates", "not_tested"))
    reported_planets={"太阳":"天秤","金星":"天秤","水星":"室女",
                      "火星":"室女","木星":"宝瓶","土星":"摩羯"}
    for planet,reported_sign in reported_planets.items():
        house_no=(ZODIAC.index(reported_sign)-ZODIAC.index("天蝎"))%12+1
        add(make_field(f"birth.planet_house.{planet}", "P4071_reported_sign_to_12_topics",
                       "scholarly transcribed planet sign, NOT modern true ephemeris",
                       house_no,None,("P4071","NIU2015","GE2025"),"E1+E2",
                       f"Reported {planet} in {reported_sign}; only its relative house is generated",
                       "derived_not_independently_attested"))
    for age,attested in ((1,"天蝎"),(40,None),(49,"天蝎"),(50,"人马"),(54,"白羊"),(57,"巨蟹"),(60,"天秤")):
        add(make_field(f"annual.age_{age}.zodiac", "P4071_annual_one_sign_per_life_year", "ordinal age from birth sign 天蝎",
                       year_progression("天蝎",age),attested,("P4071","GE2025"),"E1+E2",
                       "Age 40 卯上命宫 is DIFFERENT field, not annual house"))
    add(make_field("annual.age_40.fixed_natal_branch", "P4071_age40_context_unclassified", "卯上命宫 phrase",
                   "卯","卯",("P4071","NIU2015"),"E2",
                   "Not a validation of age 40 annual-sign prediction; competing domain remains open", "separate_field"))
    for age,attested in ((50,"卯"),(57,"戌")):
        pillar = minor_luck(age,sex)
        male_evidence = sex=="男"
        add(make_field(f"minor.age_{age}.branch", "S612_gendered_small_luck_quotation", "one Jiazi step/year, gendered seed",
                       pillar[1],attested if male_evidence else None,("NIU2015","S612","P4071"),"E1+E2 conditional",
                       "978 S612 electronic transcription does NOT directly show opening 丙寅/壬申; 57 小运 is editorial reading; original male sex inferred",
                       ("conditional_match" if pillar[1]==attested else "counterexample") if male_evidence else "not_comparable_other_sex"))
    add(make_field("major.age_50.strict", "P4071_ten_year_first_at_5", "first 丁亥 at age 5, 10 years/step",
                   major_luck(50)[1],"卯",("P4071","NIU2015"),"E1+E2",
                   "Full candidate 辛卯 predicted but ancient phrase only attests 卯; do not count whole pillar match", "partial_branch_match"))
    add(make_field("major.age_54.strict", "P4071_ten_year_first_at_5", "first 丁亥 at age 5, 10 years/step",
                   major_luck(54)[1],"辰",("P4071","NIU2015"),"E1+E2",
                   "HARD counterexample under one ordinal-age clock; no silent parameter fitting"))
    add(make_field("major.age_54.alternative_first_4", "hypothetical_first_age_4", "different ten-year switch boundary",
                   major_luck(54,4)[1],"辰",("P4071","NIU2015"),"E1 conditional",
                   "This changes reading of 古五岁入运; not an observed historical start date", "conditional_match"))
    add(make_field("query.nine_palace", "S612_978_nine_palace_by_sex_age", "978 historical nominal age sex-specific",
                   nine_palace(nominal_age,sex), 5 if query_year==978 and sex=="男" else (7 if query_year==978 else None),
                   ("S612",),"E1+E2",
                   "Only 978 age49 has an attested row here. Male birth sex inferred; 9-palace != Zodiac house",
                   "conditional_match" if query_year==978 else "projection_outside_978_witness"))
    if query_lunar_month is None:
        add(make_field("query.birthday_year_age", "birthday_ordinal_moon_calendar", "query year without lunar month/day",
                       None,None,("P4071",),"unknown",
                       "Query year alone cannot determine whether lunar birthday passed", "not_tested"))
    else:
        age=birthday_year(query_year,query_lunar_month,query_lunar_day)
        add(make_field("query.birthday_year_age", "birthday_ordinal_moon_calendar", "civil query lunar month/day",
                       age,None,("P4071",),"E1 conditional",
                       "Leap-month/calendar conversion and the age switch in P4071 are NOT fixed"))
    # These are recorded mismatches in the edited 978 table; preserve, don't overwrite.
    anomalies=[]
    for age,male,female in ((11,2,9),(20,3,1),(30,5,7)):
        calc=(nine_palace(age,"男"),nine_palace(age,"女"))
        anomalies.append({"age":age,"edited_text":{"男":male,"女":female},
                          "generator":{"男":calc[0],"女":calc[1]},
                          "status":"counterexample" if calc!=(male,female) else "match",
                          "source_ids":["S612"],"note":"no silent correction; compare original S612 image/edition"})
    used_sources=sorted({s for f in fields for s in f.source_ids})
    return {
       "engine":"P8-versioned-chart-field-contract-v0.3-P31-versioned-operators",
       "case":"P4071_930_birth__S612_978_query_retrospective_join",
       "inputs":{"birth_930_Julian":"930-10-03","birth_lunar":"庚寅年九月初九",
                 "time":"申时（原文转录，非精确钟点）","sex":sex,
                 "sex_status":"male scholarly inference; not primary sex label" if sex=="男" else "female alternative model",
                 "query_year":query_year,"nominal_age":nominal_age,
                 "query_lunar_month":query_lunar_month,"query_lunar_day":query_lunar_day},
       "house_12_from_historical_Scorpio":{"version":"P4071_Ge2025_reconstruction",
                                           "is_original_complete_wheel":False,
                                           "rows":natal_whole_sign_houses("天蝎")},
       "fields":[f.record() for f in fields],
       "nine_palace_exception_ledger":anomalies,
       "missing_required_for_full_historical_chart":[
          "historical original 930 true ascendant clock/place and hour-stem attestation",
          "full ancient eleven-luminary ephemeris and historical sign zero point",
          "full 978 S612 facsimile small-luck initial wording",
          "930 major-luck precise onset, age-clock and year-boundary convention",
          "independent blind natal-house test from a second ancient person"],
       "cross_tradition_interface":{"Greek_Arabic_annual_profection":{"common_core":"one sign per life-year modulo12",
           "different_inputs":"usually true ascendant; solar completed years; degree preserved; multiple anchors and annual lord",
           "example_arabic_3_years":{"natal":"摩羯17°","calculated":"%s%s°"%arabic_degree_profection("摩羯",17,3)},
           "historical_930_equivalence":"NOT ESTABLISHED","source_ids":["ALQABISI"]},
           "Chinese_9_vs_12_palaces":"NOT same coordinate space"},
       "provenance":{sid:SOURCE_IDS[sid] for sid in sorted(set(used_sources+["ALQABISI"]))},
       "evidence":"E1 computing, E2 scholarly/edited source mapping; E3 blind and E5 direct transmission NOT achieved",
    }


def japan_archival_probe(case:str) ->dict[str,Any]:
    if case == "1113":
        data={"year":"1113","Julian_date_candidates":["1113-01-14","1113-01-15"],
              "recorded_birth_hour_branch":"丑", "recorded_natal_sign":"天蝎",
              "recorded_moon_sign":"人马","recorded_natal_lodge":"尾",
              "recorded_weekday":"水曜","recorded_accumulated_day":165428,
              "recorded_sexagenary_day":"戊申","technical_sexagenary_day":"己酉",
              "technical_day_offset_from_record":1,
              "day_register_resolution":"P24-P27: record layer 戊申/廿五/丑; technical layer 己酉/水曜/N165428/Moon Sagittarius. Internal Moon-sign held-out test selects 1113-01-15 technical layer.",
              "day_boundary_status":"STRONGLY_SUPPORTED_BY_INTERNAL_ASTRONOMICAL_FIELD_NOT_AUTHOR_SELF_DESCRIPTION"}
        missing=["exact birth instant and site","historical 1113 true ascendant model/ephemeris",
                 "author-explicit statement of the record-vs-technical day boundary"]
    elif case=="1268":
        data={"year":"1268","Julian_date":"1268-08-06",
              "recorded_birth_hour_branch":"亥","recorded_planet_signs":{"水星":"狮子","金星":"室女"},
              "recorded_natal_sign":None,"natal_sign_source_status":"UNREAD in 桃裕行1990 pp142–151",
              "recorded_accumulated_day":222245}
        missing=["exact natal-sign ancient glyph","historical original 1268 zodiac origin", "birthplace, hour precision"]
    else:
        raise ValueError("Japan case must be 1113 or 1268")
    return {"engine":"P8-versioned-chart-field-contract-v0.3-P31-versioned-operators",
            "case":case,"historical_archival_fields":data,
            "operators_allowed":["archival_field_reading_only"],
            "computed_natal_house":None,
            "computed_natal_house_status":"not_tested",
            "missing_required_for_chart":missing,
            "source_ids":["ISAHAYA2017","KOTYK2018"],
            "provenance":{k:SOURCE_IDS[k] for k in ("ISAHAYA2017","KOTYK2018")},
            "note":"Do not plug the 930 Scorpio anchor or S612 nine-palace operator into Japanese evidence"}


def song_ouyang_probe() -> dict[str,Any]:
    """P28 Chinese dawn-case candidate.

    Source criticism is part of the result: this is NOT an E3 independent
    blind test because 《五行精纪》 may inherit an older 丙辰 birthday tradition.
    """
    # Wang Ruilai's calendrical audit: 景德四年六月乙未朔; birth record 六月21日寅时.
    record_day=sexagenary_from_month_start("乙未",21)
    no_shift=temporal_registers(
        record_day,"寅",0,
        "record_date_equals_technical_day",
        "counterexample_to_WuxingJingji",
        "If the civil record day is used unchanged, 寅时 becomes 戊寅, not the transmitted 庚寅."
    )
    zi_start_candidate=temporal_registers(
        record_day,"寅",1,
        "received_Li_Xuzhong_zi_hour_day_start__functional_candidate",
        "conditional_structural_match_source_dependency_open",
        "One-day technical advance yields 丙辰/庚寅 exactly as 《五行精纪》; however the case may inherit the old erroneous 丙辰 birthday tradition."
    )
    assert record_day=="乙卯"
    assert no_shift["technical_hour_pillar"]=="戊寅"
    assert zi_start_candidate["technical_sexagenary_day"]=="丙辰"
    assert zi_start_candidate["technical_hour_pillar"]=="庚寅"
    return {
        "engine":"P8-versioned-chart-field-contract-v0.3-P31-versioned-operators",
        "case":"Ouyang_Xiu_1007_dawn_day-register_candidate",
        "record_layer":{
            "year":"景德四年丁未",
            "lunar_date":"六月二十一日",
            "hour_branch":"寅",
            "month_start_sexagenary":"乙未",
            "calculated_record_sexagenary_day":record_day,
            "source_ids":["OUYANG_BIRTH_CRITIQUE"],
        },
        "technical_chart_attested":{
            "pillars":["丁未","丁未","丙辰","庚寅"],
            "source":"《五行精纪》卷十六，上清飞马食禄格；条下注（紫虚局）",
            "source_ids":["WUXINGJINGJI"],
        },
        "boundary_text_candidate":{
            "rule":"一日建子，子时当为一日之首",
            "source_ids":["LIXUZHONG_RECEIVED"],
            "provenance_warning":"今本《李虚中命书》唐宋杂糅，四库提要明确宋人阑入可能；只作received-text technical rule witness。",
        },
        "models":{
            "same_day":no_shift,
            "technical_plus_one_day":zi_start_candidate,
        },
        "decision":{
            "functional_interface":"record day and technical day MUST be separate fields",
            "technical_plus_one_reproduces_transmitted_chart":True,
            "source_independence":"UNRESOLVED",
            "evidence_grade":"E1 arithmetic + E2 received/Southern-Song text; NOT E3",
            "historical_transmission_to_or_from_Japanese_Sukuyodo":"NOT ESTABLISHED",
        },
        "provenance":{sid:SOURCE_IDS[sid] for sid in ("LIXUZHONG_RECEIVED","WUXINGJINGJI","OUYANG_BIRTH_CRITIQUE")},
    }


def song_hanzhen_probe() -> dict[str,Any]:
    """P29 source-separated dawn candidate.

    The family-record side says Han Zhen was born 己未七月九日寅时.
    The technical-chart side in Sanming Tonghui says 'Han Qi chancellor'
    己未壬申甲子丙寅. Han Qi was born in 1008, so the printed identity cannot
    be literal. The exact match to Han Zhen is a high-value identification
    hypothesis, NOT a silently corrected primary text.
    """
    record_day=sexagenary_from_month_start("丙辰",9)
    same=temporal_registers(
        record_day,"寅",0,
        "record_date_equals_technical_day",
        "conditional_exact_match_if_chart_identity_is_Han_Zhen",
        "Family record + 1019 calendar gives 甲子/寅; same-day five-rat gives 丙寅."
    )
    plus_one=temporal_registers(
        record_day,"寅",1,
        "technical_plus_one_day",
        "counterexample_if_chart_identity_is_Han_Zhen",
        "A universal +1-day-at-yin model would yield 乙丑/戊寅, not the transmitted chart."
    )
    assert record_day=="甲子"
    assert same["technical_hour_pillar"]=="丙寅"
    assert plus_one["technical_sexagenary_day"]=="乙丑"
    assert plus_one["technical_hour_pillar"]=="戊寅"
    return {
        "engine":"P8-versioned-chart-field-contract-v0.3-P31-versioned-operators",
        "case":"Han_Zhen_1019_dawn_source_separated_candidate",
        "record_layer":{
            "person":"韩缜（庄敏，玉汝）",
            "year":"天禧三年己未",
            "lunar_date":"七月九日",
            "hour_branch":"寅",
            "month_start_sexagenary":"丙辰",
            "calculated_record_sexagenary_day":record_day,
            "source_ids":["HANZHUANGMIN_YISHI","CAL_1019"],
            "same_day_independent_corroboration":{
                "person":"王珪（禹玉）",
                "date":"己未七月初九",
                "source_id":"WENCHANG_ZALU",
                "scope_warning":"corroborates the shared civil date, not Han Zhen's hour"
            }
        },
        "technical_chart_witness":{
            "printed_person":"韩琦丞相",
            "pillars":["己未","壬申","甲子","丙寅"],
            "source_id":"SANMINGTONGHUI",
            "literal_identity_status":"IMPOSSIBLE_AS_HAN_QI",
            "reason":"Han Qi was born in 1008, not the 己未 year 1019.",
            "Han_Zhen_identification":"HIGH_CONFIDENCE_RECONSTRUCTION__TEXTUAL_EMENDATION_UNATTESTED"
        },
        "models":{
            "same_day":same,
            "technical_plus_one_day":plus_one,
        },
        "decision":{
            "if_identity_is_Han_Zhen":"same-day model exactly reproduces transmitted day/hour pillars",
            "universal_plus_one_at_yin":"NOT_SUPPORTED; conditional counterexample",
            "Ouyang_plus_one_generalization":"DOWNGRADED_TO_SOURCE_OR_DATE_CONFLICT_CANDIDATE",
            "source_independence":"STRONG_SOURCE_SEPARATION; family biography vs Ming chart are separated; raw chart label is corrupt but normalized identity is high-confidence reconstruction",
            "evidence_grade":"E1 arithmetic + E2/E2+ source separation; normalized identity high-confidence, textual emendation and 1578 target-leaf direct verification remain NOT E3",
            "direct_transmission_from_Japanese_Sukuyodo":"NOT_ESTABLISHED"
        },
        "provenance":{sid:SOURCE_IDS[sid] for sid in (
            "HANZHUANGMIN_YISHI","WENCHANG_ZALU","SANMINGTONGHUI","HANGQI_BIRTH","CAL_1019"
        )}
    }


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--case",choices=("930-to-978","1113","1268","ouyang1007","hanzhen1019"),default="930-to-978")
    parser.add_argument("--sex",choices=("男","女"),default="男")
    parser.add_argument("--query-year",type=int,default=978)
    parser.add_argument("--lunar-month",type=int)
    parser.add_argument("--lunar-day",type=int)
    args=parser.parse_args()
    if args.case=="930-to-978":
        result=p4071_s612(args.query_year,args.sex,args.lunar_month,args.lunar_day)
    elif args.case=="ouyang1007":
        result=song_ouyang_probe()
    elif args.case=="hanzhen1019":
        result=song_hanzhen_probe()
    else:
        result=japan_archival_probe(args.case)
    print(json.dumps(result,ensure_ascii=False,indent=2,sort_keys=True))

if __name__=="__main__":
    main()
