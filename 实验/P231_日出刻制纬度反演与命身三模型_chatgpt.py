#!/usr/bin/env python3
# P231: reproducible sensitivity test. Model calculations only, NOT ancient provenance proof.
# stdlib only; no network, no ephemeris; seasonal longitude uses a uniform mean-motion proxy.
import math

EPSILON_DEG = 23.4393
TROPICAL_YEAR = 365.2422
WINTER_LON = 270 + 19 * 360 / TROPICAL_YEAR
SUMMER_LON = 90 + 15 * 360 / TROPICAL_YEAR
NAMES = "子丑寅卯辰巳午未申酉戌亥"

def declination(lon_deg):
    return math.asin(math.sin(math.radians(EPSILON_DEG)) *
                     math.sin(math.radians(lon_deg)))

def rise_time(latitude_deg, lon_deg, center_alt_deg=0.0):
    phi = math.radians(latitude_deg)
    dec = declination(lon_deg)
    alt = math.radians(center_alt_deg)
    c = (math.sin(alt)-math.sin(phi)*math.sin(dec))/(math.cos(phi)*math.cos(dec))
    if not -1 <= c <= 1:
        raise ValueError("No sunrise at this latitude and season")
    return 12 - math.degrees(math.acos(c)) / 15

def solve_latitude(lon_deg, hour, center_alt_deg=0.0):
    a, b = 0.0, 60.0
    if not (min(rise_time(a, lon_deg, center_alt_deg),
                rise_time(b, lon_deg, center_alt_deg)) <= hour <=
            max(rise_time(a, lon_deg, center_alt_deg),
                rise_time(b, lon_deg, center_alt_deg))):
        raise ValueError("Time outside 0-60N range")
    growing = rise_time(b, lon_deg, center_alt_deg) > rise_time(a, lon_deg, center_alt_deg)
    for _ in range(70):
        middle = (a + b) / 2
        if (rise_time(middle, lon_deg, center_alt_deg) < hour) == growing:
            a = middle
        else:
            b = middle
    return (a+b)/2

def plate(sun_branch, moon_branch, birth_branch, sunrise_anchor, model):
    s, l, h, r = sun_branch, moon_branch, birth_branch, sunrise_anchor
    if model == "F0":
        return ((s+3-h)%12, (l+9-h)%12)
    if model == "F1":
        return ((s+r-h)%12, (l+9-h)%12)
    if model == "F2":
        return ((s+r-h)%12, (l+r+6-h)%12)
    raise ValueError(model)

def main():
    print("P231 STANDARD LIBRARY REAL EXECUTION")
    print(f"longitude_proxy winter+19={WINTER_LON:.6f} summer+15={SUMMER_LON:.6f}")
    # 辰初初 is a time BIN: the first 14.4 minutes; 寅正四 is final 2.4 minutes.
    for alt, tag in [(0.0, "GEOMETRIC_CENTER"), (-0.833, "APPARENT_UPPER_LIMB")]:
        w = [solve_latitude(WINTER_LON, x, alt) for x in (7., 7.24)]
        su = [solve_latitude(SUMMER_LON, x, alt) for x in (4.96, 5.)]
        print(f"{tag} winter_phi=[{w[0]:.6f},{w[1]:.6f}] "
              f"summer_phi=[{min(su):.6f},{max(su):.6f}] "
              f"intersection=[{max(w[0],min(su)):.6f},{min(w[1],max(su)):.6f}]")
        assert (max(w[0],min(su)) <= min(w[1],max(su))) == (alt == 0.0)
    for day_ke in (59,62):
        solstice_sunrise = 12 - (day_ke*24/100)/2
        print(f"summer_{day_ke}ke_phi={solve_latitude(90,solstice_sunrise):.6f}")
    assert abs(solve_latitude(90,12-59*.24/2) - 32.7612429583) < 1e-5
    sample = (1,11,6,4)  # synthetic, NOT a birth record
    print("synthetic_input: S=丑 L=亥 H=午 R=辰")
    for model in ("F0","F1","F2"):
        m,b = plate(*sample,model)
        print(f"{model}: 命={NAMES[m]} 身={NAMES[b]} (M={m} B={b})")
    # exhaustive branch algebra, R=2/3/4, all 12^3 solar/lunar/hour combinations
    count = 0
    for r in (2,3,4):
        for s in range(12):
            for l in range(12):
                for h in range(12):
                    p0,p1,p2 = [plate(s,l,h,r,m) for m in ("F0","F1","F2")]
                    assert ((p0[1]-p0[0])%12==(l-s+6)%12)
                    assert ((p1[1]-p1[0])%12==(l-s+9-r)%12)
                    assert ((p2[1]-p2[0])%12==(l-s+6)%12)
                    assert (len({p0,p1,p2}) == (1 if r==3 else 3))
                    count+=1
    print(f"branch_models_checked={count} PASS")
    print("E1 PASS; historical-source S1/E3/E4/E5 NOT_TESTED")

if __name__ == "__main__":
    main()
