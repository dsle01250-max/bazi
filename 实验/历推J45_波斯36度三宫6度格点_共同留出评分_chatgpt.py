#!/usr/bin/env python3
"""J45 historical-source correction and 3-sign within-table interpolation audit.

Data: edited Persian historical table in van Dalen (2021), PAL Texts 2,
Table 46, pp.224-225, FH manuscripts; *not* a new manuscript scan.
Table 46 is cumulative oblique ascension (equatorial time angle), NOT zodiacal
longitude or one independent birth chart per row.

Kaye 1919 p165 explicitly states his tables 6-7 were taken from 13th century
Abu Ali al-Marrakushi; his 36N worked example is NOT an independently
attested pre-13th-century original Indian table. The 6deg underlying right
ascension & daylight-equation grid is documented by van Dalen pp.454-458.
The 10deg comparator resamples the same Persian table; it is NOT a real
Almagest numerical column.
"""
import math
import statistics

DATA = {
 "Taurus": (30, """19;21 20;03 20;45 21;27 22;09 22;51 23;33
 24;17 24;59 25;43 26;27 27;09 27;53 28;39 29;23 30;09
 30;55 31;39 32;25 33;13 34;01 34;48 35;35 36;23 37;11
 38;01 38;52 39;42 40;32 41;23 42;13"""),
 "Gemini": (60, """42;13 43;06 43;59 44;52 45;44 46;37 47;30
 48;26 49;22 50;18 51;13 52;09 53;05 54;03 55;02 56;00
 56;58 57;57 58;55 59;56 60;59 62;00 63;02 64;04 65;06
 66;10 67;14 68;18 69;22 70;26 71;30"""),
 "Leo": (120, """106;39 107;53 109;06 110;20 111;34 112;47 114;01
 115;15 116;29 117;44 118;57 120;11 121;25 122;39
 123;53 125;07 126;21 127;35 128;49 130;03 131;17
 132;31 133;45 134;59 136;13 137;27 138;41 139;55
 141;07 142;21 143;35"""),
}
EPS=math.radians(23+35/60)
PHI=math.radians(36)

def parse_sexagesimal(txt):
    vals=[]
    for v in txt.split():
        d,m=map(int,v.split(';'))
        assert 0<=m<60
        vals.append(d*60+m)
    assert len(vals)==31
    assert all(a<b for a,b in zip(vals,vals[1:]))
    return vals

def exact_rising_time_angle(lam_deg):
    lam=math.radians(lam_deg)
    ra=math.atan2(math.cos(EPS)*math.sin(lam),math.cos(lam))
    dec=math.asin(math.sin(EPS)*math.sin(lam))
    H=-math.acos(-math.tan(PHI)*math.tan(dec))
    return (math.degrees(ra+H)+90)%360

def grid_predictions(historical,step):
    assert 30%step==0
    pred=[]
    for d in range(31):
        j=(d//step)*step
        if j==30:
            pred.append(historical[d]); continue
        nxt=j+step
        pred.append(historical[j]+(historical[nxt]-historical[j])*(d-j)/step)
    return pred

def report():
    all_scores={5:[],6:[],10:[]}
    held_common=[d for d in range(1,30) if d%5!=0 and d%6!=0]
    assert len(held_common)==20
    for sign,(root,text) in DATA.items():
        hist=parse_sexagesimal(text)
        exact_err=[hist[i]-60*exact_rising_time_angle(root+i) for i in range(31)]
        print(sign,"R0",hist[0]/60,"R30",hist[30]/60,
              "geometric_MAE_arcmin",round(statistics.mean(map(abs,exact_err)),6))
        for grid in (5,6,10):
            model=grid_predictions(hist,grid)
            errs=[hist[d]-model[d] for d in held_common]
            all_scores[grid].extend(errs)
            mae=statistics.mean(map(abs,errs))
            print(" ",grid,"deg-grid","common-holdouts",len(errs),
                  "MAE_arcmin",round(mae,6),
                  "max_abs_arcmin",round(max(map(abs,errs)),6),
                  "within_one_arcmin",sum(abs(v)<=1+1e-9 for v in errs))
    expected={5:(0.7266666667,43),6:(0.2888888889,60),10:(2.3133333333,23)}
    for grid in (5,6,10):
        e=all_scores[grid]
        mae=statistics.mean(abs(v) for v in e)
        ok=sum(abs(v)<=1+1e-9 for v in e)
        assert len(e)==60 and abs(mae-expected[grid][0])<1e-8 and ok==expected[grid][1]
        print("POOLED",grid,"train_nodes_per_sign",31//grid+1,
              "N",len(e),"MAE",round(mae,6),
              "within_1_arcmin",ok)
    # Kaye's example arithmetic retains value, but his data attribution is Arabic.
    demo=120 + 30*(7*60+17-55-117-141)/148
    assert abs(demo-145.135135135)<1e-8
    print("KAYE_1919_demo_arabic_source",round(demo,9),
          "NOT independent ancient Indian historical tabular reading")
    print("EVIDENCE_LIMIT: one edited Persian table; manuscript images NOT independently read; no E3 ancient birth-date cross-sample; no E5 direct India-Greece-Iran lineage.")

if __name__=="__main__":
    report()
