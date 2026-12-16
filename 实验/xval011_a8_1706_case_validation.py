#!/usr/bin/env python3
"""Validate the documented 1706 Japanese Qizheng-Siyu horoscope as a pillar case."""
import argparse,json
from pathlib import Path

STEMS="甲乙丙丁戊己庚辛壬癸"
BRANCHES="子丑寅卯辰巳午未申酉戌亥"
NAYIN=[
("海中金","金"),("炉中火","火"),("大林木","木"),("路旁土","土"),("剑锋金","金"),
("山头火","火"),("涧下水","水"),("城头土","土"),("白蜡金","金"),("杨柳木","木"),
("泉中水","水"),("屋上土","土"),("霹雳火","火"),("松柏木","木"),("长流水","水"),
("沙中金","金"),("山下火","火"),("平地木","木"),("壁上土","土"),("金箔金","金"),
("覆灯火","火"),("天河水","水"),("大驿土","土"),("钗钏金","金"),("桑柘木","木"),
("大溪水","水"),("沙中土","土"),("天上火","火"),("石榴木","木"),("大海水","水")]
N_CODE={"水":1,"火":2,"木":3,"金":4,"土":5}
JIAZI_ANCHOR_JDN=2451551  # 2000-01-07, 甲子日

def jdn_gregorian(y,m,d):
 a=(14-m)//12; yy=y+4800-a; mm=m+12*a-3
 return d+(153*mm+2)//5+365*yy+yy//4-yy//100+yy//400-32045
def sexagenary_index(stem,branch):
 return next(i for i in range(60) if i%10==stem and i%12==branch)
