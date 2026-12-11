import json, math
import swisseph as s
from fractions import Fraction as F
# Hayanaratna 7.1: printed Mercury duration, solar and civil. The source chart is anonymous.
arc=F(29)+F(22,60)+F(6,3600)
civil_print=F(29)+F(47,60)+F(50,3600)
year=F(365)+F(15,60)+F(31,3600)+F(30,216000)
speed=F(59*60+8,3600)
# Source time arithmetic, sexagesimal angular seconds and pala kept separately.
solar0=(3*30+9)*3600+36*60+59
solar_gate=solar0+arc*3600
week_pala=(6*3600+5*60+36)+civil_print*3600
# Umar II.6.1 printed gaps and editor's emendation of 13 -> 12.
gaps=[19,9,4,8,13,3]; edited=[19,9,4,8,12,3]
# II.6.2 initial four intervals only: later text explicitly ambiguous about crossing the year boundary.
greater=[4,5,3,3]
# Greek original example: Aries to Gemini, longest day 14h, assume historical epsilon proxy.
eps=math.radians(23.85)
phi=math.atan(math.sin(math.radians(15))/math.tan(eps))
def eq(l):
    l=math.radians(l)
    return math.degrees(math.atan2(math.sin(l)*math.cos(eps),math.cos(l))),math.asin(math.sin(eps)*math.sin(l))
def dirs(a,b,p):
    r1,d1=eq(a);r2,d2=eq(b)
    q=lambda d:math.degrees(math.asin(math.tan(p)*math.tan(d)))
    ad=q(d2)-q(d1);ra=r2-r1
    return [ra-ad,ra,ra+ad,ra+ad/2]
greek=dirs(0,60,phi)
# Modern sidereal/tropical Sun: common synthetic clock test, using archived IR038 annual time.
s.set_sid_mode(s.SIDM_LAHIRI)
flags=s.FLG_MOSEPH
anchor=2323163.3651708844 # archived IR038 source-return UT JD; not the date of the 7.1 example

def sun(t,sid): return s.calc_ut(t,s.SUN,flags|(s.FLG_SIDEREAL if sid else 0))[0][0]
def solve(t,d,sid):
    a=sun(t,sid)
    lo=t;hi=t+d*1.1+2
    phase=lambda u:(sun(u,sid)-a)%360
    assert phase(hi)>d
    for _ in range(42):
        mid=(lo+hi)/2
        if phase(mid)<d:lo=mid
        else:hi=mid
    return (lo+hi)/2
opposite=solve(anchor,180,True)
rows=[]
for name,t in [('IR038_time_proxy',anchor),('opposite_solar_phase_control',opposite)]:
    for sid in [False,True]:
        actual=solve(t,float(arc),sid)-t
        rows.append(dict(start=name,ut_jd=t,coordinate='sidereal_Lahiri' if sid else 'tropical',sun_deg=sun(t,sid),elapsed_days=actual,minus_printed_civil_hours=(actual-float(civil_print))*24,minus_umar_mean_hours=(actual-float(arc/speed))*24))
assert solar_gate==128*3600+59*60+5
assert week_pala==35*3600+53*60+26
assert sum(gaps)==56 and sum(edited)==55
assert [12*g for g in greater]==[48,60,36,36]
assert F(30*12)/speed==F(360)/speed
assert [46,58,70,64]==[46,58,70,(58+70)//2]
assert max(abs(x-y) for x,y in zip(greek,[46,58,70,64]))<1.5
assert abs((greek[0]+greek[2])/2-greek[1])<1e-10
assert dirs(0,60,0)[0]==dirs(0,60,0)[2]
assert rows[1]['minus_printed_civil_hours']>0>rows[3]['minus_printed_civil_hours']
result=dict(scope='historical source arithmetic + conditional geometry + synthetic common-time test, not a recovered historical chart',version=s.version,india=dict(solar_arc_deg=float(arc),solar_gate_deg=float(solar_gate/3600),civil_print_days=float(civil_print),civil_from_year_days=float(arc*year/360),week_total_pala=int(week_pala),weekday_mod7=int(week_pala//3600%7)),umar=dict(mean_speed_deg_day=float(speed),year_from_speed_days=float(360/speed),year_minus_indian_civil_days=float(360/speed-year),gaps_print=gaps,gaps_edited=edited,printed_total_days=sum(gaps),edited_total_days=sum(edited),span_degrees=55,first_19_mean_days=float(19/speed),greater_gaps=greater,greater_print_days=[12*g for g in greater],greater_mean_days=[float(12*g/speed) for g in greater]),greek=dict(epsilon_deg=23.85,latitude_proxy_deg=math.degrees(phi),source=[46,58,70,64],geometry=greek,equator=dirs(0,60,0)),clock_test=rows,assertions=10)
print(json.dumps(result,ensure_ascii=False,indent=2))
