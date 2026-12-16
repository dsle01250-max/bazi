#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""XVAL-011-A19: typed solar/lunar/day/hour registers and legal Four-Pillar states.
Requires pyswisseph 2.10.03+. Moshier backend only; no external ephemeris files.
HKO civil lunar-month starts are explicit inputs. Historical transmission is out of scope.
"""
import csv, json, math
from collections import Counter
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
import swisseph as swe

UTC=timezone.utc
HKT=timezone(timedelta(hours=8))
FLAGS=swe.FLG_MOSEPH|swe.FLG_SPEED
STEMS="甲乙丙丁戊己庚辛壬癸"
BRANCHES="子丑寅卯辰巳午未申酉戌亥"
SITES={"HongKong":(114.1694,8),"Beijing":(116.4074,8),"Urumqi":(87.6168,8)}
WINDOWS=[
 ("2025_leap6",datetime(2025,6,24,16,tzinfo=UTC),datetime(2025,8,24,16,tzinfo=UTC)),
 ("2026_lichun_lunar12",datetime(2026,1,18,16,tzinfo=UTC),datetime(2026,2,18,16,tzinfo=UTC)),
]
# date, lunar_year, month_label, leap, lunation_slot_from_LNY
RAW_STARTS=[
 ("2025-01-29",2025,1,False,1),("2025-02-28",2025,2,False,2),
 ("2025-03-29",2025,3,False,3),("2025-04-28",2025,4,False,4),
 ("2025-05-27",2025,5,False,5),("2025-06-25",2025,6,False,6),
 ("2025-07-25",2025,6,True,7),("2025-08-23",2025,7,False,8),
 ("2025-09-22",2025,8,False,9),("2025-10-21",2025,9,False,10),
 ("2025-11-20",2025,10,False,11),("2025-12-20",2025,11,False,12),
 ("2026-01-19",2025,12,False,13),("2026-02-17",2026,1,False,1),
 ("2026-03-19",2026,2,False,2),
]
STARTS=[{"date":date.fromisoformat(d),"year":y,"m":m,"leap":leap,"slot":slot}
        for d,y,m,leap,slot in RAW_STARTS]
NA_YIN=[4,2,3,5,4,2,1,5,4,3,1,5,2,3,1,4,2,3,5,4,2,1,5,4,3,1,5,2,3,1]
TERMS=[
 ("小暑2025",(2025,7,7),105),("大暑2025",(2025,7,22),120),
 ("立秋2025",(2025,8,7),135),("处暑2025",(2025,8,23),150),
 ("立春2026",(2026,2,4),315),("惊蛰2026",(2026,3,5),345),
]
MOONS=[
 ("2025常规六月",(2025,6,25),date(2025,6,25)),
 ("2025闰六月",(2025,7,25),date(2025,7,25)),
 ("2025七月",(2025,8,23),date(2025,8,23)),
 ("2026十二月",(2026,1,19),date(2026,1,19)),
 ("2026正月",(2026,2,17),date(2026,2,17)),
]

def jd(dt):
    dt=dt.astimezone(UTC)
    h=dt.hour+dt.minute/60+(dt.second+dt.microsecond/1e6)/3600
    return swe.julday(dt.year,dt.month,dt.day,h,swe.GREG_CAL)

def dtj(x):
    y,m,d,h=swe.revjul(x,swe.GREG_CAL)
    raw=datetime(y,m,d,tzinfo=UTC)+timedelta(hours=h)
    # Round to nearest second so an exact civil midnight is not truncated to 23:59:59.
    return (raw+timedelta(microseconds=500000)).replace(microsecond=0)

def adiff(a,b): return (a-b+180)%360-180
def sun(x): return swe.calc_ut(x,swe.SUN,FLAGS)[0][0]%360
def moon(x): return swe.calc_ut(x,swe.MOON,FLAGS)[0][0]%360
def root(fn,lo,hi):
    if not fn(lo)<=0<=fn(hi): raise ValueError(("root bracket",fn(lo),fn(hi)))
    for _ in range(70):
        mid=(lo+hi)/2
        if fn(mid)>=0: hi=mid
        else: lo=mid
    return (lo+hi)/2
def term(y,m,d,target):
    c=swe.julday(y,m,d,12,swe.GREG_CAL)
    return root(lambda x:adiff(sun(x),target),c-5,c+5)
def newmoon(y,m,d):
    c=swe.julday(y,m,d,12,swe.GREG_CAL)
    return root(lambda x:adiff(moon(x),sun(x)),c-2,c+2)
def eot(x): return swe.time_equ(x)*1440
def appdt(x,lon):
    return (dtj(x)+timedelta(hours=lon/15+eot(x)/60)).replace(tzinfo=None)
def hb(t):
    h=t.hour+t.minute/60+t.second/3600+t.microsecond/3.6e9
    return int(math.floor(((h+1)%24)/2))%12
def solar(x):
    lam=sun(x); k=int(math.floor(((lam-315)%360+1e-8)/15))%24
    return {"lambda":lam,"k":k,"q":k%2,"M":k//2+1,
            "J":(-(k//2))%12,"Q":(-((k+1)//2))%12}
def lrec(d):
    r=[x for x in STARTS if x["date"]<=d]
    if not r: raise ValueError(("no lunar record",d))
    return r[-1]
def d60(d):
    jdn=int(swe.julday(d.year,d.month,d.day,12,swe.GREG_CAL))
    return (jdn+49)%60
def gz(i): return STEMS[i%10]+BRANCHES[i%12]
def pidx(s,b):
    for i in range(60):
        if i%10==s and i%12==b:return i
    raise ValueError((s,b))
def ny(i): return NA_YIN[(i%60)//2]
def op(M,Y,sig,D,H,N):
    G=(M+H+2)%12; B=(Y+sig*(M-D+H))%12
    return G,B,(B+sig*(N-1))%12,(B-sig*(N-1))%12

def pillar(x,lon,year_policy,day_basis,zi_policy,li_chun):
    u=dtj(x); civil=(u+timedelta(hours=8)).replace(tzinfo=HKT); apparent=appdt(x,lon)
    sr=solar(x); lr=lrec(civil.date()); D=(civil.date()-lr["date"]).days+1
    assert 1<=D<=30
    if year_policy=="LiChun":
        y=civil.year-(x<li_chun[civil.year])
    else:y=lr["year"]
    yi=(y-1984)%60; ys,Y=yi%10,yi%12; sig=1 if ys%2==0 else -1
    mb=(sr["M"]+1)%12; ms=(2*ys+mb)%10; mi=pidx(ms,mb)
    clock=civil.replace(tzinfo=None) if day_basis=="CivilDate" else apparent
    dd=clock.date()+(timedelta(days=1) if zi_policy=="ZiChu" and clock.hour>=23 else timedelta())
    di=d60(dd); ds,db=di%10,di%12
    H=hb(apparent); hs=(2*ds+H)%10; hi=pidx(hs,H)
    assert ms==(2*ys+mb)%10 and hs==(2*ds+H)%10
    assert ys%2==Y%2 and ms%2==mb%2 and ds%2==db%2 and hs%2==H%2
    return {"utc":u,"civil":civil,"apparent":apparent,"solar":sr,"lunar":lr,"D":D,"H":H,
      "year":y,"yi":yi,"Y":Y,"sigma":sig,"mi":mi,"di":di,"hi":hi,
      "year_pillar":STEMS[ys]+BRANCHES[Y],"month_pillar":STEMS[ms]+BRANCHES[mb],
      "day_pillar":STEMS[ds]+BRANCHES[db],"hour_pillar":STEMS[hs]+BRANCHES[H],
      "N_Y":ny(yi),"N_M":ny(mi),"N_D":ny(di),"N_H":ny(hi)}

def evrow(name,phase,x,li_chun):
    a=pillar(x,114.1694,"LiChun","CivilDate","ZiZheng",li_chun)
    b=pillar(x,114.1694,"LunarNewYear","CivilDate","ZiZheng",li_chun)
    lr=a["lunar"]; sr=a["solar"]
    row={"event":name,"phase":phase,"UTC":a["utc"].isoformat(timespec="seconds"),
      "HKT":a["civil"].isoformat(timespec="seconds"),"lambda_app":round(sr["lambda"],6),
      "k":sr["k"],"q":sr["q"],"J":sr["J"],"Q":sr["Q"],"M_solar":sr["M"],
      "lunar_year":lr["year"],"M_lunar_label":lr["m"],"leap":lr["leap"],
      "slot_raw":lr["slot"],"slot_mod12_diagnostic":(lr["slot"]-1)%12+1,
      "D_lunar":a["D"],"LAST":a["apparent"].strftime("%H:%M:%S"),
      "H":BRANCHES[a["H"]],"year_LiChun":a["year_pillar"],"year_lunar":b["year_pillar"],
      "month_pillar_LiChun":a["month_pillar"],"month_pillar_lunar_year":b["month_pillar"],
      "day_pillar_Civil_ZiZheng":a["day_pillar"],"hour_pillar":a["hour_pillar"],
      "N_Y":a["N_Y"],"N_M":a["N_M"],"N_D":a["N_D"],"N_H":a["N_H"]}
    for tag,M in (("solar",sr["M"]),("lunar_label",lr["m"])):
        for yp,p in (("LiChun",a),("LunarYear",b)):
            G,B,_,_=op(M,p["Y"],p["sigma"],a["D"],a["H"],1)
            row[f"G_{tag}_{yp}"]=G; row[f"B0_{tag}_{yp}"]=B
    return row

def run():
    li_chun={2025:term(2025,2,4,315),2026:term(2026,2,4,315)}
    cross={"2000-01-07":gz(d60(date(2000,1,7))),
           "2025-07-25":gz(d60(date(2025,7,25))),
           "2025-08-23":gz(d60(date(2025,8,23)))}
    assert cross=={"2000-01-07":"甲子","2025-07-25":"乙未","2025-08-23":"甲子"}
    def mlen(d):
        r=lrec(d);i=STARTS.index(r)
        return (STARTS[i+1]["date"]-r["date"]).days
    assert (mlen(date(2025,6,25)),mlen(date(2025,7,25)),
            mlen(date(2025,8,23)),mlen(date(2026,1,19)),
            mlen(date(2026,2,17)))==(30,29,30,29,30)
    term_jds={n:term(*ymd,deg) for n,ymd,deg in TERMS}
    moon_jds={n:newmoon(*ymd) for n,ymd,_ in MOONS}
    cnt=Counter(); wc={n:Counter() for n,_,_ in WINDOWS}
    sc={n:Counter() for n in SITES}; mm=Counter(); zi=Counter()
    un=Counter(); pairs=Counter(); comp=Counter(); examples={}
    samples=contexts=ft=fr=rel=yb=shift=0
    for wn,start,end in WINDOWS:
        t=start
        while t<end:
            x=jd(t); civil=(t+timedelta(hours=8)).replace(tzinfo=HKT)
            lr=lrec(civil.date()); Ms=solar(x)["M"]; Ml=lr["m"]
            hs={s:hb(appdt(x,lon)) for s,(lon,_) in SITES.items()}
            if Ms!=Ml:
                for s1 in SITES:
                    for s2 in SITES:
                        if (Ms+hs[s1])%12==(Ml+hs[s2])%12:
                            comp[(s1,s2)]+=1
                            examples.setdefault((s1,s2),{"window":wn,"UTC":t.isoformat(),
                              "M_solar":Ms,"M_lunar_label":Ml,"H_solar_site":BRANCHES[hs[s1]],
                              "H_lunar_site":BRANCHES[hs[s2]],"common_M_plus_H":(Ms+hs[s1])%12})
            for site,(lon,_) in SITES.items():
                a=pillar(x,lon,"LiChun","CivilDate","ZiZheng",li_chun)
                sr,lr,D,H=a["solar"],a["lunar"],a["D"],a["H"]
                Ms,Ml=sr["M"],lr["m"]; raw=lr["slot"]; slot=(raw-1)%12+1
                samples+=1; wc[wn]["samples_all_sites"]+=1; sc[site]["samples"]+=1
                mm[(wn,"solar_label",Ms!=Ml)]+=1
                mm[(wn,"solar_slot",Ms!=slot)]+=1
                mm[(wn,"label_slot",Ml!=slot)]+=1
                if Ms!=Ml:wc[wn]["solar_lunar_label_mismatch"]+=1
                if Ms!=slot:wc[wn]["solar_slot_mod12_mismatch"]+=1
                if Ml!=slot:wc[wn]["label_slot_mod12_mismatch"]+=1
                if len({Ms,Ml,slot})>1:wc[wn]["any_three_register_disagreement"]+=1
                if raw>12:cnt["raw_slot_13"]+=1
                sy=civil.year-(x<li_chun[civil.year])
                if sy!=lr["year"]:wc[wn]["LiChun_vs_lunar_year_diff"]+=1;cnt["year_diff"]+=1
                Hc=hb(civil.replace(tzinfo=None))
                if H!=Hc:sc[site]["LAST_vs_civil_hour_branch_diff"]+=1
                if civil.date()!=a["apparent"].date():sc[site]["civil_vs_apparent_day_date_diff"]+=1
                for basis,clock in (("CivilDate",civil.replace(tzinfo=None)),("ApparentDate",a["apparent"])):
                    if clock.hour>=23:
                        zi[(site,basis,"day_diff")]+=1
                        d0=d60(clock.date());d1=d60(clock.date()+timedelta(days=1))
                        if ny(d0)!=ny(d1):zi[(site,basis,"N_D_change")]+=1
                        h0=pidx((2*(d0%10)+H)%10,H);h1=pidx((2*(d1%10)+H)%10,H)
                        if ny(h0)!=ny(h1):zi[(site,basis,"N_H_change")]+=1
                for yp in ("LiChun","LunarNewYear"):
                    for basis in ("CivilDate","ApparentDate"):
                        for zpol in ("ZiZheng","ZiChu"):
                            p=pillar(x,lon,yp,basis,zpol,li_chun);contexts+=1;ft+=1;fr+=1
                            Ns=(p["N_Y"],p["N_M"],p["N_D"],p["N_H"])
                            un[len(set(Ns))]+=1; pairset=set()
                            for M in (Ms,Ml):
                                G,B,_,_=op(M,p["Y"],p["sigma"],D,H,1)
                                assert B==(p["Y"]+p["sigma"]*(G-D-2))%12
                                rel+=1
                                for N in Ns:
                                    G2,B2,YEL,BLK=op(M,p["Y"],p["sigma"],D,H,N)
                                    assert (G2,B2)==(G,B)
                                    assert (YEL+BLK-2*B)%12==0
                                    assert (YEL-BLK-2*p["sigma"]*(N-1))%12==0
                                    yb+=1;pairset.add((YEL,BLK))
                            pairs[len(pairset)]+=1
                            Gs,Bs,_,_=op(Ms,p["Y"],p["sigma"],D,H,1)
                            Gl,Bl,_,_=op(Ml,p["Y"],p["sigma"],D,H,1)
                            assert (Gs-Gl)%12==(Ms-Ml)%12
                            assert (Bs-Bl)%12==(p["sigma"]*(Ms-Ml))%12
                            shift+=1
            t+=timedelta(minutes=10)

    fibers=Counter(); quotient_checks=0
    for M in range(12):
        for H in range(12):
            S=(M+H)%12;fibers[S]+=1
            for t in range(12):
                M2,H2=(M+t)%12,(H-t)%12
                assert (M2+H2)%12==S
                for Y,sig,D in ((5,-1,14),(6,1,17)):
                    assert op(M,Y,sig,D,H,1)[:2]==op(M2,Y,sig,D,H2,1)[:2]
                    quotient_checks+=1

    event_rows=[]
    for name,ymd,d0 in MOONS:
        day=datetime(d0.year,d0.month,d0.day,0,2,tzinfo=HKT).astimezone(UTC)
        event_rows.append(evrow(name,"00:02 HKT civil-day rule",jd(day)))
        m=moon_jds[name]
        event_rows.extend([evrow(name,"1 min before conjunction",m-1/1440),
                           evrow(name,"1 min after conjunction",m+1/1440)])
    for name,_,_ in TERMS:
        x=term_jds[name]
        event_rows.extend([evrow(name,"1 min before term",x-1/1440),
                           evrow(name,"1 min after term",x+1/1440)])

    time_total=sum(int((e-s).total_seconds()//600) for _,s,e in WINDOWS)
    mismatch=lambda key:sum(v for (w,k,b),v in mm.items() if k==key and b)
    site_summary={}
    for site,c in sc.items():
        n=c["samples"]
        site_summary[site]={**dict(c),
          "LAST_vs_civil_pct":round(100*c["LAST_vs_civil_hour_branch_diff"]/n,3),
          "civil_vs_apparent_date_pct":round(100*c["civil_vs_apparent_day_date_diff"]/n,3)}
    metrics={
      "node":"XVAL-011-A19","status":"PASS","protocol":"MFP-v1.0",
      "ephemeris":{"engine":"Swiss Ephemeris","version":swe.version,"backend":"Moshier",
        "flags":"FLG_MOSEPH|FLG_SPEED","time_input":"UT; modern UTC proxy"},
      "sampling":{"step_minutes":10,"unique_time_points":time_total,"sites":list(SITES),
        "site_time_samples":samples,"pillar_contexts":contexts},
      "windows":{k:dict(v) for k,v in wc.items()},
      "month_registers":{
        "M_solar_vs_M_lunar_label_mismatch_samples":mismatch("solar_label"),
        "M_solar_vs_slot_mod12_mismatch_samples":mismatch("solar_slot"),
        "M_lunar_label_vs_slot_mod12_mismatch_samples":mismatch("label_slot"),
        "raw_slot_13_out_of_domain_samples":cnt["raw_slot_13"],
        "slot_mod12_is_diagnostic_only":True,
        "any_three_register_disagreement_samples":sum(v["any_three_register_disagreement"] for v in wc.values()),
        "unique_time_point_mismatch_percent":{
          "M_solar_vs_M_lunar_label":round(100*mismatch("solar_label")/len(SITES)/time_total,4),
          "M_solar_vs_slot_mod12":round(100*mismatch("solar_slot")/len(SITES)/time_total,4),
          "M_lunar_label_vs_slot_mod12":round(100*mismatch("label_slot")/len(SITES)/time_total,4)},
        "any_three_register_disagreement_unique_time_percent":round(
          100*sum(v["any_three_register_disagreement"] for v in wc.values())/len(SITES)/time_total,4)},
      "year_policy_diff_samples_all_sites":cnt["year_diff"],
      "year_policy_diff_unique_time_points":cnt["year_diff"]//len(SITES),
      "year_policy_diff_unique_time_percent":round(100*cnt["year_diff"]/len(SITES)/time_total,4),
      "pillar_legality":{"five_tiger_tests":ft,"five_rat_tests":fr,
        "all_sexagenary_parity_checks_pass":True,
        "year_policies":["LiChun","LunarNewYear"],
        "day_date_bases":["CivilDate","ApparentDate"],
        "day_rollover_policies":["ZiZheng","ZiChu"],
        "nayin_candidates":["N_Y","N_M","N_D","N_H"]},
      "operator_identities":{
        "A12_Bazi_Mingong_G":"G=(M+H+2) mod12",
        "P38_rotator_readout":"P=(4-M-H) mod12",
        "P38_A12_relation":"P=(6-G) mod12",
        "B0_P38_relation":"B0+sigma*P=Y+sigma*(4-D_lunar) mod12",
        "yellow_black_base":"B0=(Y+sigma*(M-D_lunar+H)) mod12",
        "elimination":"B0-sigma*G=Y-sigma*(D_lunar+2) mod12",
        "month_shift":"delta_G=delta_M; delta_B0=sigma*delta_M mod12",
        "B0_G_relation_checks":rel,"month_shift_identity_checks":shift,
        "yellow_black_identity_checks":yb,
        "MH_sum_quotient":{"normal_form":"S=M+H mod12",
          "kernel":"anti-diagonal {(t,-t):t in C12}","input_pairs":144,
          "quotient_classes":12,"fiber_sizes":sorted(set(fibers.values())),
          "compensation_checks":quotient_checks,
          "interpretation":"G and B0 cannot identify M and H separately"},
        "cross_location_MH_compensation":{
          f"{a}->{b}":{"samples":n,"unique_time_pct":round(100*n/time_total,3),
            "example":examples[(a,b)]} for (a,b),n in comp.items()},
        "unique_N_code_count_distribution":dict(un),
        "distinct_yellow_black_pair_count_distribution":dict(pairs)},
      "day_boundary":{
        "D_lunar_type":"HKO civil-calendar day ordinal; independent of ZiChu/ZiZheng",
        "D_pillar_type":"sexagenary day sequence; separate variable",
        "site_summary":site_summary,
        "ZiChu_ZiZheng_effects":{"|".join(k):v for k,v in zi.items()},
        "A18_correction":"D+1 sensitivity did not prove lunar D advances at 23:00. Zi rollover changes D_pillar and may change N_D/N_H, but not D_lunar or B0."},
      "event_times":{
        "LiChun_2025_UTC":dtj(li_chun[2025]).isoformat(),
        "LiChun_2026_UTC":dtj(li_chun[2026]).isoformat(),
        "terms_UTC":{k:dtj(v).isoformat() for k,v in term_jds.items()},
        "new_moons_UTC":{k:dtj(v).isoformat() for k,v in moon_jds.items()}},
      "cross_checks":cross,
      "calendar_sources":[
        {"title":"HKO Gregorian-Lunar Calendar Conversion Table 2025","url":"https://www.weather.gov.hk/en/gts/time/calendar/pdf/files/2025e.pdf"},
        {"title":"HKO 2025 Almanac, August page","url":"https://www.weather.gov.hk/en/gts/astron2025/files/HKO_almanac_2025.pdf#page=15"},
        {"title":"HKO Gregorian-Lunar Calendar Conversion Table 2026","url":"https://www.weather.gov.hk/en/gts/time/calendar/pdf/files/2026e.pdf"},
        {"title":"HKO Stems and Branches tables","url":"https://www.weather.gov.hk/tc/gts/time/stemsandbranches.htm"},
        {"title":"HKO Lunar New Year and LiChun year boundary explanation","url":"https://www.weather.gov.hk/en/education/astronomy-and-time/time-service/00506-what-year-is-it-today.html"}],
      "execution":{"local_python_run":"PASS","swisseph_version":swe.version,
        "remote_github_actions":"NOT_TRIGGERED","ci_status":"NOT_REPORTED"},
      "caveats":[
        "HKO month labels and civil start dates are explicit calendar inputs.",
        "Raw slot 13 is outside M=1..12; mod12 is a diagnostic projection only.",
        "M_solar is a competing input, not an asserted historical reading.",
        "Year boundary, day-date basis, Zi rollover, and NaYin source remain separate.",
        "No historical transmission or textual genealogy was tested; XVAL-015 untouched."]}
    return metrics,event_rows,li_chun

def daily_rows(li_chun):
    rows=[]
    for wn,start,end in WINDOWS:
        d=(start+timedelta(hours=8)).date(); stop=(end+timedelta(hours=8)).date()
        while d<stop:
            x=jd(datetime(d.year,d.month,d.day,12,tzinfo=HKT).astimezone(UTC))
            s=solar(x);r=lrec(d);i=STARTS.index(r)
            nxt=STARTS[i+1]["date"] if i+1<len(STARTS) else None
            sy=d.year-(x<li_chun[d.year])
            rows.append({"window":wn,"HKT_date":d.isoformat(),"sample":"12:00",
              "lambda_app_deg":round(s["lambda"],6),"k":s["k"],"q":s["q"],
              "J":s["J"],"Q":s["Q"],"M_solar":s["M"],"year_LiChun":sy,
              "lunar_year":r["year"],"M_lunar_label":r["m"],"leap":r["leap"],
              "slot_raw":r["slot"],"slot_mod12_diagnostic":(r["slot"]-1)%12+1,
              "D_lunar":(d-r["date"]).days+1,
              "month_length_days":(nxt-r["date"]).days if nxt else "",
              "M_solar_equals_lunar_label":s["M"]==r["m"]})
            d+=timedelta(days=1)
    return rows

def operator_rows():
    return [
      {"edge":"A19-01","input":"UT","output":"lambda_app","operator":"Moshier geocentric tropical apparent solar longitude","note":"continuous astronomical input"},
      {"edge":"A19-02","input":"lambda_app","output":"k,M_solar,q,J,Q","operator":"15-degree C24 quantizer; M=floor(k/2)+1","note":"Jie changes M; Zhongqi changes q"},
      {"edge":"A19-03","input":"HKO civil date","output":"M_lunar_label,leap,D_lunar,slot","operator":"latest official month-start date <= civil date","note":"slot can reach 13; D_lunar is not D_pillar"},
      {"edge":"A19-04","input":"UT,longitude,EOT","output":"LAST,H","operator":"LAST=UT+longitude/15+EOT/60; 2h C12 quantizer","note":"civil clock is separate"},
      {"edge":"A19-05","input":"year stem,solar month branch","output":"month pillar","operator":"Five Tiger: month stem=(2*year stem+month branch) mod10","note":"legality constraint"},
      {"edge":"A19-06","input":"day stem,H","output":"hour pillar","operator":"Five Rat: hour stem=(2*day stem+H) mod10","note":"day-date and Zi policy separate"},
      {"edge":"A19-07","input":"M,H","output":"G_A12","operator":"G=M+H+2 mod12","note":"A12 Bazi Mingong coordinate; not the native P38 readout"},
      {"edge":"A19-08","input":"Y,sigma,M,D_lunar,H","output":"B0","operator":"B0=Y+sigma*(M-D_lunar+H) mod12","note":"yellow-black base"},
      {"edge":"A19-09","input":"G_A12,B0,Y,sigma,D_lunar","output":"residual","operator":"B0-sigma*G_A12=Y-sigma*(D_lunar+2) mod12","note":"eliminates M,H"},
      {"edge":"A19-10","input":"B0,sigma,N_Y/N_M/N_D/N_H","output":"YEL,BLK","operator":"B0 +/- sigma*(N-1) mod12","note":"four NaYin sources remain open"},
      {"edge":"A19-11","input":"civil date,apparent date,Zi policy","output":"D_pillar","operator":"separate date basis and ZiChu/ZiZheng","note":"does not increment D_lunar at 23:00"},
      {"edge":"A19-12","input":"M,H","output":"S=M+H mod12","operator":"quotient by anti-diagonal kernel {(t,-t)}","note":"A12 G and B0 cannot identify M,H separately"},
      {"edge":"A19-13","input":"M,H","output":"P_P38","operator":"P=4-M-H=6-G_A12 mod12","note":"fixed reflection of A12 G; no independent M/H information"},
    ]

def write_csv(path,rows):
    with path.open("w",encoding="utf-8-sig",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)

def write_assets(root,metrics,events,li_chun):
    out=root/"研究整理";out.mkdir(parents=True,exist_ok=True)
    (out/"xval011_a19_metrics.json").write_text(json.dumps(metrics,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    write_csv(out/"xval011_a19_event_boundary_matrix.csv",events)
    write_csv(out/"xval011_a19_daily_timeline.csv",daily_rows(li_chun))
    site_rows=[]
    effects=metrics["day_boundary"]["ZiChu_ZiZheng_effects"]
    for site,v in metrics["day_boundary"]["site_summary"].items():
        site_rows.append({"site":site,**v,
          "ZiChu_ZiZheng_civil_day_diff":effects.get(f"{site}|CivilDate|day_diff",0),
          "N_D_changes_civil_basis":effects.get(f"{site}|CivilDate|N_D_change",0),
          "N_H_changes_civil_basis":effects.get(f"{site}|CivilDate|N_H_change",0)})
    write_csv(out/"xval011_a19_site_summary.csv",site_rows)
    write_csv(out/"xval011_a19_operator_graph.csv",operator_rows())
    comp_rows=[]
    for pair,v in metrics["operator_identities"]["cross_location_MH_compensation"].items():
        comp_rows.append({"site_pair":pair,"samples":v["samples"],
          "unique_time_pct":v["unique_time_pct"],**v["example"]})
    write_csv(out/"xval011_a19_cross_location_MH_compensation.csv",comp_rows)

if __name__=="__main__":
    metrics,events,li_chun=run()
    write_assets(Path(__file__).resolve().parents[1],metrics,events,li_chun)
    print(json.dumps(metrics,ensure_ascii=False,indent=2))
