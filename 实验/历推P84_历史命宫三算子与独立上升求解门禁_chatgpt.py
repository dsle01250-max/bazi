#!/usr/bin/env python3
"""P84 typed historical natal-house selector, not a predictive astrology app.

The 1113 ASC label comes from Kotyk 2018 interpretation of the old chart;
we do NOT recompute it with missing location coordinates. 1268 Moon/Natal
is Kotyk interpretation + Yano 1986 converted approximate 91deg. P4071
Day-Lodge Fang -> Scorpio and opposite Taurus is Ge 2025 hypothesis,
NOT a direct historical astronomical moon position.

All paths are source-tagged; don't replace manuscript text or combine epochs.
"""
from dataclasses import dataclass
from typing import Optional

SIGNS=("白羊","金牛","双子","巨蟹","狮子","处女",
       "天秤","天蝎","人马","摩羯","水瓶","双鱼")
EPOCHS={"JIUZHI":657,"FUTIAN":660,"QR_PLANETS":794,"QR_RAHU_KETU":806}
NATAL_MODES=("ASC_RISING","MOON_SIGN","DAY_LODGE")
EVIDENCE={"1113":"Kotyk2018_p65_Yano1986_p32",
          "1268":"Kotyk2018_p65_Yano1986_p32",
          "930":"Ge2025_P4071_reconstruction"}

def ecliptic_sign(longitude_deg, input_frame):
    if input_frame!="YANO_APPROX_ECLIPTIC_360":
        raise ValueError("360-degree approximate ecliptic input required; not 365Ch")
    i=int((longitude_deg%360)//30)
    return SIGNS[i]

def opposite(sign):
    return SIGNS[(SIGNS.index(sign)+6)%12]

def independently_compute_ascendant(birth_datetime, latitude=None,
                                    longitude=None, time_scale=None,
                                    obliquity=None):
    required=(birth_datetime,latitude,longitude,time_scale,obliquity)
    if any(v is None for v in required):
        raise ValueError("UNCOMPUTABLE_ASC_NO_BIRTH_LOCATION_OR_TIMESCALE")
    raise NotImplementedError("Ancient ASC numeric solver not validated")

@dataclass(frozen=True)
class HistoricalHouseCase:
    id: str
    birth_year: int
    cast_year: Optional[int]
    mode: str
    natal_sign: str
    moon_approx_longitude: Optional[float]
    authority: str
    natal_source_type: str

    def validate(self):
        assert self.mode in NATAL_MODES
        assert self.natal_sign in SIGNS
        assert self.authority==EVIDENCE[self.id]
        assert self.natal_source_type!="UNATTESTED_SOURCE"

CASES=(
    HistoricalHouseCase("1113",1113,1152,"ASC_RISING","天蝎",245.08,
                        EVIDENCE["1113"],"KOTYK_INTERPRETED_TEXT"),
    HistoricalHouseCase("1268",1268,1312,"MOON_SIGN","巨蟹",91.0,
                        EVIDENCE["1268"],"KOTYK_INTERPRETED_TEXT"),
    HistoricalHouseCase("930",930,974,"DAY_LODGE","天蝎",None,
                        EVIDENCE["930"],"GE2025_HYPOTHESIS")
)

def main():
    for c in CASES:c.validate()
    c1113,c1268,c930=CASES
    moon1113=ecliptic_sign(c1113.moon_approx_longitude,
                          "YANO_APPROX_ECLIPTIC_360")
    moon1268=ecliptic_sign(c1268.moon_approx_longitude,
                          "YANO_APPROX_ECLIPTIC_360")
    assert moon1113=="人马" and moon1268=="巨蟹"
    assert c1113.natal_sign=="天蝎" and moon1113!=c1113.natal_sign
    assert moon1113=="人马" # 1113 本主宮, not 本命宮
    assert c1268.natal_sign==moon1268
    assert c930.natal_sign=="天蝎" and opposite(c930.natal_sign)=="金牛"
    assert c1113.birth_year!=c1113.cast_year
    assert c1268.birth_year!=c1268.cast_year
    assert EPOCHS["FUTIAN"]!=EPOCHS["QR_PLANETS"]
    try:
        ecliptic_sign(245.08,"CHINESE_MANSION_CH365")
    except ValueError:pass
    else:raise AssertionError("Invalid frame accepted")
    try:
        independently_compute_ascendant("1113-01-15 local 01-03")
    except ValueError:pass
    else:raise AssertionError("Missing latitude accepted")
    assert len(set(c.mode for c in CASES))==3
    print("1113 natal_source ASC: 天蝎; moon/presider",moon1113)
    print("1268 natal_source MOON: ",moon1268)
    print("930 hypothesis DAY_LODGE 房: 天蝎; body opposite",opposite(c930.natal_sign))
    print("UNIVERSAL_MOON_NATAL disproved by 1113 under Kotyk interpretation")
    print("UNIVERSAL_ASC_NATAL not independently tested for 1268 (location missing)")
    print("NO HISTORICAL SOURCE GLYPHS EMENDED; NO MODERN EPHEMERIS RUN")
    print("ALL_P84_TYPED_INTERFACE_ASSERTIONS_PASS")

if __name__=="__main__":
    main()
