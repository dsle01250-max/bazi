#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J30 SAT T0397 281c21-23 variant and Buddhist natal-lodge evidence gate.

Evidence:
- SAT 281c21-23: 六月白十二日合牛女, 十三日合虚.
- Yang Gang 2019 paper p135: describes 六月白十三日 as doubled (NOT
  yet an identified alternative manuscript witness).
- Standalone 日藏经 VIII and compiled 大集经 42 reuse one translation,
  therefore do not count as independent translations.
- 日藏分: “其日生者”/“其日入胎” joins day-lodge to natal-omen claims.
No birth-dated Dunhuang independent example has yet been verified.
"""
from dataclasses import dataclass
from fractions import Fraction

LODGES=tuple("昴 毕 觜 参 井 鬼 柳 星 张 翼 轸 角 亢 氐 房 心 尾 箕 斗 牛 女 虚 危 室 辟 奎 娄 胃".split())
MONTHS=(8,9,10,11,12,1,2,3,4,5,6,7)
FIXED={(10,"白",3),(5,"黑",2),(7,"白",9)}
T_BASE=frozenset(FIXED|{(6,"白",12)})
YANG_DESCRIPTION=frozenset(FIXED|{(6,"白",13)})
OBS_MONTH8_BLACK1="胃"

@dataclass(frozen=True)
class Witness:
    siglum:str
    form:str
    translation_id:str
    available_as:str

WITNESSES=(
  Witness("T0397_42","sixteen-part compiled canon","Narendrayaśas_solar_section","SAT_line_transcription"),
  Witness("日藏经_8","standalone ten-volume edition","Narendrayaśas_solar_section","electronic_text"),
)

@dataclass(frozen=True)
class DatedExample:
    ancient_date_fixed:bool
    source_dayname_fixed:bool
    source_lodge_attested:bool
    calendar_conversion_frozen:bool
    independent_of_model_selection:bool
def adjudicable(example):
    return all((
        example.ancient_date_fixed,
        example.source_dayname_fixed,
        example.source_lodge_attested,
        example.calendar_conversion_frozen,
        example.independent_of_model_selection,
    ))
def generate(doubles=T_BASE):
    n=LODGES.index(OBS_MONTH8_BLACK1)
    data={}
    for m in MONTHS:
        for half in ("黑","白"):
            for day in range(1,16):
                key=(m,half,day)
                names=[LODGES[n]]
                n=(n+1)%28
                if key in doubles:
                    names.append(LODGES[n])
                    n=(n+1)%28
                data[key]=tuple(names)
    return data,LODGES[n]
def test():
    assert len(set(LODGES))==28
    assert len({w.translation_id for w in WITNESSES})==1
    sat,after=generate(T_BASE)
    yang,after_yang=generate(YANG_DESCRIPTION)
    assert len(sat)==len(yang)==360
    assert after==after_yang=="胃"
    assert sum(map(len,sat.values()))==sum(map(len,yang.values()))==364
    assert sat[(6,"白",11)]==yang[(6,"白",11)]==("斗",)
    assert sat[(6,"白",12)]==("牛","女")
    assert sat[(6,"白",13)]==("虚",)
    assert yang[(6,"白",12)]==("牛",)
    assert yang[(6,"白",13)]==("女","虚")
    assert [key for key in sat if sat[key]!=yang[key]]==[(6,"白",12),(6,"白",13)]
    # 360 ideal lunar positions != 12 actual mean lunations in physical solar days.
    mean_synodic=Fraction(2953059,100000)
    actual=12*mean_synodic
    assert actual==Fraction(8859177,25000)
    assert Fraction(360)-actual==Fraction(140823,25000) # 5.63292 days
    assert actual<360
    # Ancient sutra connects lodge-days and natal outcomes, but not an
    # independently dated individual's observed lodge.
    example=DatedExample(True,False,False,False,False) # P4071 hypothetical join
    assert not adjudicable(example)
    hypothetical=DatedExample(True,True,True,True,True) # only a synthetic gate positive
    assert adjudicable(hypothetical)
    print("PASS J30: SAT T0397 vol13 p281c21-23 = 六白12 牛女 / 六白13 虚")
    print("PASS J30: Yang-day13 variant differs at exactly two day-cells")
    print("PASS J30: 360 day positions, 364 mansion labels, both annual loops close")
    print("PASS J30: standalone 日藏经/compiled 大集经 count ONE translation, not two")
    print("PASS J30: 360 tithi slots vs 12 mean lunations 354.36708d = +5.63292d")
    print("HISTORICAL: 其日生者/其日入胎 is attested Buddhist natal technique")
    print("UNRESOLVED: P4058v raw day names, 唐六典月之宿 identity; no blind dated birth")
if __name__=="__main__":
    test()
