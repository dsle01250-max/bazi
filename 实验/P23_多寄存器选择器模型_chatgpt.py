#!/usr/bin/env python3
"""P23 multi-register model; P24 correction applies inclusive accumulated-day phase."""
import unittest, math

PALACES=["Aries","Taurus","Gemini","Cancer","Leo","Virgo","Libra","Scorpio","Sagittarius","Capricorn","Aquarius","Pisces"]
BRANCHES=["戌","酉","申","未","午","巳","辰","卯","寅","丑","子","亥"]
P2B=dict(zip(PALACES,BRANCHES))

CASES={
 "1113":{"N":165428,"natal_zodiac":"Scorpio","selector":"Ascendant","presiding_zodiac":"Sagittarius","presiding_selector":"Moon"},
 "1268":{"N":222245,"natal_zodiac":None,"selector":"Moon"}
}

def raw_count_mod(n):
    """Diagnostic only: raw stored count modulo cycles."""
    return {"mod7":n%7,"mod28":n%28,"mod60":n%60,"mod420":n%420}

def phase(n):
    """P24 correction: accumulated day includes the epoch day as day 1."""
    a=n-1
    return {"mod7":a%7,"mod28":a%28,"mod60":a%60,"mod420":a%420}

def shift7(n):
    a=phase(n); b=phase(n-7)
    return {k:(a[k],b[k]) for k in a}

class T(unittest.TestCase):
    def test_palace_branch_bijection(self):
        self.assertEqual(len(P2B),12)
        self.assertEqual(len(set(P2B.values())),12)
        self.assertEqual(P2B["Aries"],"戌")
        self.assertEqual(P2B["Scorpio"],"卯")
        self.assertEqual(P2B["Sagittarius"],"寅")
        self.assertEqual(P2B["Pisces"],"亥")
    def test_seven_day_shift_invisible_to_week(self):
        for c in CASES.values():
            n=c["N"]
            self.assertEqual(phase(n)["mod7"],phase(n-7)["mod7"])
            self.assertNotEqual(phase(n)["mod28"],phase(n-7)["mod28"])
            self.assertNotEqual(phase(n)["mod60"],phase(n-7)["mod60"])
    def test_420_structure(self):
        self.assertEqual(math.lcm(28,60),420)
    def test_p24_phase_regression(self):
        self.assertEqual(phase(165428),{"mod7":3,"mod28":3,"mod60":7,"mod420":367})
        self.assertEqual(phase(222245),{"mod7":1,"mod28":8,"mod60":4,"mod420":64})
    def test_1113_two_selectors(self):
        c=CASES["1113"]
        self.assertNotEqual(c["selector"],c["presiding_selector"])
        self.assertEqual(P2B[c["natal_zodiac"]],"卯")
        self.assertEqual(P2B[c["presiding_zodiac"]],"寅")

if __name__=="__main__":
    for k,c in CASES.items():
        print(k,"raw=",raw_count_mod(c["N"]),"phase=",phase(c["N"]),"shift7=",shift7(c["N"]))
    unittest.main()