def pname(stem,branch): return STEMS[stem]+BRANCHES[branch]
def main():
 p=argparse.ArgumentParser();p.add_argument("--out",type=Path,default=Path("xval011_a8_1706_case_metrics.json"));a=p.parse_args()
 jdn=jdn_gregorian(1706,1,1)
 day_idx=(jdn-JIAZI_ANCHOR_JDN)%60
 ds,db=day_idx%10,day_idx%12
 assert day_idx==13 and pname(ds,db)=="丁丑"
 ys,yb=1,9  # 1706-01-01 is before 立春: 乙酉
 mb=0       # 大雪后、小寒前：子月
 tiger_start=(2+2*(ys%5))%10
 ms=(tiger_start+(mb-2)%12)%10
 assert pname(ys,yb)=="乙酉" and pname(ms,mb)=="戊子"
 hb=10      # 戌时
 rat_start=(2*(ds%5))%10
 hs=(rat_start+hb)%10
 assert pname(hs,hb)=="庚戌"
 pillars={"year":pname(ys,yb),"month":pname(ms,mb),"day":pname(ds,db),"hour":pname(hs,hb)}
 idx={k:sexagenary_index(STEMS.index(v[0]),BRANCHES.index(v[1])) for k,v in pillars.items()}
 nayin={}
 for k,i in idx.items():
  nm,el=NAYIN[i//2];nayin[k]={"sexagenary_index":i,"nayin":nm,"element":el,"formula_code":N_CODE[el]}
 sigma=-1;Y=yb;M=11;D=17
 outputs={}
 for mode,H in [("H_zero_based",10),("H_inclusive_ordinal",11)]:
  B=(Y+sigma*(M-D+H))%12
  outputs[mode]={"base_branch":BRANCHES[B],"by_nayin_source":{}}
  for src in ("year","month","day","hour"):
   N=nayin[src]["formula_code"]
   outputs[mode]["by_nayin_source"][src]={"N":N,"yellow":BRANCHES[(B+sigma*(N-1))%12],"black":BRANCHES[(B-sigma*(N-1))%12]}
 rate_paper=365.25/24;rate_sid=360.9856/24
 rotation={"paper_rate_deg_per_hour":rate_paper,"sidereal_rate_deg_per_hour":rate_sid,
 "rate_difference_deg_per_hour":rate_paper-rate_sid,"difference_after_14h_deg":14*(rate_paper-rate_sid),
 "paper_linear_result_lodestar_degree":3+14*rate_paper-211.4,
 "sidereal_linear_result_lodestar_degree":3+14*rate_sid-211.4,
 "warning":"Linear-rate audit only; a true ascendant requires local sidereal time, latitude and horizon/ecliptic intersection."}
 ephem={"status":"SKIPPED_optional_pyswisseph_missing"}
 try:
  import swisseph as swe
  bodies={"Sun":swe.SUN,"Moon":swe.MOON,"Mercury":swe.MERCURY,"Venus":swe.VENUS,"Mars":swe.MARS,"Jupiter":swe.JUPITER,"Saturn":swe.SATURN}
  refs={"Sun":280.7,"Moon":127.4,"Mercury":296.9,"Venus":255.6,"Mars":249.1,"Jupiter":116.5,"Saturn":43.1}
  jd_jst=swe.julday(1706,1,1,11.0,swe.GREG_CAL)
  lon=135.7681;ut_lmt=20-lon/15;jd_lmt=swe.julday(1706,1,1,ut_lmt,swe.GREG_CAL)
  positions={};lmt_delta={}
  for name,body in bodies.items():
   xx,_=swe.calc_ut(jd_jst,body,swe.FLG_MOSEPH|swe.FLG_SPEED)
   yy,_=swe.calc_ut(jd_lmt,body,swe.FLG_MOSEPH|swe.FLG_SPEED)
   positions[name]={"longitude":xx[0],"latitude":xx[1],"published_JPL_DE431_longitude":refs[name],"longitude_delta":xx[0]-refs[name]}
   lmt_delta[name]=yy[0]-xx[0]
  ephem={"status":"PASS","engine":"Swiss Ephemeris Moshier","version":swe.version,
  "time_convention":"20:00 JST (UTC+9), modern reproduction convention only","julian_day_ut":jd_jst,
  "positions":positions,"kyoto_LMT_sensitivity_longitude_deltas":lmt_delta,
  "max_abs_JST_vs_Kyoto_LMT_delta_deg":max(abs(v) for v in lmt_delta.values()),
  "moon_latitude_deg":positions["Moon"]["latitude"],
  "all_longitudes_within_0_1deg_of_published_table":all(abs(v["longitude_delta"])<0.1 for v in positions.values())}
  assert ephem["all_longitudes_within_0_1deg_of_published_table"]
  assert ephem["max_abs_JST_vs_Kyoto_LMT_delta_deg"]<0.03
 except ImportError: pass
 metrics={"status":"PASS","case_id":"JP1706-C002","birth_record":"宝永2年11月17日、1706-01-01、戌时（约20:00）",
 "gregorian_jdn":jdn,"day_cycle_index":day_idx,"pillars":pillars,"sexagenary_indices":idx,"nayin":nayin,
 "five_tiger_check":"乙年戊寅起，子月为戊子","five_rat_check":"丁日庚子起，戌时为庚戌",
 "formula_outputs":outputs,"chart_recorded":{"ascendant_mansion":"柳宿5度","ascendant_palace":"午","moon_mansion":"柳宿3度","moon_western_degree_recorded":129.0,"sun_mansion":"斗宿3度","sun_western_degree_recorded":280.7},
 "rotation_rate_audit":rotation,"ephemeris_reproduction":ephem,
 "limits":["Anonymous horoscope record, not independently verified birth certificate.","Document creation date and subject birthplace unknown.",
 "No explicit computed natal yellow/black branch; not a labeled positive or negative case.",
 "Four extras in the paper are interpolated from a later-year calendar.",
 "Hour-count origin in natal yellow/black formula unresolved.","365.25°/24h ascendant coefficient not validated."]}
 a.out.write_text(json.dumps(metrics,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
 print(json.dumps(metrics,ensure_ascii=False,indent=2))
if __name__=="__main__":main()
