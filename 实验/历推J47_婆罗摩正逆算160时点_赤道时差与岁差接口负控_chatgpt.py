#!/usr/bin/env python3
"""J47: exact rational forward/inverse oblique-ascension algorithm.
Evidence: modern edited BSS III.18–23 Sanskrit e-text (not 628 manuscript);
Burgess's 1858 editorial Washington worked example, not ancient birth record;
17th century Balabhadra Hayanaratna citation of Bhaskara II Brahmatulya
(Brill 2020 Gansten pp147-149) 278/299/323 vinadis -> 1668/1794/1938 prana.
No Greek/Arabic or Indian ancient birth-chart blind sample is measured here.
"""
from fractions import Fraction as F
WASHINGT0N=[1092,1312,1733,2137,2278,2248]
RISE=WASHINGT0N+WASHINGT0N[::-1]
OLDER_EQ=[1670,1795,1935,1935,1795,1670]*2
LATER_EQ=[1668,1794,1938,1938,1794,1668]*2
EQUAL=[1800]*12
assert all(sum(r)==21600 for r in (RISE,OLDER_EQ,LATER_EQ,EQUAL))

def lagna_from_elapsed(sun,t,rs=RISE):
    """E1 reconstruction of sign-wise linear ascent, same full cycle 21600."""
    sun=F(sun)%360; t=F(t)%sum(rs)
    idx=int(sun//30)
    rem=(30-sun%30)*rs[idx]/30
    if t<rem: return (sun+30*t/rs[idx])%360
    t-=rem
    idx=(idx+1)%12
    while t>=rs[idx]:
        t-=rs[idx]; idx=(idx+1)%12
    return (30*idx+30*t/rs[idx])%360

def elapsed_from_lagna(sun,lagna,rs=RISE):
    """Counterpart III.21-23: time from the same solar/lagna longitudes."""
    s=F(sun)%360; dest=F(lagna)%360
    if dest<s: dest+=360
    curr=s; total=F(0)
    for _ in range(15):
        if curr>=dest: return total
        boundary=(int(curr//30)+1)*30
        dx=min(dest,boundary)-curr
        total+=dx*rs[int(curr//30)%12]/30
        curr+=dx
    raise AssertionError("full cycle did not terminate")

def main():
    # Exact reversibility is an INTERNAL identity, not independent historical proof.
    times=list(range(0,21600,137))+[6555,21599]
    for t in times:
        l=lagna_from_elapsed(42,t)
        assert elapsed_from_lagna(42,l)==t
    assert len(times)==160
    exact=lagna_from_elapsed(42,6555)
    assert exact==F(165147,1139)
    # Burgess 1858 intentionally rounds Sun-Taurus remaining 787.2 to 787.
    old_rounded=F(120)+F(30)*F(1898,2278)
    assert abs(float(old_rounded)-144.99561018437225)<1e-10
    assert abs(float((old_rounded-exact)*60)-0.15803336259877)<1e-9
    eq=lagna_from_elapsed(42,6555,OLDER_EQ)
    late=lagna_from_elapsed(42,6555,LATER_EQ)
    equal=lagna_from_elapsed(42,6555,EQUAL)
    assert abs(float(eq)-146.87465181058496)<1e-10
    assert abs(float(late)-146.79933110367892)<1e-10
    assert equal==F(605,4)  # 151.25
    solar_motion=F("0.985647")*F(437,1440) # conjectural mean daily Sun rate
    changed=lagna_from_elapsed(F(42)+solar_motion,6555)
    assert abs(float((changed-exact)*60)-10.33645730114135)<1e-9
    assert all(sum(v)==5400 for v in ([1670,1795,1935],[1668,1794,1938]))
    print("INTERNAL_REVERSIBILITY",len(times),"/",len(times),
          "NOT historical witnesses")
    print("BSS_III_DAY_FORWARD_NO_ROUND",float(exact),
          "REVERSE",elapsed_from_lagna(42,exact),"prana")
    print("BURGESS_INTERMEDIATE_ROUNDED",float(old_rounded),
          "rounding_arcmin",float((old_rounded-exact)*60))
    print("NEGATIVE_EQUAL_SIGNS",float(equal),
          "minus_local_degrees",float(equal-exact))
    print("NEGATIVE_EQUATOR_RISES",float(eq),
          "minus_local_degrees",float(eq-exact))
    print("17C_VS_OLDER_EQUATOR_SIGNS",[1668-1670,1794-1795,1938-1935],
          "difference_arcmin",float((eq-late)*60))
    print("SUN_TIMEBASE_HYPOTHETICAL_DELTA_sun_deg",float(solar_motion),
          "lagna_change_arcmin",float((changed-exact)*60))
    print("HISTORY: no E3 actual ancient natal chart; no E5 direct diffusion claim")
if __name__=="__main__":
    main()
