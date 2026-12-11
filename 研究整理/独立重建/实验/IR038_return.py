import json, math
from fractions import Fraction as F
import swisseph as s
lon,lat=74.63,26.45 # modern Ajmer geographic proxy; no historical return location asserted
flags=s.FLG_MOSEPH|s.FLG_SPEED
s.set_sid_mode(s.SIDM_LAHIRI)
def jd(y,m,d,h): return s.julday(y,m,d,h,s.GREG_CAL)
def lat_ut(y,m,d,h): return s.lat_to_lmt(jd(y,m,d,h),lon)-lon/360
def ut_lat(t): return s.lmt_to_lat(t+lon/360,lon)
def fmt(t):
    y,m,d,h=s.revjul(ut_lat(t),s.GREG_CAL)
    return f'{y:04d}-{m:02d}-{d:02d} LAT {h:.6f}h'
def pos(t,body=s.SUN,sid=False): return s.calc_ut(t,body,flags|(s.FLG_SIDEREAL if sid else 0))[0][0]
def diff(a,b): return (a-b+180)%360-180
def root(guess,target,sid):
    lo,hi=guess-3,guess+3
    assert diff(pos(lo,sid=sid),target)<0<diff(pos(hi,sid=sid),target)
    for _ in range(48):
        m=(lo+hi)/2
        if diff(pos(m,sid=sid),target)<0: lo=m
        else: hi=m
    return (lo+hi)/2
birth=lat_ut(1616,7,2,19)
ancient=lat_ut(1648,7,3,1+41/60)
editor=lat_ut(1648,7,3,10+1/60)
constant=F(365)+F(15,60)+F(31,3600)+F(30,216000)
# 32 completed years = entering year 33. Exact constant in days.
mean=birth+float(32*constant)
# Also compare arithmetic in source's local apparent-clock convention, independent of modern equation of time.
mean_lat=jd(1616,7,2,19)+float(32*constant)
old_lat=jd(1648,7,3,1+41/60)
trop=root(mean,pos(birth),False); sid=root(mean,pos(birth,sid=True),True)
# Same-date birthday at same apparent hour is only a Gregorian proxy, not a Chinese calendar claim.
civil=lat_ut(1648,7,2,19)
def row(t):
    phase=(pos(t,s.MOON)-pos(t))%360
    return {'ut_jd':t,'local_apparent':fmt(t),'relative_to_source_h':(t-ancient)*24,'solar_tropical_residual_arcmin':diff(pos(t),pos(birth))*60,'solar_sidereal_residual_arcmin':diff(pos(t,sid=True),pos(birth,sid=True))*60,'tithi':int(phase/12)+1,'phase_deg':phase,'asc_tropical_deg':s.houses_ex(t,lat,lon,b'P')[1][0]}
# Source true Sun and monthly correction (arcseconds); no fit to modern root.
natal=2*30*3600+22*3600+48*60+32
annual=2*30*3600+22*3600+48*60+38
monthly=3*30*3600+20*3600+24*60+57
monthly_second_reading=3*30*3600+20*3600+54*60+57
target=natal+30*3600
motion=57*60+17
printed_delta=6815
month_days=F(printed_delta,motion)
literal_days=F(target-monthly,motion)
recorded=F(1)+F(58,60)+F(58,3600)
assert target-monthly==8615 and target-monthly-printed_delta==1800
assert abs(float(month_days-recorded))*86400<5
assert target-monthly_second_reading==printed_delta
assert annual-natal==6
assert (18+32*11+32//16-1)%30+1==12
assert abs((mean_lat-old_lat)*86400-132)<0.01
assert abs(diff(pos(trop),pos(birth)))<1e-6
assert abs(diff(pos(sid,sid=True),pos(birth,sid=True)))<1e-6
assert abs(sid-trop)>0.1
result={'version':s.version,'inputs':{'birth_LAT':'1616-07-02 19:00 Gregorian (editor)','return_LAT':'1648-07-03 01:41 Gregorian (editor)','loc_proxy':[lon,lat],'sidereal_model':'Lahiri modern proxy','years_elapsed':32},'constant_days':float(constant),'elapsed_days':float(32*constant),'source_mean_clock_error_seconds':(mean_lat-old_lat)*86400,'native_sun_difference_arcsec':annual-natal,'native_tithi_estimate':12,'native_second_month':{'literal_delta_arcsec':target-monthly,'printed_delta_arcsec':printed_delta,'sanskrit_second_reading_delta_arcsec':target-monthly_second_reading,'literal_days':float(literal_days),'literal_minus_printed_hours':float(literal_days-month_days)*24,'daily_motion_arcsec':motion,'days':float(month_days),'recorded_days':float(recorded),'residual_seconds':float(month_days-recorded)*86400},'rows':{k:row(t) for k,t in [('birth',birth),('source_return',ancient),('constant_UT',mean),('civil_Gregorian_proxy',civil),('tropical_return',trop),('sidereal_return',sid),('editor_modern',editor)]},'assertions':9}
print(json.dumps(result,ensure_ascii=False,indent=2))
