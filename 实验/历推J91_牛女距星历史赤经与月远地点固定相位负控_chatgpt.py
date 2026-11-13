#!/usr/bin/env python3
# J91 ancient Ketu RA vs mean lunar apogee. Self contained fixed stars.
# pip install pyswisseph==2.10.3.2. Julian calendar; dates anchored to
# MODERN true Lichun, NOT actual Tang official mean jie.
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import swisseph as swe
STARS="\n".join([
"Dabih ,beCap,ICRS,20,21,00.67326,-14,46,52.9791,44.92,7.38,-19,9.98,3.08,-15,5629",
"Albali ,epAqr,ICRS,20,47,40.55260,-09,29,44.7877,33.98,-34.77,-15.3,15.7,3.77,-10,5506",
"Algedi ,al-1Cap,ICRS,20,17,38.86987,-12,30,29.5594,22.98,1.28,-25.79,5.73,4.27,-12,5683",
"Giedi Secunda ,al-2Cap,ICRS,20,18,03.25595,-12,32,41.4684,62.63,2.66,0.7,30.82,3.58,-12,5685"])+"\n"
F=swe.FLG_MOSEPH
def jd(y,m,d,h=0):return swe.julday(y,m,d,h,swe.JUL_CAL)
def planet(t,obj,flag=0):
    v,f=swe.calc_ut(t,obj,F|flag)
    assert f&F
    return v[0]%360
def star(t,name,flag=swe.FLG_EQUATORIAL):
    v,_,f=swe.fixstar2_ut(name,t,F|flag)
    assert f&F
    return v[0]%360
def diff(a,b):return (a-b+180)%360-180
def lichun(y):
    a=jd(y,1,25);b=jd(y,2,8)
    for i in range(52):
        c=(a+b)/2
        if planet(c,swe.SUN)<315:a=c
        else:b=c
    return (a+b)/2
def report():
    with TemporaryDirectory(prefix="j91-stars-") as folder:
        Path(folder,"sefstars.txt").write_text(STARS,encoding="utf-8")
        swe.set_ephe_path(folder)
        rows={}
        for year,name,n,ancient in ((806,"Dabih",5,"牛五"),(868,"Albali",0,"女初"),(930,"Albali",4,"女四")):
            t=lichun(year)
            ra=star(t,name)
            mean_ra=planet(t,swe.MEAN_APOG,swe.FLG_EQUATORIAL)
            residual=diff(ra+n,mean_ra)
            sensitivity={str(day):round(diff(star(t+day,name)+n,planet(t+day,swe.MEAN_APOG,swe.FLG_EQUATORIAL)),6)
                         for day in (-30,-15,0,15,30)}
            rows[str(year)]={"ancient":ancient,"true_solar_315_jd":round(t,7),
                "star":name,"star_ra":round(ra,6),"historical_numeric_ra":round(ra+n,6),
                "mean_apogee_ra":round(mean_ra,6),"signed_residual_deg":round(residual,6),
                "ancient_du_365p25_conversion_control":round(diff(ra+n*360/365.25,mean_ra),6),
                "ecliptic_lon_control":round(diff(star(t,name,0)+n,planet(t,swe.MEAN_APOG)),6),
                "true_jie_plus_minus_30_days":sensitivity}
        alt={name:round(diff(star(lichun(806),name)+5,planet(lichun(806),swe.MEAN_APOG,swe.FLG_EQUATORIAL)),6)
          for name in ("Dabih","Algedi","Giedi Secunda")}
        assert all(all(val>5 for val in r["true_jie_plus_minus_30_days"].values()) for r in rows.values())
        assert abs(rows["806"]["signed_residual_deg"]-9.914075)<0.00001
        assert abs(rows["868"]["signed_residual_deg"]-9.163925)<0.00001
        assert abs(rows["930"]["signed_residual_deg"]-11.132166)<0.00001
        freeze=rows["806"]["signed_residual_deg"]
        holdout={str(y):round(rows[str(y)]["signed_residual_deg"]-freeze,6) for y in (868,930)}
        assert max(abs(x) for x in holdout.values())<1.25
        return {"local_E1":"PASS","Swiss":swe.version,"rows":rows,"806_alt_Niu_star":alt,
           "single_fitted_offset_from806":freeze,"heldout_868_930_deltas":holdout,
           "provenance":"Swiss official sefstars.txt 4 ICRS stars embedded",
           "E3":"Shimoura collection 13-471 NIJL BID100228807 image NOT INSPECTED",
           "cautions":["Historical mean jie and stellar determinatives may differ",
              "common offset is not evidence of historical inherited offset",
              "E4/E5 direct transmission, remote CI remain OPEN"]}
if __name__=="__main__":print(json.dumps(report(),ensure_ascii=False,indent=2))
