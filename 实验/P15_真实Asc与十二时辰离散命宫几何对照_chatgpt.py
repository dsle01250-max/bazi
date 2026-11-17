#!/usr/bin/env python3
"""P15: real geometric Ascendant vs discrete 12-branch chart operators.

Pure Python standard library. Controlled ideal-sphere experiment.

IMPORTANT COORDINATE NOTE: the returned Ascendant longitude is tropical/equinox-of-date.
No ayanamsa is applied. SIDEREAL_RATE below advances local sidereal angle only;
it does NOT convert tropical ecliptic longitude to a sidereal zodiac. Therefore
this script is not, by itself, a Sidereal Lagna calculator or a reproduction
of the legacy 4/5 claim.

- geometric solar center; no atmospheric refraction
- mean solar ecliptic motion, fixed mean obliquity for each run
- local sidereal rotation advances at 360 / 23.9344696 degrees per mean solar hour
- rising ecliptic/horizon intersection selected by negative hour angle
- local apparent solar time is recovered from the Sun's hour angle

Compared null models:
1) equal ecliptic-longitude speed: lambda_sun + 15 deg/hour
2) fixed 卯 branch reference: lambda_sun + 30*(H-卯)
3) sunrise branch reference: lambda_sun + 30*(H-R)

The branch-to-ecliptic sign convention uses the established reverse mapping
子= Aquarius, 丑=Capricorn, ... 戌=Aries, so increasing branch index maps
to decreasing ecliptic longitude. The positive longitude increments above
are a comparison convention, not a claim that every source uses this exact
operator. This does not reproduce the missing 4/5 B-level sample set.
"""

from math import acos, asin, atan2, cos, degrees, floor, radians, sin, sqrt, tan

EPS_DEFAULT = 23.4392911
SIDEREAL_RATE = 360.0 / 23.9344696
SOLAR_LONGITUDE_RATE = 360.0 / 365.2422 / 24.0
# Local sidereal-angle rotation rate; not an ayanamsa / sidereal-zodiac offset.
STEP_HOURS = 0.25
BRANCHES = ["子", "丑", "寅", "卯", "辰", "巳", "午", "未", "申", "酉", "戌", "亥"]
Q_MAO = 3


def wrap180(value):
    return (value + 180.0) % 360.0 - 180.0


def ecl_to_eq(longitude, epsilon=EPS_DEFAULT):
    lam = radians(longitude)
    eps = radians(epsilon)
    ra = degrees(atan2(sin(lam) * cos(eps), cos(lam))) % 360.0
    dec = degrees(asin(sin(eps) * sin(lam)))
    return ra, dec


def rising_longitude(latitude, theta, epsilon=EPS_DEFAULT):
    """Return the ecliptic longitude on the eastern geometric horizon."""
    p, t, e = map(radians, (latitude, theta, epsilon))
    a = cos(p) * cos(t)
    b = cos(p) * sin(t) * cos(e) + sin(p) * sin(e)
    first = degrees(atan2(-a, b)) % 360.0

    for longitude in (first, (first + 180.0) % 360.0):
        lam = radians(longitude)
        ra = atan2(cos(e) * sin(lam), cos(lam))
        if sin(t - ra) < 0.0:
            return longitude

    raise ValueError("eastern horizon intersection not found")


def sunrise_state(latitude, sun_longitude, epsilon=EPS_DEFAULT):
    ra, dec = ecl_to_eq(sun_longitude, epsilon)
    x = -tan(radians(latitude)) * tan(radians(dec))
    if not -1.0 <= x <= 1.0:
        raise ValueError("polar day/night: no ordinary sunrise")

    h0 = -degrees(acos(x))
    theta0 = (ra + h0) % 360.0
    apparent_sunrise = (12.0 + h0 / 15.0) % 24.0
    return theta0, apparent_sunrise


def sun_state(latitude, sun_longitude, elapsed, epsilon=EPS_DEFAULT):
    theta0, _ = sunrise_state(latitude, sun_longitude, epsilon)
    current_longitude = (sun_longitude + SOLAR_LONGITUDE_RATE * elapsed) % 360.0
    ra, dec = ecl_to_eq(current_longitude, epsilon)
    theta = (theta0 + SIDEREAL_RATE * elapsed) % 360.0
    hour_angle = wrap180(theta - ra)

    altitude_sine = (
        sin(radians(latitude)) * sin(radians(dec))
        + cos(radians(latitude)) * cos(radians(dec)) * cos(radians(hour_angle))
    )
    return current_longitude, ra, dec, theta, hour_angle, altitude_sine


