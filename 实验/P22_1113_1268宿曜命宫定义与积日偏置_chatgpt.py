#!/usr/bin/env python3
"""P22 historical negative control, corrected by P24.

The original P22 used swe.julday without an explicit calendar, which means
proleptic Gregorian. That produced an artificial +7 / 660-02-11 closure.
P24 supersedes that historical interpretation.
"""
import json, unittest, swisseph as swe

CASES=[("1113",1113,1,15,165428),("1268",1268,8,6,222245)]
EPOCHS=[("rainwater_label",660,2,18),("old_posthoc_02_11",660,2,11)]

def jd(y,m,d,cal):
    return swe.julday(y,m,d,0,cal)

def calc(cal):
    out={}
    for name,y,m,d,n in CASES:
        out[name]={}
        for en,ey,em,ed in EPOCHS:
            delta=jd(y,m,d,cal)-jd(ey,em,ed,cal)
            out[name][en]={"elapsed_days":delta,"record_minus_elapsed":n-delta}
    return out

class T(unittest.TestCase):
    def test_reproduce_old_gregorian_artifact(self):
        x=calc(swe.GREG_CAL)
        self.assertEqual(x["1113"]["rainwater_label"]["record_minus_elapsed"],7)
        self.assertEqual(x["1268"]["rainwater_label"]["record_minus_elapsed"],7)
        self.assertEqual(x["1113"]["old_posthoc_02_11"]["record_minus_elapsed"],0)
        self.assertEqual(x["1268"]["old_posthoc_02_11"]["record_minus_elapsed"],0)

    def test_julian_does_not_preserve_old_closure(self):
        x=calc(swe.JUL_CAL)
        self.assertEqual(x["1113"]["rainwater_label"]["record_minus_elapsed"],3)
        self.assertEqual(x["1268"]["rainwater_label"]["record_minus_elapsed"],3)
        self.assertEqual(x["1113"]["old_posthoc_02_11"]["record_minus_elapsed"],-4)
        self.assertEqual(x["1268"]["old_posthoc_02_11"]["record_minus_elapsed"],-4)

if __name__=="__main__":
    print(json.dumps({
      "experiment":"P22",
      "status":"SUPERSEDED_BY_P24",
      "old_gregorian_artifact":calc(swe.GREG_CAL),
      "julian_negative_control":calc(swe.JUL_CAL),
      "correction":"Do not infer a +7 historical epoch offset or a 660-02-11 Futian epoch from nominal Western-date subtraction. P24 uses the absolute day-number anchor and inclusive accumulated-day semantics."
    },ensure_ascii=False,indent=2))
    unittest.main()
