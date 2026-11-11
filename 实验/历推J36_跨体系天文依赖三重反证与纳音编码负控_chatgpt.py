#!/usr/bin/env python3
"""J36: cross-system calendrical/astronomical dependency falsifiers.
All sky positions and ayanamsa=24 degrees in THIS script are SYNTHETIC
controls, NOT historical planetary ephemerides or ancient chart hits.
No network / extra dependencies. E1 geometry and logical sensitivity only.

References:
- Ptolemy Tetrabiblos III.2 (ascendant depends on latitude/time).
- Official Indian Rashtriya Panchang: nirayana/tithi/lagna multiple clocks.
- Chinese J26-J35 branch: monthly solar boundaries, six-jia Nayin and 28 lodges.
See global J36 permanent charter for each source/version limitation.
"""
from math import atan2, cos, degrees, floor, radians, sin

EPSILON_DEG = 23.439291  # example modern obliquity, not ancient historical value
ASSUMED_AYANAMSA = 24.0  # illustrative ONLY, not a value attributed to ancient India

# Comparative input registers, NOT claims that every historical school was identical.
SYSTEMS = {
 "nayin_luming": {"stems_branches", "historical_name_table"},
 "bazi_jieqi": {"tropical_sun_longitude", "day_counter_60", "local_hour", "calendar_rules"},
 "shi_pan_lu_ren": {"calendar_indices", "local_direction", "rotatable_heaven_earth_disks"},
 "ziwei_named_stars": {"lunisolar_month", "lunisolar_day", "hour_branch", "star_placement_rules"},
 "qizheng_siyu": {"historical_ephemeris", "planet_longitudes", "auxiliary_points"},
 "indian_jyotisha": {"sidereal_zero", "lunar_elongation", "planet_longitudes", "rising_ecliptic"},
 "ptolemaic_greek": {"planet_longitudes", "rising_ecliptic", "local_sidereal_time"},
 "arabic_horoscopic": {"historical_ephemeris", "rising_ecliptic", "zodiac_convention"},
 "babylonian_birthday_omens": {"birth_date", "historical_ephemeris", "planet_longitudes"},
}
assert len(SYSTEMS) == 9

def tropical_sign(lam_deg):
    return floor((lam_deg % 360.0) / 30.0)

def sidereal_sign(lam_tropical_deg, ayanamsa_deg):
    return tropical_sign(lam_tropical_deg - ayanamsa_deg)

def bazi_seasonal_month_index(sun_tropical_deg):
    # Yin month=0 begins at solar longitude 315°, Mao month=1 at 345°.
    # This assumes the usual precisely located "jie" boundaries.
    return floor(((sun_tropical_deg - 315.0) % 360.0) / 30.0)

def rising_ecliptic_longitude(phi_deg, local_sidereal_theta_deg, epsilon_deg=EPSILON_DEG):
    """Eastern horizon intersection with the ecliptic, beta=0, no refraction.
    Ecliptic unit vector in equatorial axes:
      p=(cos λ, cos ε sin λ, sin ε sin λ)
    Geocentric zenith: z=(cos φ cos θ, cos φ sin θ, sin φ).
    z · p = A cos λ + B sin λ = 0.
    Solve two opposed horizon intersections; choose the *rising* one,
    with derivative of altitude wrt positive local sidereal angle >0.
    """
    phi, theta, epsilon = map(radians,(phi_deg,local_sidereal_theta_deg,epsilon_deg))
    A = cos(phi)*cos(theta)
    B = cos(phi)*sin(theta)*cos(epsilon)+sin(phi)*sin(epsilon)
    first = degrees(atan2(-A,B))%360.0
    for cand in (first,(first+180.0)%360.0):
        lam = radians(cand)
        right_ascension = atan2(cos(epsilon)*sin(lam),cos(lam))
        horizon_constraint = A*cos(lam)+B*sin(lam)
        if abs(horizon_constraint)<1e-10 and sin(theta-right_ascension)<0:
            return cand
    raise AssertionError("No eastern horizon/ecliptic intersection found")

