#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""XVAL-011-A18: real apparent solar longitude and local apparent solar time.

Requires pyswisseph 2.10.03 or compatible. Uses the built-in Moshier ephemeris;
no external ephemeris files or network access are required.
Historical transmission is deliberately outside scope.
"""
import csv, json, math
from collections import Counter
from datetime import datetime, timedelta
from pathlib import Path
import swisseph as swe

FLAGS = swe.FLG_MOSEPH | swe.FLG_SPEED
TERMS = ["立春","雨水","惊蛰","春分","清明","谷雨","立夏","小满","芒种","夏至","小暑","大暑",
         "立秋","处暑","白露","秋分","寒露","霜降","立冬","小雪","大雪","冬至","小寒","大寒"]
BRANCHES = ["子","丑","寅","卯","辰","巳","午","未","申","酉","戌","亥"]
SITES = {
    "Beijing": (116.4074, 8), "Urumqi": (87.6168, 8), "Shanghai": (121.4737, 8),
    "Lhasa": (91.1322, 8), "New_York_standard": (-74.0060, -5),
    "London_standard": (-0.1276, 0), "Tokyo_standard": (139.6917, 9),
}

def jd(y,m,d,h=0): return swe.julday(y,m,d,h,swe.GREG_CAL)
def dt(j):
    y,m,d,h=swe.revjul(j,swe.GREG_CAL)
    return datetime(y,m,d)+timedelta(hours=h)
def adiff(a,b): return (a-b+180.0)%360.0-180.0
def sun_app(j): return swe.calc_ut(j,swe.SUN,FLAGS)[0][0]%360.0
def sun_mean(j):
    T=(j+swe.deltat(j)-2451545.0)/36525.0
    return (280.46646+36000.76983*T+0.0003032*T*T)%360.0
def root_angle(fn,target,lo,hi):
    f=lambda x: adiff(fn(x),target)
    if not f(lo)<=0<=f(hi): raise ValueError(("unbracketed",target,f(lo),f(hi)))
    for _ in range(60):
        mid=(lo+hi)/2.0
        if f(mid)>=0: hi=mid
        else: lo=mid
    return (lo+hi)/2.0
def near(fn,target,center,width=5):
    return root_angle(fn,target,center-width,center+width)
def eot(j): return swe.time_equ(j)*1440.0
def ut_hour(j): return ((j+0.5)%1.0)*24.0
def lmst(j,lon): return (ut_hour(j)+lon/15.0)%24.0
def last(j,lon): return (ut_hour(j)+lon/15.0+eot(j)/60.0)%24.0
def civil(j,offset): return (ut_hour(j)+offset)%24.0
def hbranch(h): return int(math.floor(((h+1.0)%24.0)/2.0))%12
def phase_k(lon): return int(math.floor(((lon-315.0)%360.0)/15.0))%24
def jq(k): return (-(k//2))%12,(-((k+1)//2))%12
def boundary_distance(h):
    return min(abs(((h-b+12.0)%24.0)-12.0) for b in range(1,24,2))*60.0
def clock(h):
    s=(h%24.0)*3600.0; hh=int(s//3600); mm=int((s-hh*3600)//60)
    return f"{hh:02d}:{mm:02d}:{s-hh*3600-mm*60:05.2f}"

def crossings_2026():
    a=near(sun_app,315.0,jd(2026,2,4,12))
    b=near(sun_app,675.0,jd(2027,2,4,12))
    app=[]; mean=[]
    for n in range(25):
        c=a+(b-a)*n/24.0; target=315+15*n
        app.append(root_angle(sun_app,target,c-5,c+5))
        mean.append(root_angle(sun_mean,target,c-5,c+5))
    return app,mean

def moon_sun_phase(j):
    moon=swe.calc_ut(j,swe.MOON,FLAGS)[0][0]
    return adiff(moon,sun_app(j))
def newmoon_aug2025():
    c=jd(2025,8,23,6); lo,hi=c-2,c+2
    if not moon_sun_phase(lo)<0<moon_sun_phase(hi): raise ValueError("new moon not bracketed")
    for _ in range(60):
        mid=(lo+hi)/2.0
        if moon_sun_phase(mid)>=0: hi=mid
        else: lo=mid
    return (lo+hi)/2.0

def run():
    app,mean=crossings_2026()
    app_days=[app[i+1]-app[i] for i in range(24)]
    mean_days=[mean[i+1]-mean[i] for i in range(24)]
    rows=[]; summary={}
    for name,(lon,offset) in SITES.items():
        am=ac=mc=0; nearest=(1e9,None)
        for n,j in enumerate(app[:-1]):
            a,m,c=last(j,lon),lmst(j,lon),civil(j,offset)
            ha,hm,hc=hbranch(a),hbranch(m),hbranch(c)
            am+=ha!=hm; ac+=ha!=hc; mc+=hm!=hc
            d=boundary_distance(a)
            if d<nearest[0]: nearest=(d,(n,a,dt(j).isoformat(timespec="seconds")))
            rows.append({"site":name,"term_index":n,"term":TERMS[n],"solar_month":n//2+1,
                         "half_phase":n%2,"target_longitude_deg":(315+15*n)%360,
                         "utc":dt(j).isoformat(timespec="seconds"),
                         "interval_to_next_days":app_days[n],"LAST":clock(a),
                         "H":BRANCHES[ha],"H_index":ha,"LMST":clock(m),"H_mean":BRANCHES[hm],
                         "civil":clock(c),"H_civil":BRANCHES[hc],"EOT_minutes":eot(j),
                         "nearest_2h_boundary_minutes":d})
        summary[name]={"longitude_deg":lon,"utc_offset_hours":offset,
                       "apparent_vs_mean_branch_differences":am,
                       "apparent_vs_civil_branch_differences":ac,
                       "mean_vs_civil_branch_differences":mc,
                       "nearest_term_boundary_minutes":nearest[0],
                       "nearest_term_detail":nearest[1]}
    # Ten-minute sweep over one apparent-longitude cycle.
    step=10.0/1440.0; ns=int(math.ceil((app[-1]-app[0])/step))
    mismatch=0; maxdiff=0.0; emin=1e9; emax=-1e9
    states={s:set() for s in SITES}; kh={s:{k:set() for k in range(24)} for s in SITES}
    bj=Counter(); jb=Counter(); jqb=set()
    for i in range(ns):
        j=app[0]+i*step
        if j>=app[-1]: break
        la,lm=sun_app(j),sun_mean(j); k=phase_k(la); km=phase_k(lm)
        mismatch+=k!=km; maxdiff=max(maxdiff,abs(adiff(la,lm)))
        ee=eot(j); emin=min(emin,ee); emax=max(emax,ee)
        J,Q=jq(k)
        for name,(lon,_) in SITES.items():
            H=hbranch(last(j,lon)); B=(Q+3-H)%12
            states[name].add((k,H)); kh[name][k].add(H)
            if name=="Beijing":
                bj[(k,H)]+=1; jb[(J,B)]+=1; jqb.add((J,Q,B))
    # Formal quotient and information-loss tests.
    formal_jb=Counter(); formal_jqb=set(); formal_jq=set()
    for k in range(24):
        J,Q=jq(k); formal_jq.add((J,Q))
        for H in range(12):
            B=(Q+3-H)%12; formal_jb[(J,B)]+=1; formal_jqb.add((J,Q,B))
    assert len(formal_jq)==24 and len(formal_jb)==144
    assert set(formal_jb.values())=={2} and len(formal_jqb)==288
    # Interleaved J/Q updates at the 24 real term boundaries.
    transitions=0
    for n in range(1,25):
        J0,Q0=jq((n-1)%24); J1,Q1=jq(n%24)
        if n%2: assert J1==J0 and (Q1-Q0)%12==11
        else: assert (J1-J0)%12==11 and Q1==Q0
        transitions+=1
    # Number of two-hour H transitions inside each solar sector (Beijing).
    lon=SITES["Beijing"][0]; htrans=[]
    for i in range(24):
        x0=app[i]*24+lon/15+eot(app[i])/60
        x1=app[i+1]*24+lon/15+eot(app[i+1])/60
        htrans.append(math.floor((x1-1)/2)-math.floor((x0-1)/2))
    assert sum(htrans)==4383
    # ZiChu vs ZiZheng: only day label changes from 23:00 through 00:00.
    zi=[]
    for hour in (22.9999,23,23.5,23.9999,0,0.5,0.9999,1):
        zi.append({"local_hour":hour,"branch":BRANCHES[hbranch(hour)],
                   "zi_chu_day_offset":int(hour>=23),"zi_zheng_day_offset":0})
    five_rat=0
    for d in range(60):
        stem=d%10; a=(2*stem)%10; b=(2*((stem+1)%10))%10
        assert (b-a)%10==2; five_rat+=1
    yellow_black=0
    for y in range(60):
        Y=y%12; sigma=1 if y%10%2==0 else -1
        for M in range(1,13):
            for D in range(1,31):
                b0=(Y+sigma*(M-D))%12
                b1=(Y+sigma*(M-(D+1)))%12
                assert (b1-b0)%12==(-sigma)%12
                yellow_black+=1
    # 2025 处暑 / new moon same HKT civil date, but term precedes conjunction.
    nm=newmoon_aug2025()
    chu=near(sun_app,510.0,jd(2025,8,23),5)
    gap=(nm-chu)*24
    term_dt,new_dt=dt(chu),dt(nm)
    term_hkt=(term_dt+timedelta(hours=8)).date().isoformat()
    new_hkt=(new_dt+timedelta(hours=8)).date().isoformat()
    term_hour=(term_dt-datetime(term_dt.year,term_dt.month,term_dt.day)).total_seconds()/3600
    new_hour=(new_dt-datetime(new_dt.year,new_dt.month,new_dt.day)).total_seconds()/3600
    lower,upper=24-term_hour,24-new_hour
    assert gap>0 and term_hkt==new_hkt=="2025-08-23"
    assert term_dt.date().isoformat()=="2025-08-22" and new_dt.date().isoformat()=="2025-08-23"
    # Decadal apparent-sector duration robustness, 1900—2100.
    decadal=[]
    for year in range(1900,2101,10):
        y0=near(sun_app,315,jd(year,2,4,12),5)
        y1=near(sun_app,675,jd(year+1,2,4,12),5)
        xs=[]
        for n in range(25):
            c=y0+(y1-y0)*n/24
            xs.append(root_angle(sun_app,315+15*n,c-5,c+5))
        decadal.extend(xs[i+1]-xs[i] for i in range(24))
    metrics={
      "node":"XVAL-011-A18","status":"PASS","protocol":"MFP-v1.0",
      "ephemeris":{"engine":"Swiss Ephemeris","version":swe.version,"backend":"Moshier",
                   "flags":"FLG_MOSEPH|FLG_SPEED","time_input":"UT; UTC proxy for modern dates"},
      "solar_year_2026":{
        "li_chun_start_utc":dt(app[0]).isoformat(timespec="seconds"),
        "next_li_chun_utc":dt(app[-1]).isoformat(timespec="seconds"),
        "same_apparent_longitude_cycle_days":app[-1]-app[0],
        "apparent_15deg_days_min":min(app_days),"apparent_15deg_days_max":max(app_days),
        "apparent_15deg_days_mean":sum(app_days)/24,
        "mean_15deg_days_min":min(mean_days),"mean_15deg_days_max":max(mean_days),
        "mean_15deg_days_mean":sum(mean_days)/24,
        "mean_minus_apparent_crossing_hours_min":min((mean[i]-app[i])*24 for i in range(25)),
        "mean_minus_apparent_crossing_hours_max":max((mean[i]-app[i])*24 for i in range(25)),
        "max_abs_apparent_minus_mean_deg":maxdiff,
        "phase_bin_mismatch_samples":mismatch,"sample_count_10min":ns,
        "phase_bin_mismatch_pct":100*mismatch/ns,"EOT_min_minutes":emin,"EOT_max_minutes":emax,
        "beijing_2h_transitions_per_solar_bin":htrans,"beijing_2h_transitions_total":sum(htrans)},
      "decadal_1900_2100_sample":{"years":list(range(1900,2101,10)),
        "apparent_15deg_days_min":min(decadal),"apparent_15deg_days_max":max(decadal)},
      "physical_state_coverage":{s:{"observed_k_H_states":len(states[s]),
        "expected":288,"min_H_per_k":min(len(v) for v in kh[s].values()),
        "max_H_per_k":max(len(v) for v in kh[s].values())} for s in SITES},
      "operator_code":{"observed_Beijing_k_H_states":len(bj),"formal_J_B_image":len(formal_jb),
        "formal_J_B_fiber_values":sorted(set(formal_jb.values())),
        "formal_J_Q_B_image":len(formal_jqb),"observed_J_Q_B_image":len(jqb),
        "sample_count_per_k_H_min":min(bj.values()),"sample_count_per_k_H_max":max(bj.values())},
      "site_term_summary":summary,
      "zi_boundary":{"branch_interval":"[23:00,01:00)","day_policy_difference":"[23:00,00:00)",
        "samples":zi,"five_rat_hour_stem_delta_mod10":2,"five_rat_tests":five_rat,
        "yellow_black_base_delta":"-sigma mod12","yellow_black_tests":yellow_black},
      "leap_month_boundary_2025":{"term":"处暑; apparent longitude 150 degrees",
        "term_utc":term_dt.isoformat(timespec="seconds"),"new_moon_utc":new_dt.isoformat(timespec="seconds"),
        "new_moon_minus_term_hours":gap,"term_utc_date":term_dt.date().isoformat(),
        "new_moon_utc_date":new_dt.date().isoformat(),"term_hkt_date":term_hkt,"new_moon_hkt_date":new_hkt,
        "same_day_utc_offset_hours_range":[lower,upper],
        "instant_owner":"pre-conjunction lunation","HKT_civil_day_owner":"new lunar month"},
      "checks":{"solar_term_boundaries":24,"J_Q_transition_checks":transitions,
        "site_term_rows":len(rows),"physical_sites":len(SITES),"five_rat_tests":five_rat,
        "yellow_black_tests":yellow_black},
      "caveats":["Apparent longitude is geocentric tropical ecliptic longitude, not lunar month.",
        "Meeus mean longitude is a comparator, not an attribution to any historical calendar.",
        "Local apparent solar time requires longitude and EOT; civil timezone is a separate date layer.",
        "The 10-minute sweep proves state coverage at that resolution, not every second.",
        "No historical transmission, textual genealogy, or deliberate concealment was tested."]}
    return metrics,rows

if __name__=="__main__":
    metrics,rows=run()
    root=Path(__file__).resolve().parents[1]
    out=root/"研究整理"; out.mkdir(parents=True,exist_ok=True)
    (out/"xval011_a18_metrics.json").write_text(json.dumps(metrics,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    with (out/"xval011_a18_site_term_clock.csv").open("w",encoding="utf-8-sig",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    print(json.dumps(metrics,ensure_ascii=False,indent=2))
