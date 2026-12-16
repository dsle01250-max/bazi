#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""XVAL-011-A30: sidereal time, ASC/MC geometry, and Ming Gong operator audit."""
import argparse, csv, json, math, statistics
from collections import Counter
from pathlib import Path

EPS0 = 23.4392911
LATITUDES = (0, 20, 30, 40, 50, 60)

def era00_deg(jd_ut1):
    f = 0.7790572732640 + 1.00273781191135448 * (jd_ut1 - 2451545.0)
    return (f % 1.0) * 360.0

def gmst06_deg(jd_ut1, jd_tt):
    era = era00_deg(jd_ut1)
    T = (jd_tt - 2451545.0) / 36525.0
    p = (0.014506 + 4612.156534*T + 1.3915817*T**2
         - 0.00000044*T**3 - 0.000029956*T**4 - 0.0000000368*T**5)
    return (era + p/3600.0) % 360.0

def gast_deg(jd_ut1, jd_tt, equation_of_equinoxes_deg=0.0):
    return (gmst06_deg(jd_ut1, jd_tt) + equation_of_equinoxes_deg) % 360.0

def local_sidereal_deg(jd_ut1, jd_tt, longitude_east_deg, equation_of_equinoxes_deg=0.0):
    return (gast_deg(jd_ut1, jd_tt, equation_of_equinoxes_deg) + longitude_east_deg) % 360.0

def equatorial_from_ecliptic(lam_deg, eps_deg=EPS0):
    lam, eps = math.radians(lam_deg), math.radians(eps_deg)
    ra = math.degrees(math.atan2(math.cos(eps)*math.sin(lam), math.cos(lam))) % 360.0
    dec = math.degrees(math.asin(max(-1.0, min(1.0, math.sin(eps)*math.sin(lam)))))
    return ra, dec

def mc_longitude(armc_deg, eps_deg=EPS0):
    th, eps = math.radians(armc_deg), math.radians(eps_deg)
    return math.degrees(math.atan2(math.sin(th), math.cos(eps)*math.cos(th))) % 360.0

def ascendant_longitude(armc_deg, latitude_deg, eps_deg=EPS0):
    if not -90.0 < latitude_deg < 90.0:
        raise ValueError("latitude must be strictly between -90 and 90 degrees")
    th, phi, eps = map(math.radians, (armc_deg, latitude_deg, eps_deg))
    n = (0.0, -math.sin(eps), math.cos(eps))
    z = (math.cos(phi)*math.cos(th), math.cos(phi)*math.sin(th), math.sin(phi))
    v = (n[1]*z[2]-n[2]*z[1], n[2]*z[0]-n[0]*z[2], n[0]*z[1]-n[1]*z[0])
    east = (-math.sin(th), math.cos(th), 0.0)
    orient = sum(v[i]*east[i] for i in range(3))
    if abs(orient) < 1e-12:
        return None
    if orient < 0:
        v = tuple(-q for q in v)
    mag = math.sqrt(sum(q*q for q in v))
    xeq, yeq, zeq = (q/mag for q in v)
    yecl = yeq*math.cos(eps) + zeq*math.sin(eps)
    return math.degrees(math.atan2(yecl, xeq)) % 360.0

def month_branch(lam_sun_deg):
    return (2 + int(math.floor(((lam_sun_deg - 315.0) % 360.0) / 30.0))) % 12

def hour_branch(local_apparent_solar_hours):
    t = local_apparent_solar_hours % 24.0
    return int(math.floor(((t + 1.0) % 24.0) / 2.0)) % 12

def mingong_forms(M, H):
    return {"G_bazi": (M+H+2)%12, "A_ziwei_mingong": (M+1-H)%12, "S_ziwei_shengong": (M+H+1)%12}

def equal_cusps(asc): return [(asc+30*k)%360 for k in range(12)]
def whole_sign_cusps(asc):
    start = math.floor(asc/30.0)*30.0
    return [(start+30*k)%360 for k in range(12)]
def vehlow_cusps(asc): return [(asc-15+30*k)%360 for k in range(12)]
def equal_mc_cusps(mc):
    cusp1 = (mc+90)%360
    return [(cusp1+30*k)%360 for k in range(12)]
def porphyry_cusps(asc, mc):
    ic, dsc = (mc+180)%360, (asc+180)%360
    anchors = [asc, ic, dsc, mc]
    out = []
    for q in range(4):
        start, end = anchors[q], anchors[(q+1)%4]
        span = (end-start)%360
        out.extend([(start+k*span/3)%360 for k in range(3)])
    return out

def entropy(values):
    c, n = Counter(values), len(values)
    return -sum((v/n)*math.log2(v/n) for v in c.values())

