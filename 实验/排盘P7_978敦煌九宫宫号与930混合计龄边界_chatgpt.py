#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P7: 978 Dunhuang S.612 nine-palace chart and 930 P.Ch.4071 age clocks.
Accepted web transcription S.612 is edition-dependent, NOT facsimile.
Nine-palace table != 12 zodiac houses. Five-Tiger-like month stem
attested in 978 text; male minor luck 丙寅 is SECONDARY Niu2015 quotation
and is not visible in the currently examined S.612 online transcription.
The lunar-month examples are hypothetical ordinal timestamps, NOT
calculated 10th century lunisolar-calendar dates.
"""
from dataclasses import dataclass
from itertools import product
import json

STEMS="甲乙丙丁戊己庚辛壬癸"
BRANCHES="子丑寅卯辰巳午未申酉戌亥"
SEEDS={"甲":2,"己":2,"乙":4,"庚":4,"丙":6,"辛":6,
       "丁":8,"壬":8,"戊":0,"癸":0}

def gan_zhi(index):
    return STEMS[index%10]+BRANCHES[index%12]

def month_from_year(year_stem,month):
    assert year_stem in SEEDS and 1<=month<=12
    return STEMS[(SEEDS[year_stem]+month-1)%10]+BRANCHES[(month+1)%12]

def sex_palace(age,sex):
    assert age>=1 and sex in ("男","女")
    return ((1+(age-1))%9+1 if sex=="男"
            else (-(age-1))%9+1)

# S.612 online electronic edited version: 1..10 calibration records;
# 49 and 50 are held-out rows WITHIN THIS SAME ancient manuscript.
FIRST_TEN=[
    (1,2,1),(2,3,9),(3,4,8),(4,5,7),(5,6,6),
    (6,7,5),(7,8,4),(8,9,3),(9,1,2),(10,2,1)]
HELDOUT=[(49,5,7),(50,6,6)]
# Preserve anomalous text. They remain potential counterexamples.
ANOMALIES=[(11,2,9,"校记(三一)明载二宫, 对另一校本三宫有异议"),
           (20,3,1,"女一宫; 与九步循环女九不合, 校记只注生字"),
           (30,5,7,"校记(四二/四三)倡改男四女八, 原五/七保留")]

def fit_grid():
    candidates=[]
    for male_offset,female_offset,md,fd in product(range(9),range(9),(-1,1),(-1,1)):
        if all((male_offset+md*(age-1))%9+1==male
               and (female_offset+fd*(age-1))%9+1==female
               for age,male,female in FIRST_TEN):
            candidates.append((male_offset,female_offset,md,fd))
    assert candidates==[(1,0,1,-1)]
    return candidates[0]

@dataclass(frozen=True,order=True)
class LunarOrdinal:
    year:int
    month:int
    day:int

BIRTH=LunarOrdinal(930,9,9)
FIRST_MAJOR_HYPOTHESIS=LunarOrdinal(934,2,1) # constructed witness, NOT attested

def nominal_age(date):
    return date.year-BIRTH.year+1

def birthday_life_year(date):
    return date.year-BIRTH.year+(1 if (date.month,date.day)>=(9,9) else 0)

def major_at(date):
    """Ten-year transitions from a constructed month/ordinal timestamp."""
    if date<FIRST_MAJOR_HYPOTHESIS: return None
    k=date.year-FIRST_MAJOR_HYPOTHESIS.year
    if (date.month,date.day)<(FIRST_MAJOR_HYPOTHESIS.month,FIRST_MAJOR_HYPOTHESIS.day):
        k-=1
    return gan_zhi(23+k//10) # 丁亥 index23; +4辛卯; +5壬辰

def small_at(age,male=True):
    first=2 if male else 8 # 丙寅 index2, 壬申 index8
    return gan_zhi((first+(age-1)*(1 if male else -1))%60)

def test():
    assert fit_grid()==(1,0,1,-1)
    assert all((sex_palace(a,"男"),sex_palace(a,"女"))==(m,f)
               for a,m,f in FIRST_TEN+HELDOUT)
    assert [sex_palace(a,"男") for a in (1,10,49,50)]==[2,2,5,6]
    assert month_from_year("庚",9)=="丙戌"
    assert month_from_year("戊",6)=="己未"
    assert 978-49+1==930 and gan_zhi(14-(49-1))=="庚寅"
    assert 978-50+1==929 and gan_zhi(14-(50-1))=="己丑"
    exceptions=[]
    for age,male,female,edition_note in ANOMALIES:
        predicted=(sex_palace(age,"男"),sex_palace(age,"女"))
        if predicted!=(male,female):
            exceptions.append({"age":age,"as_transcribed":[male,female],
                               "formula_predicts":list(predicted),
                               "edition_note":edition_note})
    assert len(exceptions)==3
    first=FIRST_MAJOR_HYPOTHESIS
    age50=LunarOrdinal(980,2,1)
    age54=LunarOrdinal(984,2,1)
    assert (nominal_age(first),birthday_life_year(first))==(5,4)
    assert (nominal_age(age50),birthday_life_year(age50))==(51,50)
    assert (nominal_age(age54),birthday_life_year(age54))==(55,54)
    assert [major_at(x) for x in (first,age50,age54)]==["丁亥","辛卯","壬辰"]
    assert [small_at(a) for a in (1,50,57)]==["丙寅","乙卯","壬戌"]
    pure_birthday_switch=LunarOrdinal(934,9,9)
    after_50=LunarOrdinal(pure_birthday_switch.year+50,9,9)
    assert (birthday_life_year(pure_birthday_switch),
            birthday_life_year(after_50))==(5,55)
    result={
      "witness":"S.612 978 dated almanac, electronic edited transcription",
      "fit_from_ages":"1..10","nine_palace_params":list(fit_grid()),
      "heldout_within_witness":[{"age":a,"male":m,"female":f} for a,m,f in HELDOUT],
      "counterexamples_as_read":exceptions,
      "birth930_at_978":{"age_nominal":49,"year_stem_branch":"庚寅",
                         "male_nine_palace":5,"female_nine_palace":7},
      "five_tiger_like_978_source":{"heading":"五子元正建法",
                                   "source_excerpt":"乙庚之岁戊为头",
                                   "930_ninth_month":"丙戌"},
      "small_luck_provenance":"Niu2015 attributes male丙寅/female壬申 to S.612, but exact first-age sentence is absent in the inspected electronic version",
      "lunar_ordinal_example":[
        {"model_time":"934 lunar 2/1","nominal":5,"birthday_age":4,"major":major_at(first)},
        {"model_time":"980 lunar 2/1","nominal":51,"birthday_age":50,"major":major_at(age50)},
        {"model_time":"984 lunar 2/1","nominal":55,"birthday_age":54,"major":major_at(age54)}],
      "pure_one_birthday_clock":{"first_major_birthday_age":5,
                                 "fifth_major_birthday_age":55,
                                 "historical_54_辰":"MISMATCH"},
      "limits":["hypothetical month2 major-switch unobserved",
                "two age clocks required to fit 5/50/54 simultaneously",
                "S.612 nine palaces != P4071 twelve zodiac houses",
                "source edition lacks direct small-luck initial stem-branch sentence",
                "same ancient witness internal holdout is not E3"]}
    print(json.dumps(result,ensure_ascii=False,indent=2))

if __name__=="__main__":
    test()
