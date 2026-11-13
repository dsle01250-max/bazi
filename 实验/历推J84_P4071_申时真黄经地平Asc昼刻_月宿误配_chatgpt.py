#!/usr/bin/env python3
# -*- coding:utf-8 -*-
"""J84 P.4071 real ephemeris; pip install pyswisseph==2.10.3.2
Swiss Ephemeris Moshier geocentric tropical-of-date for Julian 930-10-03.
UT+7 modern assumption from Isahaya/Lin 2017 p166. Locations sensitivity only.
E2 P4071 scholarship; original E3 glyphs not autopsied.
"""
import json
try:
    import swisseph as swe
except ImportError as exc:
    raise SystemExit("Install pyswisseph==2.10.3.2 for astronomical validation") from exc

PLANETS={"Sun":swe.SUN,"Moon":swe.MOON,"Mercury":swe.MERCURY,"Venus":swe.VENUS,
         "Mars":swe.MARS,"Jupiter":swe.JUPITER,"Saturn":swe.SATURN}
PLACES={"Lingzhou_candidate":(37.98,106.2),"Dunhuang_candidate":(40.14,94.66)}
SIGNS=("Aries","Taurus","Gemini","Cancer","Leo","Virgo",
       "Libra","Scorpio","Sagittarius","Capricorn","Aquarius","Pisces")

def jd(hour):
    return swe.julday(930,10,3,hour,swe.JUL_CAL)

def longitude(planet,hour=9):
    val,flags=swe.calc_ut(jd(hour),planet,swe.FLG_MOSEPH)
    assert flags&swe.FLG_MOSEPH
    return val[0]

def asc(ut,lat,lon):
    return swe.houses_ex(jd(ut),lat,lon,b'P')[1][0]

def sun_day_length(lat,lon):
    start=swe.julday(930,10,2,15,swe.JUL_CAL)
    _,rise=swe.rise_trans(start,swe.SUN,swe.CALC_RISE,(lon,lat,0),
                          flags=swe.FLG_MOSEPH)
    _,sett=swe.rise_trans(rise[0]+0.03,swe.SUN,swe.CALC_SET,(lon,lat,0),
                          flags=swe.FLG_MOSEPH)
    return (sett[0]-rise[0])*24

def report():
    assert int(swe.julday(930,10,3,12,swe.JUL_CAL))==2061016
    sky={key:[round(longitude(obj,u),6) for u in (8,9,10)]
         for key,obj in PLANETS.items()}
    stella={"Sun":(194.38,194.43),"Moon":(294.30,295.07),
      "Mercury":(177.52,177.59),"Venus":(183.57,184.03),
      "Mars":(176.06,176.10),"Jupiter":(318.06,318.07),
      "Saturn":(278.13,278.13)}
    for key,(lo,hi) in stella.items():
        assert lo-0.8<=sky[key][1]<=hi+0.8
    moon_distance=sky["Moon"][1]-174.10
    venus_difference=197.79-sky["Venus"][1]
    assert moon_distance>120 and 13<venus_difference<15
    assert abs(194.11-sky["Sun"][1])<1
    ascending=longitude(swe.TRUE_NODE)
    descending=(ascending+180)%360
    assert 78.56<descending<109.03
    places={}
    for name,(lat,lon) in PLACES.items():
        u7=[asc(t-7,lat,lon) for t in (15,16,17)]
        mean=[asc(t-lon/15,lat,lon) for t in (15,16,17)]
        assert all(not 210<=v<240 for v in u7+mean)
        daylight=sun_day_length(lat,lon)
        kes=daylight/24*100
        assert 47.5<kes<48.5
        places[name]={
          "lat":lat,"lon":lon,
          "UTCplus7_ASC_deg":[round(x,3) for x in u7],
          "UTCplus7_zodiac":[SIGNS[int(x//30)%12] for x in u7],
          "local_mean_solar_ASC_deg":[round(x,3) for x in mean],
          "local_mean_solar_zodiac":[SIGNS[int(x//30)%12] for x in mean],
          "sunlight_hours":round(daylight,6),
          "daylight_kes":round(kes,4)}
    assert 22073-15873==6200
    anomalistic=225*27.55455 # modern avg: NOT a documented ancient lunar constant
    assert abs(anomalistic-6200)<0.3
    return {"status":"LOCAL_PASS astronomical and arithmetic invariants",
      "swiss_ephemeris_version":swe.version,
      "date":"Julian 930-10-03","clock_assumption":"UTC+7",
      "real_geocentric_tropical_longitudes_UT8_9_10":sky,
      "modern_2017_Stella_Navigator_ranges":stella,
      "ancient_moon_Wing_lodge_2017_range":[157.21,174.10],
      "real_moon_degrees_past_Wing_edge":round(moon_distance,3),
      "ancient_Venus_mapped_minus_true_longitude_deg":round(venus_difference,3),
      "true_ascending_node_deg":round(ascending,3),
      "true_descending_node_deg":round(descending,3),
      "P4071_Rahu_Jing_lodge_range":[78.56,109.03],
      "local_place_and_clock_sensitivity":places,
      "P4071_reported_day_night_kes":[48,52],
      "historic_2017_minggong_day":"Scorpio",
      "single_fixed_Pisces_for_all_of_shen_hour":False,
      "2025_candidate_classic_lookup":{"lunar_month":9,"lunar_day":9,
          "mahāsamnipāta_month9_dark_day9":"Wing","true_moon_Wing":False,
          "calendar_month_identity":"UNVERIFIED"},
      "reported_days":[22073,15873],"difference":6200,
      "225_modern_anomalistic_months_days":round(anomalistic,5),
      "anomalistic_difference_days":round(abs(anomalistic-6200),5),
      "historical_count_formula":"UNVERIFIED",
      "ancient_source_glyphs_E3":"UNREAD",
      "2025_five_annual_planet_off_by_year":"NOT_INDEPENDENTLY_RECALCULATED",
      "S5553_and_P2482_original_palace_rules":"UNREAD",
      "E4_direct_transmission_E5_global_unique_source":"UNPROVEN"}
if __name__=="__main__":
    print(json.dumps(report(),ensure_ascii=False,indent=2))
