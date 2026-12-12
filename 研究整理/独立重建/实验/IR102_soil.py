from datetime import datetime as D, timedelta as T
import json
import swisseph as s
Y=365+ (5*3600+48*60+50)/86400
# NAOJ 1873 comparison: all in Tokyo mean solar time; published solar calendar column.
rows=[('冬',285,'01-05 14:26','01-17 09:09','02-04 02:09','01-17 09:04'),('春',15,'04-05 02:23','04-17 08:17','05-05 20:37','04-17 08:26'),('夏',105,'07-07 12:10','07-20 02:11','08-07 21:47','07-20 02:14'),('秋',195,'10-08 14:46','10-20 17:04','11-07 17:03','10-20 17:00')]
def dt(x): return D.strptime('1873-'+x,'%Y-%m-%d %H:%M')
def iso(x):return x.isoformat(sep=' ',timespec='seconds')
# UT converted from Tokyo mean solar time, not JST
zone=T(hours=9,minutes=19,seconds=1)
def jd(x):
    u=x-zone
    return s.julday(u.year,u.month,u.day,u.hour+u.minute/60+u.second/3600,s.GREG_CAL)
def longitude(x): return s.calc_ut(jd(x),s.SUN,s.FLG_MOSEPH)[0][0]
def root(target,around):
    lo,hi=jd(around-T(days=2)),jd(around+T(days=2))
    for _ in range(45):
        mid=(lo+hi)/2
        if (s.calc_ut(mid,s.SUN,s.FLG_MOSEPH)[0][0]-target+180)%360-180 < 0:lo=mid
        else:hi=mid
    return around+T(days=(lo+hi)/2-jd(around))
results=[]
for season,l,a,b,c,modern in rows:
    a,b,c,modern=map(dt,(a,b,c,modern))
    preds={'fixed12':a+T(days=12),'Y_over_30':a+T(days=Y/30),'fixed18_before':c-T(days=18),'Y_over_20_before':c-T(days=Y/20),'relative_40pct':a+(c-a)*0.4,'angular_moshier':root(l+12,b)}
    results.append({'season':season,'jie':iso(a),'soil':iso(b),'next_jie':iso(c),'elapsed_days':(b-a).total_seconds()/86400,'remaining_days':(c-b).total_seconds()/86400,'predictions':{k:{'time':iso(v),'error_minutes':round((v-b).total_seconds()/60,3),'day_match':v.date()==b.date()} for k,v in preds.items()},'NAOJ_modern_error_minutes':(modern-b).total_seconds()/60,'longitude_at_printed_soil':round(longitude(b),6)})
# secondary transcription, date intervals. 1660 'mo' is explicitly recorded in autumn before soil; summer after soil.
older=[(1660,'春',12,0,18,0),(1660,'夏',12,0,19,1),(1660,'秋',13,1,18,0),(1660,'冬',12,0,None,None),(1822,'春',12,0,19,0),(1822,'夏',12,0,18,0),(1822,'秋',12,0,18,0),(1822,'冬',12,0,19,0),(1866,'春',12,0,19,0),(1866,'夏',12,0,20,0),(1866,'秋',13,0,18,0),(1866,'冬',12,0,17,0)]
old=[dict(year=y,season=q,calendar_day_offset=a,excluded_days_before=b,normalized_offset=a-b,remaining_calendar_days=c,remaining_normalized_days=None if c is None else c-d) for y,q,a,b,c,d in older]
assert all(x['normalized_offset']==12 for x in old if x['year']==1660)
assert all(x['remaining_normalized_days']==18 for x in old if x['year']==1660 and x['remaining_normalized_days'] is not None)
summary={k:{'date_matches':sum(r['predictions'][k]['day_match'] for r in results),'mae_minutes':round(sum(abs(r['predictions'][k]['error_minutes']) for r in results)/4,3)} for k in preds}
assert summary['angular_moshier']['mae_minutes']<10
print(json.dumps(dict(scope='source-transcribed 1873 times and secondary 1660/1822/1866 date offsets; not historical ephemeris reimplementation',Y=Y,version=s.version,rows=results,summary=summary,older=old),ensure_ascii=False,indent=2))
