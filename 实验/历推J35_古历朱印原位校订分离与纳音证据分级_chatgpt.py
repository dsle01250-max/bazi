#!/usr/bin/env python3
"""J35 original vs editor reading audit.
Authors' explanations: Kanda/Ito/Okada 1992, NAOJ bulletin 1(3), pp231-235.
The explicit slips here are OTHER annotation types, NOT observed 27-lodge
red stamps; never score those as calendrical mansion failures/successes.
The original scan has NOT been eye-verified by this script's author.
"""
from dataclasses import dataclass
from typing import Optional
from fractions import Fraction

@dataclass(frozen=True)
class Mark:
    year: int
    month: int
    observed_day: Optional[int]       # None = between columns
    observed_between: Optional[tuple]
    label: str
    editor_proposed_day: int
    editorial_class: str
    correction_certainty: str
    corrected_direction: Optional[str] = None
    def __post_init__(self):
        assert (self.observed_day is None)==(self.observed_between is not None)
        assert self.editorial_class in {"location","location_and_value","tentative_location"}
    def integer_shift(self):
        if self.observed_day is None:
            return None
        return self.editor_proposed_day-self.observed_day

MARKS=(
    Mark(1345,4,None,(1,2),"朱印(上欄)",1,"location","べき"),
    Mark(1345,5,2,None,"朱印(上欄)",1,"location","べき"),
    Mark(1345,6,1,None,"とううにし",2,"location","断述（甲寅の暦注）"),
    Mark(1345,6,9,None,"大将くんうしとら",12,"location","べき"),
    Mark(1345,6,9,None,"とくううし",12,"location_and_value","べき","北"),
    Mark(1345,6,25,None,"大将くんひかし",24,"location_and_value","と考えられる","南"),
    Mark(1345,6,27,None,"やまいをみす",26,"location","と考えられる"),
    Mark(1346,6,21,None,"らうさく",20,"location","べき"),
    Mark(1346,8,5,None,"らうさく",3,"location","べき"),
    Mark(1347,8,16,None,"けしき",15,"tentative_location","誤りか"),
)
assert len(MARKS)==10

@dataclass(frozen=True)
class OriginalExpectation:
    source: str
    year: int
    lunar_month: int
    lunar_day: int
    julian_jdn: int
    expected_27: str
    weekday: str
    locked_28_negative: str
    observed_original_27: Optional[str]=None
    observed_original_weekday: Optional[str]=None
    raw_stamp_date: Optional[int]=None
    editor_assigned_stamp_date: Optional[int]=None
    def score(self):
        # Incomplete evidence yields NO SCORE, never an automatic success.
        if (self.observed_original_27 is None
            or self.observed_original_weekday is None
            or self.raw_stamp_date is None):
            return None
        return (self.observed_original_27==self.expected_27
                and self.observed_original_weekday==self.weekday
                and self.raw_stamp_date==self.lunar_day)

PENDING=(
    OriginalExpectation("荘厳寺康永4版暦",1345,8,1,2212559,"角","日","虚"),
    OriginalExpectation("荘厳寺康永5書写暦",1346,2,1,2212737,"奎","水","参"),
)

# Carrier statement from Kanda et al. pp233-235, NOT individual quoted Nayin characters.
# 1310 uses a transmitted reprint: original physical fragment has disappeared.
NAYIN_CARRIERS={
    1288:("弘安11","金沢文庫 old-calendar photographs","COLUMN_PRESENT_TEXT_UNREAD"),
    1291:("正応4","金沢文庫 old-calendar photographs","COLUMN_PRESENT_TEXT_UNREAD"),
    1310:("延慶3","続群書類従31 transcription; physical fragment lost","COLUMN_PRESENT_TEXT_UNREAD"),
    1345:("康永4","荘厳寺 blockprint","COLUMN_PRESENT_TEXT_UNREAD"),
    1346:("康永5","荘厳寺 manuscript","COLUMN_NOT_PRESENT"),
    1347:("貞和3","荘厳寺 manuscript","COLUMN_NOT_PRESENT"),
}
def julian_jdn(y,m,d):
    a=(14-m)//12
    Y=y+4800-a; M=m+12*a-3
    return d+(153*M+2)//5+365*Y+Y//4-32083

def test():
    assert len({m.year for m in MARKS})==3
    assert all(m.editorial_class!="observed_mansion" for m in MARKS)
    assert sum(m.integer_shift() is not None for m in MARKS)==9
    assert set(m.integer_shift() for m in MARKS)=={None,-2,-1,1,3}
    # Original positions MUST remain intact. Editor proposed dates are separate.
    assert MARKS[0].observed_day is None and MARKS[0].observed_between==(1,2)
    assert MARKS[2].observed_day==1 and MARKS[2].editor_proposed_day==2
    assert MARKS[4].corrected_direction=="北"
    assert MARKS[5].corrected_direction=="南"
    assert MARKS[-1].correction_certainty=="誤りか"
    assert [r.score() for r in PENDING]==[None,None]
    assert julian_jdn(1345,8,28)==PENDING[0].julian_jdn
    assert julian_jdn(1346,2,22)==PENDING[1].julian_jdn
    assert PENDING[0].julian_jdn%7==6
    assert PENDING[1].julian_jdn%7==2
    assert [NAYIN_CARRIERS[y][2] for y in (1346,1347)]==["COLUMN_NOT_PRESENT"]*2
    assert all(NAYIN_CARRIERS[y][2]=="COLUMN_PRESENT_TEXT_UNREAD"
               for y in (1288,1291,1310,1345))
    assert "lost" in NAYIN_CARRIERS[1310][1]
    # Different 360 counters from J34: neither encodes raw stamp location.
    solar_omitted=Fraction(3068055,8400)-360
    lunar_surplus=360-12*Fraction(248057,8400)
    assert solar_omitted==Fraction(2937,560)
    assert lunar_surplus==Fraction(3943,700)
    print("PASS J35: 10 author-reported apparent slips, 9 integer date differences")
    print("PASS J35: author proposal preserved; manuscript's physical raw position never overwritten")
    print("PASS J35: 1288/1291/1310/1345 NAYIN COLUMN PRESENT, exact words UNREAD")
    print("PASS J35: 1346/1347 NAYIN column absent; 1310 original lost")
    print("PENDING J35: 1345-8-1=角/日 vs 28虚; 1346-2-1=奎/水 vs 28参")
    print("UNSCORED J35: two mansion day observations, any specific printed NAYIN word")
if __name__=="__main__":
    test()