# Chinese stem and branch follow paired 60 combinations: stem=i mod10, branch=i mod12
TARGET_STEM_BY_BRANCH_GROUP = (6,7,4,5,2,3)  # 庚 辛 戊 己 丙 丁 for 子午 ... 巳亥
ELEMENT_BY_ODD_COUNT = {1:"土",3:"火",5:"水",7:"金",9:"木"}
def nayin_element(sexagenary_index):
    i = sexagenary_index %60
    stem = i%10
    branch = i%12
    final_stem = TARGET_STEM_BY_BRANCH_GROUP[branch%6]
    n = (final_stem-stem)%10+1
    assert n in ELEMENT_BY_ODD_COUNT
    return ELEMENT_BY_ODD_COUNT[n]

def test():
    assert "planet_longitudes" not in SYSTEMS["nayin_luming"]
    assert "planet_longitudes" in SYSTEMS["qizheng_siyu"]
    assert "rising_ecliptic" in SYSTEMS["ptolemaic_greek"]
    assert "rising_ecliptic" in SYSTEMS["indian_jyotisha"]
    # Intervention 1: same solar input, different discretization zero-points
    assert (bazi_seasonal_month_index(344.9),
            bazi_seasonal_month_index(345.1)) == (0,1)  # 寅,卯
    assert (tropical_sign(344.9),tropical_sign(345.1)) == (11,11)  # Pisces/Pisces
    # A 30-degree zodiac from 0° cannot be assumed identical to seasonal jie-month bins.
    print("E1-1 PASS: solar λ 344.9→345.1: Bazi 寅→卯; tropical sign stays Pisces.")

    # Intervention 2: tropical/sidereal differ at *distinct* boundaries.
    ayanamsa=ASSUMED_AYANAMSA
    assert (tropical_sign(29.9),tropical_sign(30.1)) == (0,1)
    assert (sidereal_sign(29.9,ayanamsa),sidereal_sign(30.1,ayanamsa)) == (0,0)
    assert (tropical_sign(53.9),tropical_sign(54.1)) == (1,1)
    assert (sidereal_sign(53.9,ayanamsa),sidereal_sign(54.1,ayanamsa)) == (0,1)
    print("E1-2 PASS: assumed 24° offset; independent tropical and sidereal border crossings.")

    # Intervention 3: latitude at SAME local sidereal time (not same clock timezone)
    a0 = rising_ecliptic_longitude(0,15)
    a40 = rising_ecliptic_longitude(40,15)
    assert abs(a0-103.8116181531089)<1e-6
    assert abs(a40-120.59954091018062)<1e-6
    assert (tropical_sign(a0),tropical_sign(a40))==(3,4)  # Cancer, Leo
    assert (sidereal_sign(a0,ayanamsa),sidereal_sign(a40,ayanamsa))==(2,3)
    print("E1-3 PASS: lat0 asc=%.6f°, lat40 asc=%.6f°; crosses zodiac sign"%(a0,a40))

    # Fixed 60-code derives elements without geographic latitude or planet longitudes.
    outputs = [nayin_element(i) for i in range(60)]
    assert all(outputs.count(element)==12 for element in ELEMENT_BY_ODD_COUNT.values())
    assert [nayin_element(i) for i in range(6)] == ["金","金","火","火","木","木"]
    assert (nayin_element(5),nayin_element(5))==("木","木")
    print("E1-4 PASS: 60 Nayin encoded pillars have 12 of each element; fixed stems/branches unaffected by latitude.")

    # Rule-out accidental information transfer: neither tropical sign nor Nayin
    # alone specifies a unique lunar tithi or longitude; independent registers required.
    sun=10
    moon_a=21.9
    moon_b=22.1
    tithi_a=int(((moon_a-sun)%360)//12)+1
    tithi_b=int(((moon_b-sun)%360)//12)+1
    assert (tithi_a,tithi_b)==(1,2)
    print("E1-5 PASS: moon-sun 11.9→12.1° changes tithi while same hypothetical JDN/day code can be held fixed.")
    print("HISTORICAL E3/E4/E5: UNSCORED. This file is a synthetic counterfactual dependency test.")
if __name__=="__main__":
    test()
