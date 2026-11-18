#!/usr/bin/env python3
"""P24: 符天历积日一基计数、1268闭合与1113一日冲突。纯标准库。"""
import math
import unittest

STEMS=list("甲乙丙丁戊己庚辛壬癸")
BRANCHES=list("子丑寅卯辰巳午未申酉戌亥")
SEX=[STEMS[i%10]+BRANCHES[i%12] for i in range(60)]
WEEK=["日","月","火","水","木","金","土"]

EPOCH_SEX="壬寅"
EPOCH_WEEK="日"
EPOCH_DAY_NUMBER=1962169  # Takesako 2022 control anchor label

CASES={
    "1240_control":{"N":212105,"attested_sex":"丙午","attested_week":"木"},
    "1113":{"N":165428,"attested_sex":"戊申","attested_week":"水"},
    "1268":{"N":222245,"attested_sex":"丙午","attested_week":None},
}

def advance(n):
    """Accumulated day is inclusive: epoch day is N=1."""
    return n-1

def phase(n):
    a=advance(n)
    return {"mod7":a%7,"mod28":a%28,"mod60":a%60,"mod420":a%420}

def predict(n):
    a=advance(n)
    sex=SEX[(SEX.index(EPOCH_SEX)+a)%60]
    week=WEEK[(WEEK.index(EPOCH_WEEK)+a)%7]
    return sex,week

def absolute_day_number(n):
    return EPOCH_DAY_NUMBER + n - 1

class T(unittest.TestCase):
    def test_cycle(self):
        self.assertEqual(math.lcm(28,60),420)
        self.assertEqual(420%7,0)

    def test_1240_control_proves_inclusive_count(self):
        self.assertEqual(predict(212105),("丙午","木"))

    def test_1268_sexagenary_closure(self):
        self.assertEqual(predict(222245)[0],"丙午")
        self.assertEqual(phase(222245),{"mod7":1,"mod28":8,"mod60":4,"mod420":64})

    def test_1113_weekday_closes_but_sexagenary_conflicts_by_one(self):
        self.assertEqual(predict(165428),("己酉","水"))
        self.assertEqual(SEX[(SEX.index("戊申")+1)%60],"己酉")
        self.assertEqual(phase(165428),{"mod7":3,"mod28":3,"mod60":7,"mod420":367})

    def test_absolute_day_number_targets(self):
        self.assertEqual(absolute_day_number(165428),2127596)
        self.assertEqual(absolute_day_number(222245),2184413)

if __name__=="__main__":
    for k,c in CASES.items():
        print(k,"N=",c["N"],"phase=",phase(c["N"]),"pred=",predict(c["N"]),"daynum=",absolute_day_number(c["N"]))
    unittest.main()
