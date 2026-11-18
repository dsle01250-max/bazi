#!/usr/bin/env python3
"""P25: 1113丑时一日差的竞争模型与双日界最小验证。纯标准库。"""
import unittest

# P24 frozen values
FUTIAN_EPOCH_DAY_LABEL = 1962169
N1113 = 165428
N1268 = 222245

# Modern-midnight date labels used only as a projection/check
JDN_1113_RECORD = 2127595   # 天永3年12月25日 戊申
JDN_1113_TECH = 2127596     # next midnight-based day, 己酉 / Wednesday
JDN_1268_RECORD = 2184413   # 文永5年6月26日 丙午 (P24 accumulated-day target)

SEX_1113_RECORD = "戊申"
SEX_1113_TECH = "己酉"
WEEK_1113_TECH = "水曜"

def accumulated_target(n):
    """Futian accumulated day is one-based/inclusive."""
    return FUTIAN_EPOCH_DAY_LABEL + n - 1

def social_label_from_technical(technical_day, hour_branch, boundary_after_chou=True):
    """Minimal historical-date model.

    If the event is in 丑时 and the social/recording day changes only after 丑
    (at 寅/dawn), the social date label remains the preceding day while the
    technical/midnight-based day is already next day.
    This is a discrete model, not a claim that every medieval Japanese source
    used exactly the same clock boundary.
    """
    if boundary_after_chou and hour_branch == "丑":
        return technical_day - 1
    return technical_day

def model_scores():
    return {
        "H1_dual_boundary": {
            "text_emendations": 0,
            "fits_1113_record_day": social_label_from_technical(JDN_1113_TECH,"丑")==JDN_1113_RECORD,
            "fits_1113_technical_day": accumulated_target(N1113)==JDN_1113_TECH,
            "fits_1268_no_shift_at_hai": social_label_from_technical(accumulated_target(N1268),"亥")==accumulated_target(N1268),
            "historical_mechanism_independently_attested": True
        },
        "H2_dual_calendar": {
            "text_emendations": 0,
            "fits_one_day_in_principle": True,
            "1113_specific_month_reconstruction": False
        },
        "H3_copy_error": {
            "text_emendations": 1,
            "can_force_closure": True,
            "variant_attested": False
        },
        "H4_plus7_epoch": {
            "status": "RETRACTED_P24"
        }
    }

class T(unittest.TestCase):
    def test_1113_accumulated_target(self):
        self.assertEqual(accumulated_target(N1113),2127596)

    def test_1113_dual_boundary_reconciles_record_and_technical_days(self):
        self.assertEqual(social_label_from_technical(2127596,"丑"),2127595)

    def test_1268_hai_is_negative_control(self):
        target=accumulated_target(N1268)
        self.assertEqual(target,2184413)
        self.assertEqual(social_label_from_technical(target,"亥"),target)

    def test_no_plus7_resurrection(self):
        self.assertEqual(model_scores()["H4_plus7_epoch"]["status"],"RETRACTED_P24")

if __name__=="__main__":
    import json
    print(json.dumps({
      "1113":{
        "record_layer":{"day_label":JDN_1113_RECORD,"sexagenary":SEX_1113_RECORD,"hour":"丑"},
        "technical_layer":{"day_label":accumulated_target(N1113),"sexagenary":SEX_1113_TECH,"weekday":WEEK_1113_TECH},
        "dual_boundary_reconciles":social_label_from_technical(accumulated_target(N1113),"丑")==JDN_1113_RECORD
      },
      "1268":{
        "hour":"亥","technical_day_label":accumulated_target(N1268),
        "dual_boundary_shift":social_label_from_technical(accumulated_target(N1268),"亥")-accumulated_target(N1268)
      },
      "models":model_scores()
    },ensure_ascii=False,indent=2))
    unittest.main()
