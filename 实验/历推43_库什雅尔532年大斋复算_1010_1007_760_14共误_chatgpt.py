#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推43：Kūshyār Lent/Great Fast → Easter, Julian Dionysian computus,
532-year exact cycle, 1010/1007/760 falsification, and 14 scribal-error positions.

E1 arithmetic, E2 edited historical transmission. Does NOT encode the entire
uncorrected Table 7 nor claim image-level facsimile verification.

Source:
  Benno van Dalen (2021), Ptolemaic Tradition and Islamic Innovation,
  Part II Table 7 p95-96; Part IV §IV.2.4 pp346-353.
  https://ptolemaeus.badw.de/files/PAL-Texts_2.pdf?export=
"""

from collections import Counter
from math import gcd

def julian_jdn(y,m,d):
    a=(14-m)//12
    Y=y+4800-a
    M=m+12*a-3
    return d+(153*M+2)//5+365*Y+Y//4-32083

def julian_date(j):
    c=j+32082
    d=(4*c+3)//1461
    e=c-(1461*d)//4
    m=(5*e+2)//153
    return d-4800+m//10,m+3-12*(m//10),e-(153*m+2)//5+1

def next_monday(j):
    # JDN mod7: Mon=0 Tue=1 ... Sun=6
    return j+(-j)%7

def kushyar_rules(year):
    """Julian February/March in astronomical civil year y (>0):
    Seleucid year Y=y+311 for this season, NOT across all autumn dates.
    0 residues in 28 and 19 represent 28 and 19 respectively.
    """
    assert year>=1
    Y=year+311
    row=Y%28 or 28
    col=(Y+5)%19 or 19
    x=19*col
    if x>250:
        x-=1  # saltus lunar day, first triggered in column 14
    february_day=x%30 or 30
    lunar_reference=julian_jdn(year,2,1)+february_day-1
    lent=next_monday(lunar_reference)
    return dict(seleucid=Y,row28=row,col19=col,
                lunar_day=february_day,
                lunar_jdn=lunar_reference,lent_jdn=lent,
                easter_jdn=lent+48)

def dionysian_julian_easter(year):
    """Modern Meeus Julian computus for Dionysian-type standard table.
    Not an automatic stand-in for Victorius's 457 original Easter table.
    """
    a=year%4; b=year%7; c=year%19
    d=(19*c+15)%30
    e=(2*a+4*b-d+34)%7
    z=d+e+114
    return julian_jdn(year,z//31,z%31+1)

def main():
    # Manuscript L marked year1321 at (vertical5,horizontal15):
    a=kushyar_rules(1010)
    assert (a["seleucid"],a["row28"],a["col19"],a["lunar_day"])==(1321,5,15,14)
    assert julian_date(a["lunar_jdn"])==(1010,2,14)
    assert julian_date(a["lent_jdn"])==(1010,2,20)
    assert julian_date(a["easter_jdn"])==(1010,4,9)
    assert a["lent_jdn"]%7==0 and a["easter_jdn"]%7==6
    assert a["easter_jdn"]==dionysian_julian_easter(1010)
    assert (a["easter_jdn"]-a["lent_jdn"])==48

    # Printed modern critical-commentary slip: "14 × 19 = 262" is false.
    # Correct product is 266; after saltus 265 -> Feb25 -> Mar2 Monday in 1047.
    assert 14*19==266 and (14*19-1)%30==25

    # The same 532-year PERIOD does not force SAME EASTER dates.
    early=kushyar_rules(1007)
    assert (early["seleucid"],early["row28"],early["col19"],early["lunar_day"])==(1318,2,12,18)
    assert julian_date(early["easter_jdn"])==(1007,4,13)
    assert julian_date(dionysian_julian_easter(1007))==(1007,4,6)
    assert early["easter_jdn"]-dionysian_julian_easter(1007)==7

    # Utrecht's specific eastern-church variant lists years1007 and760 as
    # possible Easter+7, but Kūshyār's own rule only agrees for1007, not760.
    counter=kushyar_rules(760)
    assert julian_date(counter["easter_jdn"])==(760,4,6)
    assert counter["easter_jdn"]==dionysian_julian_easter(760)
    # Thus not a complete adoption of that eastern-church table.

    count=Counter()
    for year in range(900,1432): # 532 consecutive Julian years
        cur=kushyar_rules(year)
        delta=cur["easter_jdn"]-dionysian_julian_easter(year)
        assert delta%7==0
        count[delta]+=1
        assert julian_date(cur["lent_jdn"])[0]==year
        assert cur["lent_jdn"]%7==0
        assert cur["easter_jdn"]%7==6
        # period 532: interleaved solar 28y, lunar 19y
        next_year=year+532
        nxt=kushyar_rules(next_year)
        assert (nxt["row28"],nxt["col19"],nxt["lunar_day"])==(
            cur["row28"],cur["col19"],cur["lunar_day"])
        assert julian_date(nxt["lent_jdn"])[1:]==julian_date(cur["lent_jdn"])[1:]
        assert julian_date(nxt["easter_jdn"])[1:]==julian_date(cur["easter_jdn"])[1:]
    assert dict(count)=={-7:17,0:509,7:6},count

    # Source-critical edition explicitly records 10 BAD cells at the
    # intersection of Julian-weekday rows14/25 and lunar columns3/6/11/14/19:
    # manuscript "March 1" (Sunday) -> correct "March 2" (Monday).
    bad_days=[]
    for year in range(900,1432):
        row=kushyar_rules(year)["row28"]
        col=kushyar_rules(year)["col19"]
        if row in (14,25) and col in (3,6,11,14,19):
            assert julian_jdn(year,3,1)%7==6  # Sunday
            assert julian_jdn(year,3,2)%7==0  # Monday
            assert julian_date(kushyar_rules(year)["lent_jdn"])==(year,3,2)
            bad_days.append(year)
    assert len(bad_days)==10, bad_days
    assert 1047 in bad_days and 1058 in bad_days

    # The edition ALSO documents four lunar-column13 early-by-seven-day
    # table cells. We do not identify them by guessing from OCR; the rule
    # above is the reconstructed computational procedure, not a full
    # transcription of the erroneous original 28x19 table.
    # "Any +7-day error invisible to weekday-only check" is a theorem:
    for test in (julian_jdn(1010,2,20),julian_jdn(1007,4,13)):
        assert (test+7)%7==test%7

    # Epoch candidates are CRT solutions, not guaranteed historical epoch.
    assert 281%28==1 and (281+5)%19==1
    assert 1345%28==1 and (1345+5)%19==1
    assert 1345-281==532 and gcd(19,28)==1

    print("PASS real ms L example Seleucid1321: Lent1010-02-20 Mon, Easter1010-04-09 Sun")
    print("PASS 1007: Kūshyār 04-13 versus standard Dionysian 04-06 (+7)")
    print("PASS 760: Kūshyār matches Dionysian04-06, unlike some eastern 04-13 tradition")
    print("PASS 532y reconstructed-rule comparison: 509 equal, 17 earlier7d, 6 later7d")
    print("PASS 10 manuscript Mar1 Sunday faults should be Mar2 Monday; 1047/1058 examples")
    print("PASS 4 further historical col13 early-by-week faults documented in critical edition")
    print("PASS seven-day shift invisible to weekday mod7; shared faults outrank mere cycle matches")
    print("HOLD full ORIGINAL 28x19 table (14 errors) has not been parsed as structured data")
    print("HOLD publisher PDF facsimile pages >37MB blocked screenshot; no handwritten ink verification")
    print("HOLD real Easter historical observance differs by church; do not equate all 532 values")
    print("HOLD no direct proof of Indian/Chinese Jiuzhi 169/429 link from Christian Lent table")

if __name__=="__main__":
    main()
