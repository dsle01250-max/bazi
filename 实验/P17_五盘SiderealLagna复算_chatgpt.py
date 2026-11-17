#!/usr/bin/env python3
# P17: five historical cross-check charts; reproduction, not historical proof.
# Dependency: pyswisseph 2.10.03; Python 3.9+ with tzdata Asia/Shanghai.
import datetime as dt
import json
from zoneinfo import ZoneInfo
import swisseph as swe

LAT, LON = 39.9042, 116.4074  # Beijing city-center assumption, NOT original metadata
TZ = ZoneInfo("Asia/Shanghai")
BRANCH_BY_SIGN = ("戌", "酉", "申", "未", "午", "巳", "辰", "卯", "寅", "丑", "子", "亥")
ORDINAL_TO_BRANCH = ("寅", "卯", "辰", "巳", "午", "未", "申", "酉", "戌", "亥", "子", "丑")
# Lunar/solar month numbers and traditional hour numbers are inputs transcribed from
# the 2026-06-01 v3 research note, not fitted to ephemeris output.
SAMPLES = (
    ("ld", (1987, 10, 12, 6, 50), 9, 2, "辰"),
    ("lwy", (1988, 3, 22, 13, 30), 2, 6, "未"),
    ("A", (2026, 4, 27, 4, 30), 3, 1, "亥"),
    ("B", (2026, 5, 27, 4, 30), 4, 1, "戌"),
    ("C", (2026, 6, 27, 10, 30), 5, 4, "午"),
)

def local_to_jd(parts):
    local = dt.datetime(*parts, tzinfo=TZ)
    utc = local.astimezone(dt.timezone.utc)
    return swe.julday(utc.year, utc.month, utc.day,
                      utc.hour + utc.minute / 60 + utc.second / 3600), utc

def ascendant(jd, flag):
    # Ascendant is ascmc[0]; house system P does not change this horizon point.
    return swe.houses_ex(jd, LAT, LON, hsys=b"P", flags=flag)[1][0] % 360

def calc_branch(month, hour):
    value = (14 - month - hour - 1) % 12
    return ORDINAL_TO_BRANCH[value]

def minutes_from_sunrise(jd):
    # Locate closest sunrise; horizon definition uses Swiss Ephemeris defaults.
    candidates = [swe.rise_trans(jd + shift, swe.SUN, swe.CALC_RISE,
                 (LON, LAT, 0.0))[1][0] for shift in (-1, 0)]
    return round((jd - min(candidates, key=lambda t: abs(t - jd))) * 1440, 2)

def boundary_offset_minutes(jd, target):
    # Only used when the selected ecliptic-sign boundary is within +/-30 minutes.
    a, b = -30.0, 30.0
    if not (ascendant(jd + a / 1440, swe.FLG_SIDEREAL) < target <
            ascendant(jd + b / 1440, swe.FLG_SIDEREAL)):
        return None
    for _ in range(42):
        mid = (a + b) / 2
        if ascendant(jd + mid / 1440, swe.FLG_SIDEREAL) < target:
            a = mid
        else:
            b = mid
    return round((a + b) / 2, 3)

def compute(mode_name, mode_id):
    swe.set_sid_mode(mode_id)
    out = []
    for name, parts, month, hour, attested in SAMPLES:
        jd, utc = local_to_jd(parts)
        sid = ascendant(jd, swe.FLG_SIDEREAL)
        tropical = ascendant(jd, 0)
        computed = calc_branch(month, hour)
        assert computed == attested, (name, computed, attested)
        entry = {
            "id": name, "local": "%04d-%02d-%02d %02d:%02d" % parts,
            "utc": utc.isoformat(), "jd_ut": round(jd, 9),
            "month_ordinal": month, "hour_ordinal": hour,
            "formula_branch": computed,
            "tropical_asc_deg": round(tropical, 5),
            "sidereal_asc_deg": round(sid, 5),
            "ayanamsa_deg": round(swe.get_ayanamsa_ut(jd), 5),
            "sidereal_branch": BRANCH_BY_SIGN[int(sid // 30)],
            "match": BRANCH_BY_SIGN[int(sid // 30)] == computed,
            "minutes_relative_sunrise": minutes_from_sunrise(jd),
        }
        if mode_name == "Lahiri" and name in ("ld", "B"):
            entry["boundary_offset_min"] = boundary_offset_minutes(
                jd, 180 if name == "ld" else 30)
        out.append(entry)
    return out

def main():
    modes = {"Lahiri": swe.SIDM_LAHIRI,
             "Raman": swe.SIDM_RAMAN,
             "Krishnamurti": swe.SIDM_KRISHNAMURTI}
    all_results = {name: compute(name, code) for name, code in modes.items()}
    counts = {name: sum(r["match"] for r in rows)
              for name, rows in all_results.items()}
    # Golden tests validate this frozen parameterization, NOT universal fit.
    assert counts == {"Lahiri": 3, "Raman": 4, "Krishnamurti": 3}, counts
    lahiri = all_results["Lahiri"]
    assert lahiri[0]["sidereal_branch"] == "巳"
    assert lahiri[3]["sidereal_branch"] == "酉"
    assert 3.0 < lahiri[0]["boundary_offset_min"] < 3.5
    assert -12.5 < lahiri[3]["boundary_offset_min"] < -11.5
    print(json.dumps({"experiment": "P17", "swisseph": swe.version,
                      "location": {"lat": LAT, "lon": LON},
                      "timezone": "Asia/Shanghai", "counts": counts,
                      "cases": all_results}, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
