#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P110: Huangchi coordinate redundancy and provisional γ² Sgr epoch holdout.

Historical A transcription: 《日下舊聞考》卷001 and Harvard v37 PDF machine
visual summary agree (1684 黄经11宫26°50′ 黄纬-6°56′, 赤经11宫26°21′,
赤纬-30°23′); NLC13 PDF MACHINE red reading B 11宫25°59′,-29°57′
may be a bad column/number extraction, NOT a proven alternative edition.
Modern fixed star: HK Space Museum name mapping 箕宿一→γ Sgr;
Heavens-Above Hipparcos HIP 88635 at epoch J1991.25 in J2000 frame.
IAU1976 precession is a simplified, approximate independent sanity check,
NOT confirmation of the original page glyphs or of a historical natal method.
"""
import json
import math
import unittest

OBLIQUITY = 23 + 29 / 60 + 30 / 3600  # 《御製曆象考成》23°29′30″
ORIGIN = 270.0  # 星紀/冬至零點相對現代春分零點，條件參照
A_ECL = (11 * 30 + 26 + 50 / 60, -(6 + 56 / 60))
A_EQ = (11 * 30 + 26 + 21 / 60, -(30 + 23 / 60))
B_EQ_MACHINE = (11 * 30 + 25 + 59 / 60, -(29 + 57 / 60))
MODEL_ECL = (11 * 30 + 26 + 30 / 60, -(6 + 30 / 60))
HIP_J2000_RA = 15 * (18 + 5 / 60 + 48.52457 / 3600)
HIP_J2000_DEC = -(30 + 25 / 60 + 25.1406 / 3600)
HIP_REF_EPOCH = 1991.25
HIP_PM_RA_STAR = -53.92  # milliarcsecond/year, mu_alpha * cos(delta)
HIP_PM_DEC = -180.9     # milliarcsecond/year
TARGET_YEAR = 1684.0


def rad(v): return math.radians(v)
def deg(v): return math.degrees(v)
def wrap(v): return v % 360


def ecliptic_to_equatorial(lon, lat, eps=OBLIQUITY):
    """Convert ecliptic to equatorial degrees, winter-solstice zero for both."""
    la, be, ep = rad(lon + ORIGIN), rad(lat), rad(eps)
    x = math.cos(be) * math.cos(la)
    y = math.cos(be) * math.sin(la) * math.cos(ep) - math.sin(be) * math.sin(ep)
    z = math.cos(be) * math.sin(la) * math.sin(ep) + math.sin(be) * math.cos(ep)
    return wrap(deg(math.atan2(y, x)) - ORIGIN), deg(math.asin(z))


def equatorial_to_ecliptic(ra, dec, eps=OBLIQUITY):
    a, d, ep = rad(ra + ORIGIN), rad(dec), rad(eps)
    x = math.cos(d) * math.cos(a)
    y = math.cos(d) * math.sin(a) * math.cos(ep) + math.sin(d) * math.sin(ep)
    z = -math.cos(d) * math.sin(a) * math.sin(ep) + math.sin(d) * math.cos(ep)
    return wrap(deg(math.atan2(y, x)) - ORIGIN), deg(math.asin(z))


def sphere_distance_arcmin(ra1, dec1, ra2, dec2):
    a1, d1, a2, d2 = map(rad, (ra1, dec1, ra2, dec2))
    h = math.sin((d2 - d1) / 2) ** 2 + math.cos(d1) * math.cos(d2) * math.sin((a2 - a1) / 2) ** 2
    return 60 * deg(2 * math.asin(math.sqrt(min(1.0, max(0, h)))))


def precess_iau1976_from_j2000(ra, dec, year):
    """Lieske IAU1976 J2000 equatorial mean position -> mean equator of date."""
    t = (year - 2000.0) / 100.0
    zeta = rad((2306.2181 * t + 0.30188 * t*t + 0.017998 * t**3) / 3600)
    z = rad((2306.2181 * t + 1.09468 * t*t + 0.018203 * t**3) / 3600)
    theta = rad((2004.3109 * t - 0.42665 * t*t - 0.041833 * t**3) / 3600)
    a, d = rad(ra), rad(dec)
    q = math.cos(d) * math.sin(a + zeta)
    r = math.cos(theta) * math.cos(d) * math.cos(a + zeta) - math.sin(theta) * math.sin(d)
    s = math.sin(theta) * math.cos(d) * math.cos(a + zeta) + math.cos(theta) * math.sin(d)
    return wrap(deg(math.atan2(q, r) + z)), deg(math.asin(s))


def hip_position_at(year=TARGET_YEAR):
    """Linear proper motion in J2000 frame + precession (not a full modern ephemeris)."""
    dt = year - HIP_REF_EPOCH
    ra = HIP_J2000_RA + (HIP_PM_RA_STAR * dt / 3_600_000) / math.cos(rad(HIP_J2000_DEC))
    dec = HIP_J2000_DEC + HIP_PM_DEC * dt / 3_600_000
    return precess_iau1976_from_j2000(ra, dec, year)


def full_results():
    aeq = ecliptic_to_equatorial(*A_ECL)
    becl = equatorial_to_ecliptic(*B_EQ_MACHINE)
    modern_ra, modern_dec = hip_position_at()
    sep_a = sphere_distance_arcmin(modern_ra, modern_dec, wrap(ORIGIN + A_EQ[0]), A_EQ[1])
    sep_b = sphere_distance_arcmin(modern_ra, modern_dec, wrap(ORIGIN + B_EQ_MACHINE[0]), B_EQ_MACHINE[1])
    return {
      'A_yellow_to_red': {'RA_house_minutes': aeq[0], 'dec_degrees': aeq[1]},
      'B_machine_red_to_yellow': {'longitude_house_minutes': becl[0], 'latitude_degrees': becl[1]},
      'modern_1684': {'RA_absolute_degrees': modern_ra, 'dec_degrees': modern_dec},
      'modern_separation_arcmin': {'A':sep_a, 'B_machine':sep_b},
      'historical_evidence_gate': {
       'Harvard_1684':'PAGE_MACHINE_DESCRIPTION_SAME_A_COORDINATES_NOT_ORIGINAL_GLYPH_COLLATION',
       'NLC_1684_red':'CONFLICTING_MACHINE_READING_B_NOT_PROVEN_HISTORICAL_VARIANT',
       'WUL_1672':'ELECTRONIC_TRANSCRIPTION_UNVERIFIED_FACSIMILE',
       'HIP_crossmatch':'MODERN_NAME_CORRESPONDENCE_CONDITIONAL_ON_HISTORICAL_STAR_ID',
       'independent_astronomy':'ONE_STAR_APPROXIMATE_MODEL_HOLDOUT_NOT_FULL_E3',
       'ancient_natal_degree':'OPEN', 'remote_CI':'NOT_RUN'}
    }


class P110Tests(unittest.TestCase):
    def test_book_obliquity(self): self.assertAlmostEqual(OBLIQUITY,23.4916666667,7)
    def test_historical_A_red_ra(self): self.assertLess(abs(ecliptic_to_equatorial(*A_ECL)[0] - A_EQ[0])*60, .5)
    def test_historical_A_red_dec(self): self.assertLess(abs(ecliptic_to_equatorial(*A_ECL)[1] - A_EQ[1])*60, .5)
    def test_B_machine_red_lam(self): self.assertLess(abs(equatorial_to_ecliptic(*B_EQ_MACHINE)[0] - MODEL_ECL[0])*60, .5)
    def test_B_machine_red_beta(self): self.assertLess(abs(equatorial_to_ecliptic(*B_EQ_MACHINE)[1] - MODEL_ECL[1])*60, .5)
    def test_A_roundtrip_longitude(self): self.assertAlmostEqual(equatorial_to_ecliptic(*ecliptic_to_equatorial(*A_ECL))[0],A_ECL[0],8)
    def test_A_roundtrip_latitude(self): self.assertAlmostEqual(equatorial_to_ecliptic(*ecliptic_to_equatorial(*A_ECL))[1],A_ECL[1],8)
    def test_B_roundtrip_ra(self): self.assertAlmostEqual(ecliptic_to_equatorial(*equatorial_to_ecliptic(*B_EQ_MACHINE))[0],B_EQ_MACHINE[0],8)
    def test_B_roundtrip_dec(self): self.assertAlmostEqual(ecliptic_to_equatorial(*equatorial_to_ecliptic(*B_EQ_MACHINE))[1],B_EQ_MACHINE[1],8)
    def test_zero_dec_ecliptic_invariant_at_equinox(self): self.assertAlmostEqual(ecliptic_to_equatorial(90,0)[1],0,8)
    def test_model_lambda_twenty_minutes(self):self.assertAlmostEqual((A_ECL[0]-MODEL_ECL[0])*60,20,8)
    def test_model_beta_twenty_six_minutes(self):self.assertAlmostEqual((MODEL_ECL[1]-A_ECL[1])*60,26,8)
    def test_hip_j2000_ra(self): self.assertAlmostEqual(HIP_J2000_RA,271.4521857083,7)
    def test_hip_j2000_dec(self): self.assertAlmostEqual(HIP_J2000_DEC,-30.42365016667,7)
    def test_hip_1684_ra(self): self.assertAlmostEqual(hip_position_at()[0],266.380143783,6)
    def test_hip_1684_dec(self): self.assertAlmostEqual(hip_position_at()[1],-30.374961106,6)
    def test_1684_A_error(self):self.assertAlmostEqual(full_results()['modern_separation_arcmin']['A'],1.639167603,4)
    def test_1684_B_error(self):self.assertAlmostEqual(full_results()['modern_separation_arcmin']['B_machine'],32.769960237,4)
    def test_modern_A_under_two_arcmin(self):self.assertLess(full_results()['modern_separation_arcmin']['A'],2)
    def test_modern_B_above_thirty_arcmin(self):self.assertGreater(full_results()['modern_separation_arcmin']['B_machine'],30)
    def test_separation_ratio(self):self.assertGreater(full_results()['modern_separation_arcmin']['B_machine']/full_results()['modern_separation_arcmin']['A'],15)
    def test_J2000_identity_precession(self):
        r=precess_iau1976_from_j2000(120,-30,2000)
        self.assertAlmostEqual(r[0],120,8)
        self.assertAlmostEqual(r[1],-30,8)
    def test_zero_distance(self):self.assertAlmostEqual(sphere_distance_arcmin(120,-30,120,-30),0)
    def test_order_symmetry(self):self.assertAlmostEqual(sphere_distance_arcmin(100,-30,101,-28),sphere_distance_arcmin(101,-28,100,-30),8)
    def test_reference_uncertainty(self):self.assertLess(sphere_distance_arcmin(*hip_position_at(1683),*hip_position_at(1684)),1)
    def test_no_claim_historical_B(self):self.assertIn('NOT_PROVEN',full_results()['historical_evidence_gate']['NLC_1684_red'])
    def test_no_claim_natal(self):self.assertEqual(full_results()['historical_evidence_gate']['ancient_natal_degree'],'OPEN')
    def test_no_claim_full_E3(self):self.assertIn('NOT_FULL_E3',full_results()['historical_evidence_gate']['independent_astronomy'])
    def test_not_remote_ci(self):self.assertEqual(full_results()['historical_evidence_gate']['remote_CI'],'NOT_RUN')

if __name__=='__main__':
    import sys
    if '--test' in sys.argv:
        unittest.main(argv=[sys.argv[0]],verbosity=1)
    else:
        print(json.dumps(full_results(),ensure_ascii=False,indent=2))
