#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P27: 1113 Moon-sign held-out discriminator for record-day vs technical-day.

Modern independent geometry only.
- Julian calendar
- Swiss Ephemeris Moshier Moon
- Kyoto longitude used only to convert local mean solar time to UT
- geocentric ecliptic longitude
"""
import json
import unittest
import swisseph as swe

YEAR=1113
MONTH=1
KYOTO_LON=135.7681

SIGNS=[
    "Aries","Taurus","Gemini","Cancer","Leo","Virgo",
    "Libra","Scorpio","Sagittarius","Capricorn","Aquarius","Pisces"
]

def zodiac(lon):
    return SIGNS[int((lon%360)//30)]

def jd_from_lmt(day,hour,lon=KYOTO_LON):
    ut=hour-lon/15.0
    d=day
    while ut<0:
        ut+=24
        d-=1
    while ut>=24:
        ut-=24
        d+=1
    return swe.julday(YEAR,MONTH,d,ut,swe.JUL_CAL)

def moon_lon(day,hour):
    jd=jd_from_lmt(day,hour)
    xx,_=swe.calc_ut(jd,swe.MOON,swe.FLG_MOSEPH)
    return xx[0]%360

def sample(day):
    hours=[1.0,1.5,2.0,2.5,3.0]
    return [{"lmt_hour":h,"longitude":moon_lon(day,h),"sign":zodiac(moon_lon(day,h))}
            for h in hours]

def run():
    a=sample(14)
    b=sample(15)
    a2=moon_lon(14,2.0)
    b2=moon_lon(15,2.0)

    assert all(x["sign"]=="Scorpio" for x in a)
    assert all(x["sign"]=="Sagittarius" for x in b)
    assert abs(a2-228.08799157909428)<1e-8
    assert abs(b2-240.75317349035586)<1e-8

    return {
        "experiment":"P27",
        "historical_field":{
            "natal_presiding_zodiac":"Sagittarius / 人馬宮",
            "definition":"zodiac sign containing the Moon at birth",
            "natal_lunar_station":"尾宿 / Mula",
            "moon_station_degree":4.93,
        },
        "candidate_A_record_layer":{
            "date":"Julian 1113-01-14",
            "sexagenary":"戊申",
            "samples":a,
            "two_oclock_longitude":a2,
            "two_oclock_sign":zodiac(a2),
            "distance_before_sagittarius_ingress_deg":240-a2,
        },
        "candidate_B_technical_layer":{
            "date":"Julian 1113-01-15",
            "sexagenary":"己酉",
            "samples":b,
            "two_oclock_longitude":b2,
            "two_oclock_sign":zodiac(b2),
            "distance_after_sagittarius_ingress_deg":b2-240,
        },
        "moon_24h_motion_deg":b2-a2,
        "decision":{
            "historical_moon_sign_matches":"candidate_B_technical_layer",
            "H1_dual_day_boundary":"STRONGLY_SUPPORTED",
            "H3_copy_error":"OPEN_BUT_UNNECESSARY",
            "H2A_published_reconstructed_dual_calendar":"REFUTED_P26",
            "H2B_unknown_futian_branch":"OPEN_WITHOUT_POSITIVE_EVIDENCE",
            "P22_plus7":"RETRACTED",
        },
        "warning":"Do not equate 尾宿4.93 directly with modern ecliptic longitude without reconstructing the historical lunar-mansion coordinate frame."
    }

class T(unittest.TestCase):
    def test_record_candidate_is_scorpio(self):
        self.assertTrue(all(x["sign"]=="Scorpio" for x in sample(14)))

    def test_technical_candidate_is_sagittarius(self):
        self.assertTrue(all(x["sign"]=="Sagittarius" for x in sample(15)))

    def test_discriminator_matches_historical_field(self):
        self.assertNotEqual(zodiac(moon_lon(14,2)), "Sagittarius")
        self.assertEqual(zodiac(moon_lon(15,2)), "Sagittarius")

    def test_one_day_motion_is_large(self):
        self.assertGreater(moon_lon(15,2)-moon_lon(14,2),12)
        self.assertLess(moon_lon(15,2)-moon_lon(14,2),14)

if __name__=="__main__":
    print(json.dumps(run(),ensure_ascii=False,indent=2))
    unittest.main()