def sunset_elapsed(latitude, sun_longitude, epsilon=EPS_DEFAULT):
    """Find the first post-sunrise Sun altitude crossing from above to below horizon."""
    previous_t = 0.0
    previous_f = sun_state(latitude, sun_longitude, 0.0, epsilon)[-1]

    for index in range(1, 97):
        current_t = index * 0.25
        current_f = sun_state(latitude, sun_longitude, current_t, epsilon)[-1]

        if previous_f > 0.0 and current_f <= 0.0:
            low, high = previous_t, current_t
            for _ in range(60):
                middle = (low + high) / 2.0
                middle_value = sun_state(latitude, sun_longitude, middle, epsilon)[-1]
                if middle_value > 0.0:
                    low = middle
                else:
                    high = middle
            return (low + high) / 2.0

        previous_t, previous_f = current_t, current_f

    raise ValueError("sunset not found")


def branch_index(apparent_solar_time):
    """子=0; 子时 23:00-01:00, 丑 01:00-03:00, ..."""
    return int(floor((apparent_solar_time + 1.0) / 2.0)) % 12


def branch_at(latitude, sun_longitude, elapsed, epsilon=EPS_DEFAULT):
    _, _, _, _, hour_angle, _ = sun_state(latitude, sun_longitude, elapsed, epsilon)
    apparent_time = (12.0 + hour_angle / 15.0) % 24.0
    return branch_index(apparent_time), apparent_time


def ascendant_at(latitude, sun_longitude, elapsed, epsilon=EPS_DEFAULT):
    theta0, _ = sunrise_state(latitude, sun_longitude, epsilon)
    theta = (theta0 + SIDEREAL_RATE * elapsed) % 360.0
    return rising_longitude(latitude, theta, epsilon)


def circular_stats(actual, predicted):
    errors = [wrap180(a - p) for a, p in zip(actual, predicted)]
    return (
        sum(abs(error) for error in errors) / len(errors),
        sqrt(sum(error * error for error in errors) / len(errors)),
        max(abs(error) for error in errors),
    )


def full_day_metrics(latitude, sun_longitude, epsilon=EPS_DEFAULT):
    _, sunrise_apparent = sunrise_state(latitude, sun_longitude, epsilon)
    sunset = sunset_elapsed(latitude, sun_longitude, epsilon)
    sunrise_branch = branch_index(sunrise_apparent)

    times = [index * STEP_HOURS for index in range(int(sunset / STEP_HOURS))]
    times.append(sunset)

    actual = []
    equal_speed = []
    fixed_mao = []
    sunrise_r = []

    for elapsed in times:
        sun_now = sun_state(latitude, sun_longitude, elapsed, epsilon)[0]
        asc = ascendant_at(latitude, sun_longitude, elapsed, epsilon)
        birth_branch, _ = branch_at(latitude, sun_longitude, elapsed, epsilon)

        fixed_delta = (birth_branch - Q_MAO) % 12
        sunrise_delta = (birth_branch - sunrise_branch) % 12

        actual.append(asc)
        equal_speed.append((sun_now + 15.0 * elapsed) % 360.0)
        fixed_mao.append((sun_now + 30.0 * fixed_delta) % 360.0)
        sunrise_r.append((sun_now + 30.0 * sunrise_delta) % 360.0)

    return {
        "sunrise_apparent": sunrise_apparent,
        "sunrise_branch": sunrise_branch,
        "sunset_elapsed": sunset,
        "samples": len(times),
        "equal_speed": circular_stats(actual, equal_speed),
        "fixed_mao": circular_stats(actual, fixed_mao),
        "sunrise_r": circular_stats(actual, sunrise_r),
    }


def print_two_hour_matrix():
    latitudes = (0, 20, 35, 40, 55)
    seasons = (("春分", 0), ("夏至", 90), ("秋分", 180), ("冬至", 270))
    print("TROPICAL_ASCENDANT_AT_SUNRISE_PLUS_2H (degrees; residual vs Sun+30)")
    print("latitude | " + " | ".join(name for name, _ in seasons))

    for latitude in latitudes:
        cells = []
        for _, longitude in seasons:
            actual = ascendant_at(latitude, longitude, 2.0)
            residual = wrap180(actual - ((longitude + 30.0) % 360.0))
            cells.append(f"{actual:.3f} ({residual:+.3f})")
        print(f"{latitude:>3}N     | " + " | ".join(cells))