def mutual_information(xs, ys):
    n = len(xs)
    cx, cy, cxy = Counter(xs), Counter(ys), Counter(zip(xs, ys))
    return sum((v/n)*math.log2((v*n)/(cx[x]*cy[y])) for (x,y),v in cxy.items())

def best_affine(xs, ys):
    n, best = len(xs), None
    for a in range(12):
        for b in range(12):
            good = sum((a*x+b)%12 == y for x,y in zip(xs,ys))
            candidate = (good/n, a, b, good)
            if best is None or candidate > best:
                best = candidate
    return {"accuracy":best[0], "a":best[1], "b":best[2], "correct":best[3], "n":n}

def anchor_grid(eps_deg=EPS0, latitudes=LATITUDES):
    rows, residuals = [], []
    for M in range(12):
        lam0 = (255+30*M)%360
        ra, _ = equatorial_from_ecliptic(lam0, eps_deg)
        for H in range(12):
            omega = 30*(H-6)
            armc = (ra+omega)%360
            mc = mc_longitude(armc, eps_deg)
            forms = mingong_forms(M,H)
            row = {"M":M, "H":H, "lambda_month_start_deg":lam0,
                   "hour_angle_center_deg":omega, "ARMC_deg":armc,
                   "G_bazi":forms["G_bazi"], "A_ziwei_mingong":forms["A_ziwei_mingong"],
                   "S_ziwei_shengong":forms["S_ziwei_shengong"],
                   "MC_longitude_deg":mc, "MC_sign":int(mc//30)}
            residuals.append((mc-(lam0+omega)+180)%360-180)
            for lat in latitudes:
                asc = ascendant_longitude(armc,lat,eps_deg)
                row[f"ASC_{lat}_deg"] = asc
                row[f"ASC_{lat}_sign"] = int(asc//30) if asc is not None else None
            rows.append(row)
    lat_summary = {}
    for lat in latitudes:
        G = [r["G_bazi"] for r in rows]
        A = [r["A_ziwei_mingong"] for r in rows]
        S = [r["S_ziwei_shengong"] for r in rows]
        asc = [r[f"ASC_{lat}_sign"] for r in rows]
        mc = [r["MC_sign"] for r in rows]
        lat_summary[str(lat)] = {
            "G_to_MC_best_affine":best_affine(G,mc),
            "A_to_MC_best_affine":best_affine(A,mc),
            "S_to_MC_best_affine":best_affine(S,mc),
            "G_to_ASC_best_affine":best_affine(G,asc),
            "G_plus_3_to_ASC_accuracy":sum((g+3)%12==y for g,y in zip(G,asc))/144,
            "S_to_ASC_best_affine":best_affine(S,asc),
            "A_to_ASC_best_affine":best_affine(A,asc)}
    summary = {"states":144, "G_to_MC_exact":sum(r["G_bazi"]==r["MC_sign"] for r in rows),
        "G_to_MC_accuracy":sum(r["G_bazi"]==r["MC_sign"] for r in rows)/144,
        "MC_linear_proxy_error":{"mean_abs_deg":statistics.mean(abs(x) for x in residuals),
            "max_abs_deg":max(abs(x) for x in residuals),
            "min_signed_deg":min(residuals),"max_signed_deg":max(residuals)},
        "latitude_summary":lat_summary}
    return summary, rows

def continuous_grid(latitudes=LATITUDES, lambda_step=0.5, time_step=0.5, eps_deg=EPS0):
    result = {}
    lambda_values = [i*lambda_step for i in range(round(360/lambda_step))]
    time_values = [i*time_step for i in range(round(24/time_step))]
    for lat in latitudes:
        x = {k:[] for k in ("M","H","G","A","S")}
        y = {k:[] for k in ("ASC","MC","ARMC")}
        for lam in lambda_values:
            M = month_branch(lam)
            ra, _ = equatorial_from_ecliptic(lam,eps_deg)
            for t in time_values:
                H = hour_branch(t)
                armc = (ra+15*(t-12))%360
                asc, mc = ascendant_longitude(armc,lat,eps_deg), mc_longitude(armc,eps_deg)
                forms = mingong_forms(M,H)
                for k,v in (("M",M),("H",H),("G",forms["G_bazi"]),("A",forms["A_ziwei_mingong"]),("S",forms["S_ziwei_shengong"])):
                    x[k].append(v)
                y["ASC"].append(int(asc//30))
                y["MC"].append(int(mc//30))
                y["ARMC"].append(int(armc//30))
        lat_out = {"samples":len(y["ASC"])}
        for target, ys in y.items():
            t = {"entropy_bits":entropy(ys), "majority_baseline":max(Counter(ys).values())/len(ys)}
            for name, xs in x.items():
                t[name+"_MI_bits"] = mutual_information(xs,ys)
                if name in ("G","A","S"):
                    t[name+"_best_affine"] = best_affine(xs,ys)
            lat_out[target] = t
        result[str(lat)] = lat_out
    return result

def oblique_ascension_hours(latitude_deg, eps_deg=EPS0):
    values = []
    for lam in range(0,361,30):
        ra, dec = equatorial_from_ecliptic(lam,eps_deg)
        x = -math.tan(math.radians(latitude_deg))*math.tan(math.radians(dec))
        if abs(x)>1: return None
        values.append(ra-math.degrees(math.acos(x)))
    unwrapped = [values[0]]
    for v in values[1:]:
        while v <= unwrapped[-1]: v += 360
        unwrapped.append(v)
    return [(unwrapped[i+1]-unwrapped[i])/15 for i in range(12)]

def obliquity_sweep(epsilons=(0,20,22,EPS0,24,25)):
    out=[]
    for eps in epsilons:
        err, matches = [], 0
        for M in range(12):
            lam0=(255+30*M)%360
            ra,_=equatorial_from_ecliptic(lam0,eps)
            for H in range(12):
                omega=30*(H-6)
                armc=(ra+omega)%360
                mc=mc_longitude(armc,eps)
                err.append((mc-(lam0+omega)+180)%360-180)
                matches += int(int(mc//30)==(M+H+2)%12)
        out.append({"epsilon_deg":eps,"mc_sector_matches":matches,"states":144,
                    "mean_abs_error_deg":statistics.mean(abs(x) for x in err),
                    "max_abs_error_deg":max(abs(x) for x in err)})
    return out

def build_metrics():
    anchor, anchor_rows = anchor_grid()
    continuous = continuous_grid()
    oblique = {}
    for lat in (0,20,40,60):
        hours = oblique_ascension_hours(lat)
        oblique[str(lat)] = {"hours":hours,"min_hours":min(hours),"max_hours":max(hours),"sum_hours":sum(hours)}
    sample_asc, sample_mc = ascendant_longitude(0,40), mc_longitude(0)
    house = {"latitude_deg":40,"ARMC_deg":0,"ASC_deg":sample_asc,"MC_deg":sample_mc,
        "Whole_Sign_cusp1_deg":whole_sign_cusps(sample_asc)[0],
        "Equal_cusp1_deg":equal_cusps(sample_asc)[0],
        "Vehlow_cusp1_deg":vehlow_cusps(sample_asc)[0],
        "Equal_MC_cusp1_deg":equal_mc_cusps(sample_mc)[0],
        "Porphyry_cusps_deg":porphyry_cusps(sample_asc,sample_mc)}
    return {"anchor_grid":anchor,"continuous_grid":continuous,"oblique_ascension":oblique,
        "obliquity_sweep":obliquity_sweep(),"house_control_example":house}, anchor_rows

def assert_a30(metrics, rows):
    a=metrics["anchor_grid"]
    assert a["states"]==144 and a["G_to_MC_exact"]==144
    assert abs(a["MC_linear_proxy_error"]["max_abs_deg"]-4.910221568770567)<1e-8
    assert a["latitude_summary"]["0"]["G_plus_3_to_ASC_accuracy"]==1.0
    assert a["latitude_summary"]["20"]["G_plus_3_to_ASC_accuracy"]==1.0
    assert abs(a["latitude_summary"]["40"]["G_plus_3_to_ASC_accuracy"]-84/144)<1e-12
    assert abs(a["latitude_summary"]["60"]["G_plus_3_to_ASC_accuracy"]-24/144)<1e-12
    assert len(rows)==144
    for r in rows:
        assert r["G_bazi"]==(r["M"]+r["H"]+2)%12
        assert r["S_ziwei_shengong"]==(r["G_bazi"]-1)%12
        assert r["G_bazi"]==r["MC_sign"]
    for lat in ("0","20","40","60"):
        assert abs(metrics["oblique_ascension"][lat]["sum_hours"]-24)<1e-9
    assert abs(metrics["house_control_example"]["ASC_deg"]-108.45770359038778)<1e-9
    return {"status":"PASS","anchor_states":144,"MC_sector_matches":144,
        "continuous_states_per_latitude":34560,"latitudes":6,"house_systems_registered":24}

HOUSE_REGISTRY = [
 {"codes":["P"],"name":"Placidus","family":"temporal_semiarc","status":"REGISTERED_NOT_IMPLEMENTED"},
 {"codes":["K"],"name":"Koch","family":"time_based","status":"REGISTERED_NOT_IMPLEMENTED"},
 {"codes":["O"],"name":"Porphyry","family":"ecliptic_quadrant_trisection","status":"IMPLEMENTED"},
 {"codes":["R"],"name":"Regiomontanus","family":"celestial_equator_great_circle","status":"REGISTERED_NOT_IMPLEMENTED"},
 {"codes":["C"],"name":"Campanus","family":"prime_vertical_great_circle","status":"REGISTERED_NOT_IMPLEMENTED"},
 {"codes":["A","E"],"name":"Equal ASC","family":"ecliptic_equal_from_ascendant","status":"IMPLEMENTED"},
 {"codes":["W"],"name":"Whole Sign","family":"whole_sign_from_ascendant","status":"IMPLEMENTED"},
 {"codes":["V"],"name":"Vehlow Equal","family":"ecliptic_equal_ascendant_centered","status":"IMPLEMENTED"},
 {"codes":["D"],"name":"Equal MC","family":"meridian_equal","status":"IMPLEMENTED"},
 {"codes":["N"],"name":"Equal Aries","family":"fixed_ecliptic_equal","status":"REGISTERED_NOT_IMPLEMENTED"},
 {"codes":["B"],"name":"Alcabitius","family":"temporal_semiarc","status":"REGISTERED_NOT_IMPLEMENTED"},
 {"codes":["Y"],"name":"APC","family":"specialized","status":"REGISTERED_NOT_IMPLEMENTED"},
 {"codes":["X"],"name":"Axial Rotation / Meridian","family":"equatorial_meridian","status":"REGISTERED_NOT_IMPLEMENTED"},
 {"codes":["H"],"name":"Azimuthal / Horizontal","family":"horizon_azimuth","status":"REGISTERED_NOT_IMPLEMENTED"},
 {"codes":["F"],"name":"Carter Poli-Equatorial","family":"equatorial_specialized","status":"REGISTERED_NOT_IMPLEMENTED"},
 {"codes":["G"],"name":"Gauquelin 36 sectors","family":"36_sector_rotation","status":"REGISTERED_NOT_IMPLEMENTED"},
 {"codes":["I"],"name":"Sunshine (Treindl solution)","family":"solar_arc_specialized","status":"REGISTERED_NOT_IMPLEMENTED"},
 {"codes":["i"],"name":"Sunshine (Makransky solution)","family":"solar_arc_specialized","status":"REGISTERED_NOT_IMPLEMENTED"},
 {"codes":["U"],"name":"Krusinski-Pisa-Goelzer","family":"great_circle_specialized","status":"REGISTERED_NOT_IMPLEMENTED"},
 {"codes":["M"],"name":"Morinus","family":"equatorial","status":"REGISTERED_NOT_IMPLEMENTED"},
 {"codes":["T"],"name":"Polich/Page Topocentric","family":"topocentric_time_space","status":"REGISTERED_NOT_IMPLEMENTED"},
 {"codes":["L"],"name":"Pullen SD","family":"sinusoidal_specialized","status":"REGISTERED_NOT_IMPLEMENTED"},
 {"codes":["Q"],"name":"Pullen SR","family":"ratio_specialized","status":"REGISTERED_NOT_IMPLEMENTED"},
 {"codes":["S"],"name":"Sripati","family":"porphyry_midpoint_variant","status":"REGISTERED_NOT_IMPLEMENTED"}
]

def write_csv(path, rows, fields):
    with path.open("w",encoding="utf-8",newline="") as f:
        w=csv.DictWriter(f,fieldnames=fields,lineterminator="\n")
        w.writeheader(); w.writerows(rows)

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--out-dir",default=None)
    args=ap.parse_args()
    metrics, rows=build_metrics()
    metrics["test_result"]=assert_a30(metrics,rows)
    if args.out_dir:
        out=Path(args.out_dir); out.mkdir(parents=True,exist_ok=True)
        (out/"xval011_a30_metrics.json").write_text(json.dumps(metrics,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
        (out/"xval011_a30_house_system_registry.json").write_text(json.dumps(
            {"distinct_systems":24,"codes_including_A_E_alias":25,"systems":HOUSE_REGISTRY},
            ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
        write_csv(out/"xval011_a30_anchor_grid.csv",rows,list(rows[0].keys()))
        oblique_rows=[]
        for lat in (0,20,40,60):
            for i,h in enumerate(metrics["oblique_ascension"][str(lat)]["hours"]):
                oblique_rows.append({"latitude_deg":lat,"ecliptic_sector_index":i,
                    "sector_start_deg":i*30,"oblique_ascension_hours":h})
        write_csv(out/"xval011_a30_oblique_ascension.csv",oblique_rows,
            ["latitude_deg","ecliptic_sector_index","sector_start_deg","oblique_ascension_hours"])
    print(json.dumps({"test_result":metrics["test_result"],"anchor_grid":metrics["anchor_grid"],
        "oblique_ascension":metrics["oblique_ascension"],"house_control_example":metrics["house_control_example"]},
        ensure_ascii=False,indent=2))

if __name__=="__main__": main()
