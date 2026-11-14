#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J137 independent REAL-MOON negative control, not ancient original read.
Takesako 2020 p9 first 15 reconstructed longitudes: manuscript plus
MODERN rebuilt mansion bases. J134 next 14 are SEALED MODEL FORECASTS,
not ancient observations; do not fit to modern data.
Requires pip install pyswisseph; uses built-in Moshier Moon.
All daily motions converted from 360-degree sky to 365.25 Chinese-degree.
"""
import json,math,statistics
try:import swisseph as sw
except ImportError as e:raise RuntimeError('pip install pyswisseph') from e
A0=['332.0368','345.5629','358.8943','6.7443','19.6129',
'32.2500','44.6557','56.8300','68.7729','80.6243',
'92.6957','104.9985','117.5327','130.2981','143.2957']
# Copy of J134 SHA 85da0f5 locked conditional predictions. No edits.
FROZEN=['156.524329','169.984329','183.675757','197.598614',
'211.752900','226.138614','240.755757','255.604329',
'270.452900','285.070043','299.455757','313.610043',
'327.532900','341.224329']
A={d:float(x) for d,x in enumerate(A0,1)}
A.update({d:float(x) for d,x in enumerate(FROZEN,16)})
assert len(A)==29 and A[1]==332.0368 and A[15]==143.2957
assert A[16]==156.524329 and A[29]==341.224329
FIRST_JD=sw.julday(1497,2,3,0,sw.JUL_CAL)
def moon(d,h,eq):
 flags=sw.FLG_MOSEPH|(sw.FLG_EQUATORIAL if eq else 0)
 xx,ret=sw.calc_ut(FIRST_JD+d-1+h/24,sw.MOON,flags)
 assert ret&sw.FLG_MOSEPH
 return xx[0]
def speed(d,h,eq):return (moon(d,h,eq)-moon(d-1,h,eq))%360*(365.25/360)
def rms(seq):return math.sqrt(statistics.mean(x*x for x in seq))
def elongation(cal):
 jd=sw.julday(1497,2,3,0,cal)
 mm=sw.calc_ut(jd,sw.MOON,sw.FLG_MOSEPH)[0][0]
 ss=sw.calc_ut(jd,sw.SUN,sw.FLG_MOSEPH)[0][0]
 return (mm-ss+180)%360-180

def run():
 assert len(A0)==15 and len(FROZEN)==14
 b={d:(A[d]-A[d-1])%365.25 for d in range(2,30)}
 assert abs(b[2]-13.5261)<1e-8 and abs(b[10]-11.8514)<1e-8
 assert abs(b[17]-13.46)<1e-5 and abs(b[29]-13.691429)<1e-5
 details={}
 for eq,label in [(False,'ecliptic'),(True,'equatorial_RA')]:
  for hour in (0,-9):
   key=label+('_UTC0' if hour==0 else '_UT_minus9_approx_local_midnight')
   full={d:speed(d,hour,eq) for d in range(2,30)}
   before=[b[d]-full[d] for d in range(2,16)]
   after=[b[d]-full[d] for d in range(16,30)]
   lag_scores={lag:rms([b[d]-speed(d+lag,hour,eq) for d in range(2,16)])
               for lag in range(-14,15)}
   lag=min(lag_scores,key=lag_scores.get)
   details[key]={
     'published_14_actual_paper_daily_speeds_rmse':rms(before),
     'J134_future_14_FROZEN_MODEL_speeds_rmse_not_manuscript':rms(after),
     'phase_diagnostic_best_ILLEGAL_day_shift':lag,
     'phase_diagnostic_best_shift_rmse':lag_scores[lag],
     'data_day2_to15':[{'day':d,'Takesako_reconstructed_old':round(b[d],6),
                        'physical_moon':round(full[d],6),'difference':round(before[d-2],6)}
                        for d in range(2,16)]}
 assert 1.63<details['ecliptic_UT_minus9_approx_local_midnight']['published_14_actual_paper_daily_speeds_rmse']<1.65
 assert 1.70<details['ecliptic_UTC0']['published_14_actual_paper_daily_speeds_rmse']<1.72
 assert 2.11<details['equatorial_RA_UT_minus9_approx_local_midnight']['published_14_actual_paper_daily_speeds_rmse']<2.13
 j=elongation(sw.JUL_CAL);g=elongation(sw.GREG_CAL)
 assert 5<j<7 and -97<g<-94
 cumulative={}
 for hour in (0,-9):
  physical=(moon(15,hour,False)-moon(1,hour,False))%360*365.25/360
  paper=(A[15]-A[1])%365.25
  cumulative[str(hour)]={'ancient_15day_longitude_change':paper,
                         'modern_15day_longitude_change':physical,
                         'old_minus_modern':paper-physical}
 assert -13<cumulative['0']['old_minus_modern']<-12
 assert -12<cumulative['-9']['old_minus_modern']<-10
 elapsed=sw.julday(1497,1,1,0,sw.JUL_CAL)-sw.julday(660,1,1,0,sw.JUL_CAL)
 assert elapsed==305715
 Treal=27.554551
 ta=248/9;tb=27.55440
 driftA=(elapsed/ta)*(ta-Treal)
 driftB=(elapsed/tb)*(tb-Treal)
 assert 11<driftA<12 and -2<driftB<-1
 return {'research':'J137_REAL_SKY_SPEED_NEGATIVE_CONTROL',
  'executed_swisseph':sw.version,'modern_backend':'MOSEPH_1497_Julian_geocentric',
  'published_daily_motion_cases':14,'ancient_new_holdout_cases':0,
  'historical_speed_data_is_reconstructed_mansion_baselines':True,
  'frozen_J134_ancient_unobserved_days16_29':14,
  'civil_day1_Julian':'1497-02-03',
  'calendar_zero_point_control_sun_moon_elongation_deg':{
     'Julian_Feb3':j,'same_digits_Gregorian_Feb3':g},
  'full_day1_to15_relative_position_change':cumulative,
  'coordinate_and_time_controls':details,
  'conditional_837year_anomaly_phase_sensitivity':{
     'elapsed_Julian_days_between_660Jan1_and_1497Jan1':elapsed,
     'modern_mean_anomalistic_period_days':Treal,
     'if_248_limits_over_9_is_unrephased_lunar_period_days':ta,
     'conditional_lag_days_A':driftA,
     'J127_independent_nearpoint_period_days':tb,
     'conditional_lead_days_B':driftB,
     'historical_phase_reset_known':False},
  'no_claim':'Neither original 1497 days16-29 validation nor historical adoption/lineage proved; epoch drift only conditional.',
  'remote_CI':'NOT_RUN'}
if __name__=='__main__':print(json.dumps(run(),ensure_ascii=False,indent=2))