def print_sunrise_branch_table():
    latitudes = (0, 20, 35, 40, 55)
    seasons = (("春分", 0), ("夏至", 90), ("秋分", 180), ("冬至", 270))
    print("\nSUNRISE_LOCAL_APPARENT_TIME_AND_BRANCH")
    for latitude in latitudes:
        cells = []
        for name, longitude in seasons:
            _, apparent = sunrise_state(latitude, longitude)
            cells.append(f"{name}:{apparent:.2f}h/{BRANCHES[branch_index(apparent)]}")
        print(f"{latitude:>3}N: " + " | ".join(cells))


def print_full_day_table():
    latitudes = (0, 20, 35, 40, 55)
    seasons = (0, 90, 180, 270)
    print("\nFULL_DAY_MAE_AND_MAX_ABS_ERROR (15-minute grid; degrees)")
    print("lat | equal-speed MAE/max | fixed-Q=卯 MAE/max | sunrise-R MAE/max | samples")

    for latitude in latitudes:
        cases = [full_day_metrics(latitude, longitude) for longitude in seasons]
        total_samples = sum(case["samples"] for case in cases)
        aggregate = {}

        for model in ("equal_speed", "fixed_mao", "sunrise_r"):
            errors = []
            for longitude, case in zip(seasons, cases):
                sunset = case["sunset_elapsed"]
                sunrise_branch = case["sunrise_branch"]
                times = [i * STEP_HOURS for i in range(int(sunset / STEP_HOURS))]
                times.append(sunset)

                for elapsed in times:
                    sun_now = sun_state(latitude, longitude, elapsed)[0]
                    asc = ascendant_at(latitude, longitude, elapsed)
                    birth_branch, _ = branch_at(latitude, longitude, elapsed)

                    if model == "equal_speed":
                        prediction = (sun_now + 15.0 * elapsed) % 360.0
                    elif model == "fixed_mao":
                        delta = (birth_branch - Q_MAO) % 12
                        prediction = (sun_now + 30.0 * delta) % 360.0
                    else:
                        delta = (birth_branch - sunrise_branch) % 12
                        prediction = (sun_now + 30.0 * delta) % 360.0

                    errors.append(wrap180(asc - prediction))

            mae = sum(abs(value) for value in errors) / len(errors)
            max_abs = max(abs(value) for value in errors)
            aggregate[model] = (mae, max_abs)

        e = aggregate["equal_speed"]
        q = aggregate["fixed_mao"]
        r = aggregate["sunrise_r"]
        print(
            f"{latitude:>2}N | {e[0]:5.2f}/{e[1]:5.2f} | "
            f"{q[0]:5.2f}/{q[1]:5.2f} | {r[0]:5.2f}/{r[1]:5.2f} | {total_samples}"
        )


def run_controls():
    kaye = ascendant_at(36, 42, 7.0 + 17.0 / 60.0, 23.5)
    assert abs(kaye - 145.02161839246088) < 1e-8

    spring_35 = ascendant_at(35, 0, 2.0)
    spring_55 = ascendant_at(55, 0, 2.0)
    assert abs(spring_35 - 44.20331494209171) < 1e-8
    assert abs(spring_55 - 65.74742796909118) < 1e-8

    assert BRANCHES[branch_index(sunrise_state(20, 90)[1])] == "卯"
    assert BRANCHES[branch_index(sunrise_state(20, 270)[1])] == "卯"
    assert BRANCHES[branch_index(sunrise_state(35, 90)[1])] == "寅"
    assert BRANCHES[branch_index(sunrise_state(35, 270)[1])] == "辰"

    for latitude, longitude in ((0, 0), (35, 90), (55, 270)):
        assert abs(wrap180(ascendant_at(latitude, longitude, 0.0) - longitude)) < 1e-8

    print("CONTROLS: PASS")
    print(f"KAYE_J44_GEOMETRY_CONTROL: {kaye:.9f} deg")
    print(f"35N_EQUINOX_PLUS_2H: {spring_35:.9f} deg")
    print(f"55N_EQUINOX_PLUS_2H: {spring_55:.9f} deg")


def main():
    run_controls()
    print_two_hour_matrix()
    print_sunrise_branch_table()
    print_full_day_table()
    print("\nCOORDINATE_FRAME: tropical ecliptic of date; no ayanamsa; not Sidereal Lagna.")
    print("LIMITS: no refraction, fixed mean obliquity, mean solar longitude;")
    print("no historical chart is scored; no missing 4/5 sample is reconstructed.")
    print("This is an E1 geometric model comparison, not E3 historical chart evidence.")


if __name__ == "__main__":
    main()
