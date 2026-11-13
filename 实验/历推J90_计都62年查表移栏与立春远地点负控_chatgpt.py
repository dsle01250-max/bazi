#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J90 T1308 Ketu year/column shift, 806/868/930 and 987 corrected lookup.
pip install pyswisseph==2.10.3.2.
Julian UT and modern true solar jie used ONLY for rate negative control.
No 806 ancient calendar and no historic 28-lodge stellar zero are assumed.
"""
import json
import swisseph as swe
F=swe.FLG_MOSEPH
def jul(y,m,d,h=0): return swe.julday(y,m,d,h,swe.JUL_CAL)
def lng(jd,body):
    v,f=swe.calc_ut(jd,body,F)
    assert f&F
    return v[0]%360
def arcdiff(a,b): return ((b-a+180)%360)-180
def solar_jie(y,m):
    target=(315+30*(m-1))%360
    a=jul(y,1,15)+(m-1)*30.4
    b=a+35
    fn=lambda t:(lng(t,swe.SUN)-target+180)%360-180
    assert fn(a)<0<fn(b),(y,m,target)
    for _ in range(50):
        mid=(a+b)/2
        if fn(mid)<0:a=mid
        else:b=mid
    return (a+b)/2
def timestamp(t):
    y,m,d,h=swe.revjul(t,swe.JUL_CAL)
    return "%04d-%02d-%02d UT %.5fh"%(y,m,d,h)
# The ancient book's own row-1, row-58, row-59 values, with carried mansions.
TABLE={
  1:["牛五","女初","女四","女八","女十一","虚三","虚七","虚十","危四","危七","危十","危十四"],
  58:["井十一","井十五","井十八","井二十二","井二十五","井二十八","鬼初","柳三","柳六","柳九","柳十三","星三"],
  59:["星六","张二","张六","张九","张十三","张十六","张十九","翼四","翼七","翼十一","翼十四","翼十七"]
}
def lookup(y,m):
    cycles,index=divmod(y-806,62)
    row=index+1
    col=m+cycles
    assert row in TABLE and 1<=col<=12,(y,m,row,col)
    return {"year":y,"month":m,"completed_cycles":cycles,
      "row":row,"unshifted_col":m,"rotated_col":col,
      "unshifted":TABLE[row][m-1],"corrected":TABLE[row][col-1]}
def report():
    year_rate=40.7;month_rate=3.4
    residual=62*year_rate-7*360
    assert abs(residual-month_rate)<1e-10
    assert round(12*month_rate-year_rate,8)==.1
    starts=[lookup(y,1) for y in (806,868,930)]
    assert [r["corrected"] for r in starts]==["牛五","女初","女四"]
    late=[lookup(987,7),lookup(988,7)]
    assert [r["corrected"] for r in late]==["柳六","翼七"]
    modern=[]
    ref=lng(solar_jie(806,1),swe.MEAN_APOG)
    for y,m in ((806,1),(868,1),(930,1),(987,7),(988,7)):
        t=solar_jie(y,m)
        apo=lng(t,swe.MEAN_APOG)
        row={"year":y,"jie_month":m,"julian_UT":timestamp(t),
          "modern_mean_apogee":round(apo,6),
          "modern_mars_negative_control":round(lng(t,swe.MARS),6)}
        if m==1:
            modern_drift=(apo-ref)%360
            old_drift=((y-806)*year_rate)%360
            row.update({"modern_apogee_from806":round(modern_drift,6),
              "ancient_model_from806":round(old_drift,6),
              "old_minus_modern_deg":round(arcdiff(modern_drift,old_drift),6)})
        modern.append(row)
    assert abs(modern[1]["old_minus_modern_deg"]-0.696683)<.00001
    assert abs(modern[2]["old_minus_modern_deg"]-1.058905)<.00001
    return {"status":"LOCAL_E1_PASS","Swiss":swe.version,
      "year_rate":year_rate,"quoted_month_rate":month_rate,
      "62year_excess_after_7turns_deg":round(residual,9),
      "one_cycle_excess_equals_quoted_one_month":True,
      "two_cycles_excess_equals_quoted_two_months":True,
      "independent_year_vs_month_quantization_gap_deg":round(12*month_rate-year_rate,9),
      "year_div12_month_rate":year_rate/12,
      "806_868_930_table_month1":starts,
      "987_988_table_month7_after_column_rotation":late,
      "modern_true_jie_not_historic_calendar":modern,
      "implementation_rule":"EITHER rotate table column OR add angle correction, NEVER both",
      "open_questions":["806 ancient note 午五 vs row/rollover 牛五 original E3",
          "historical 28-mansion fixed-star zero and date of mean jie",
          "ancient 806/868/930 absolute apogee phase",
          "later 999 Japanese note versus early 806-865 strata",
          "all P4071 Mars claims and unique transmission E4/E5",
          "remote GitHub CI not run"]}
if __name__=="__main__":
    print(json.dumps(report(),ensure_ascii=False,indent=2))
