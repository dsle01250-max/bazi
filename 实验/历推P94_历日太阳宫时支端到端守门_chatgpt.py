#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P94 source-gated date -> solar longitude -> branch/hour -> P93 palace.

Ancient astrological chart pipeline RESEARCH HARNESS, not a validated natal
chart calculator. Date is a calendrical numeric label (Julian or proleptic
Gregorian); LMT and UTC are separate. True tropical longitude by optional
Swiss Ephemeris (Moshier), never silently encoded as an ancient Earth branch.
The four-way result uses civil day, UT instant, hypothetical old day boundary,
and an optional frozen ancient accumulated-day epoch separately.

Python 3 stdlib tests do not require pyswisseph; astronomical tests are
skipped if it is missing. P93 must be in the same repository directory.
"""
import importlib.util
import json
import math
import sys
import unittest
from pathlib import Path

BRANCH = '子丑寅卯辰巳午未申酉戌亥'
STEMS='甲乙丙丁戊己庚辛壬癸'
WEEK='月火水木金土日'
P93_NAME='历推P93_安命宫度证据守门接口_chatgpt.py'


def p93_module():
    script=Path(__file__).with_name(P93_NAME)
    if not script.is_file():
        raise FileNotFoundError('P93 source file must exist next to P94 in 实验/')
    spec=importlib.util.spec_from_file_location('p93_source_guarded',str(script))
    if spec is None or spec.loader is None:
        raise RuntimeError('unable to load P93 source module')
    mod=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def cal_jdn(y,m,d,calendar):
    """Validate positive CE year/date and compute midnight JDN independently.

    Gregorian is explicitly PROLEPTIC; no historic calendar-adoption inference.
    Formula is arithmetic, independent of astronomical backend.
    """
    if calendar not in ('julian','proleptic_gregorian'):
        raise ValueError('calendar must be julian or proleptic_gregorian')
    if any(type(x) is not int for x in (y,m,d)) or not (1<=y<=9999 and 1<=m<=12):
        raise ValueError('positive CE year and integer month/day required')
    leap=(y%4==0) if calendar=='julian' else ((y%4==0 and y%100!=0) or y%400==0)
    month_lengths=[31,29 if leap else 28,31,30,31,30,31,31,30,31,30,31]
    if not (1<=d<=month_lengths[m-1]):
        raise ValueError('invalid day of month in selected calendar')
    a=(14-m)//12
    yy=y+4800-a
    mm=m+12*a-3
    j=d+(153*mm+2)//5+365*yy+yy//4-32083
    if calendar=='proleptic_gregorian':
        j += 38 - yy//100 + yy//400  # Julian constant -32083 vs Gregorian -32045
    return j


def ganzhi(jdn):
    i=(jdn+49)%60
    return STEMS[i%10]+BRANCH[i%12]


def time_reg(req):
    """UTC JD and local date registers. Longitude always east-positive."""
    if not isinstance(req,dict):
        return {'status':'MISSING_CIVIL_INPUT'}
    required=('year','month','day','hour','calendar','time_basis','longitude_east_deg')
    miss=[k for k in required if k not in req or req[k] is None]
    if miss:
        return {'status':'MISSING_CIVIL_INPUT','missing':miss}
    try:
        y,m,d=req['year'],req['month'],req['day']
        j=cal_jdn(y,m,d,req['calendar'])
        hour=float(req['hour']); lon=float(req['longitude_east_deg'])
        if not (math.isfinite(hour) and 0<=hour<24 and math.isfinite(lon) and -180<=lon<=180):
            raise ValueError('hour or longitude outside defined ranges')
        if req['time_basis'] not in ('LMT','UTC'):
            return {'status':'UNSUPPORTED_TIME_BASIS','reason':'LAT, JST and ancient variable hours need explicit external conversion'}
        jd_input=j-.5+hour/24
        if req['time_basis']=='LMT':
            jdut=jd_input-lon/360
            jdlocal=jd_input
            localhour=hour
        else:
            jdut=jd_input
            jdlocal=jdut+lon/360
            localhour=(hour+lon/15)%24
        localjdn=math.floor(jdlocal+.5)
        utjdn=math.floor(jdut+.5)
        return {'status':'REGISTERED','calendar':req['calendar'],
                'time_basis':req['time_basis'], 'longitude_east_deg':lon,
                'jd_ut':jdut,'jdn_local':localjdn,'jdn_ut_day':utjdn,
                'local_hour':localhour,
                'local_civil_ganzhi':ganzhi(localjdn),
                'local_civil_weekday':WEEK[localjdn%7]}
    except (ValueError,TypeError,KeyError,OverflowError) as err:
        return {'status':'INVALID_CIVIL_INPUT','reason':str(err)}


def optional_old_day(reg, model):
    """Ancient cutoff is hypothesis, never equated with weekday by default."""
    if model is None:
        return {'status':'UNSPECIFIED_TRADITIONAL_DAY_BOUNDARY'}
    if reg['status']!='REGISTERED':
        return {'status':'CANNOT_EVALUATE_DAY_BOUNDARY'}
    try:
        cutoff=float(model['cutoff_local_hour'])
        if not (math.isfinite(cutoff) and 0<=cutoff<24):
            raise ValueError('cutoff must be in [0,24)')
        if not model.get('hypothesis_id'):
            raise ValueError('source/hypothesis_id required')
        historical_jdn=reg['jdn_local'] - int(reg['local_hour']<cutoff)
        return {'status':'HYPOTHETICAL_BOUNDARY','hypothesis_id':model['hypothesis_id'],
                'jdn_label':historical_jdn,'ganzhi_label':ganzhi(historical_jdn),
                'cutoff_local_hour':cutoff}
    except (KeyError,TypeError,ValueError) as err:
        return {'status':'INVALID_DAY_BOUNDARY_MODEL','reason':str(err)}


def optional_accumulation(reg,model):
    if model is None:
        return {'status':'UNSPECIFIED_ANCIENT_EPOCH'}
    if reg['status']!='REGISTERED':
        return {'status':'CANNOT_EVALUATE_ANCIENT_EPOCH'}
    if type(model.get('zero_jdn')) is not int or not model.get('model_id'):
        return {'status':'INVALID_EPOCH','reason':'integer zero_jdn and model_id mandatory'}
    return {'status':'CONDITIONAL_EPOCH', 'model_id':model['model_id'],
            'accumulated_day':reg['jdn_local']-model['zero_jdn'],
            'basis':'LOCAL_CIVIL_JDN_NOT_UTC_DAY_OR_OLD_DAY_LABEL'}


def reference_sun(jdut):
    try:
        import swisseph as swe
    except ImportError:
        return {'status':'ASTRONOMY_BACKEND_UNAVAILABLE'}
    try:
        v,ret=swe.calc_ut(jdut,swe.SUN,swe.FLG_MOSEPH)
        if not (0<=v[0]<360):
            raise ValueError('unexpected solar longitude')
        return {'status':'MODERN_TROPICAL_REFERENCE','longitude_deg':v[0],
                'frame':'tropical_ecliptic_of_date','backend':'pyswisseph '+swe.version,
                'ephemeris':'Moshier (FLG_MOSEPH)',
                'not_historical_solar_palace':True}
    except Exception as e:
        return {'status':'ASTRONOMY_CALC_FAILED','reason':str(e)}


def optional_modern_asc(reg,civil):
    """True geometric ascendant is a modern *reference*, not historical natal rule."""
    if reg['status'] != 'REGISTERED':
        return {'status':'NO_VALID_UTC_INSTANT'}
    if not isinstance(civil,dict) or 'latitude_north_deg' not in civil or not civil.get('site_model_id'):
        return {'status':'UNSPECIFIED_LATITUDE_OR_SITE_PROVENANCE'}
    try:
        lat=float(civil['latitude_north_deg'])
        if not (math.isfinite(lat) and -90<lat<90):
            return {'status':'INVALID_LATITUDE'}
        import swisseph as swe
        asc=swe.houses_ex(reg['jd_ut'],lat,reg['longitude_east_deg'])[1][0]
        return {'status':'MODERN_GEOMETRIC_REFERENCE_ONLY','asc_deg':asc,
                'site_model_id':civil['site_model_id'],
                'not_historical_natal_chooser':True}
    except ImportError:
        return {'status':'ASTRONOMY_BACKEND_UNAVAILABLE'}
    except Exception as err:
        return {'status':'ASC_REFERENCE_CALC_FAILED','reason':str(err)}


def encode_solar_branch(sun,encoder):
    if encoder is None:
        return {'status':'MISSING_HISTORICAL_SOLAR_ALIGNMENT'}
    if not isinstance(encoder,dict):
        return {'status':'INVALID_SOLAR_ALIGNMENT'}
    if encoder.get('mode')=='documented_palace':
        branch=encoder.get('branch')
        if branch not in BRANCH or not encoder.get('witness'):
            return {'status':'INCOMPLETE_DOCUMENTED_PALACE'}
        return {'status':'SOURCE_ATTESTED_BRANCH_UNVERIFIED_ORIGINAL','branch':branch,
                'witness':encoder['witness']}
    if encoder.get('mode')!='equal_30_hypothesis':
        return {'status':'UNSUPPORTED_SOLAR_ALIGNMENT'}
    if sun.get('status')!='MODERN_TROPICAL_REFERENCE':
        return {'status':'SOLAR_LONGITUDE_REQUIRED'}
    if encoder.get('frame')!='tropical_ecliptic_of_date':
        return {'status':'FRAME_MISMATCH','reason':'cannot interpret tropical longitude under sidereal or old lunar-mansion boundaries'}
    if not encoder.get('hypothesis_id') or encoder.get('origin_branch') not in BRANCH:
        return {'status':'INCOMPLETE_HYPOTHESIS'}
    if encoder.get('direction') not in ('increasing','decreasing'):
        return {'status':'UNKNOWN_BRANCH_DIRECTION'}
    try:
        zero=float(encoder['origin_deg'])
        if not math.isfinite(zero):raise ValueError('not finite')
    except (TypeError,ValueError,KeyError):
        return {'status':'INVALID_SOLAR_ZERO'}
    angle=sun['longitude_deg']
    if encoder['direction']=='increasing':delta=(angle-zero)%360
    else:delta=(zero-angle)%360
    step=int(delta//30)
    b=BRANCH[(BRANCH.index(encoder['origin_branch'])+step)%12]
    return {'status':'CONDITIONAL_EQUAL_30_ENCODING','branch':b,
            'origin_deg':zero,'direction':encoder['direction'],
            'model_id':encoder['hypothesis_id'],'step':step,
            'not_historically_attested':True}


def encode_birth_hour(reg,policy):
    if policy is None:
        return {'status':'MISSING_HISTORICAL_HOUR_POLICY'}
    if not isinstance(policy,dict):return {'status':'INVALID_HOUR_POLICY'}
    if policy.get('mode')=='documented_branch':
        b=policy.get('branch')
        if b not in BRANCH or not policy.get('witness'):
            return {'status':'INCOMPLETE_DOCUMENTED_HOUR'}
        return {'status':'SOURCE_ATTESTED_HOUR_UNVERIFIED_ORIGINAL','branch':b,
                'witness':policy['witness']}
    if policy.get('mode')!='uniform_zi_at_23_lmt':
        return {'status':'UNSUPPORTED_HOUR_POLICY'}
    if reg.get('status')!='REGISTERED':return {'status':'TIME_REGISTER_REQUIRED'}
    return {'status':'CONDITIONAL_UNIFORM_HOUR','branch':BRANCH[int((reg['local_hour']+1)//2)%12],
            'hour_basis':'local_mean_solar_time','not_documented_historical_rule':True}


def pipeline(request):
    """Endpoint joins only source-explicit interfaces; never automatic E3 PASS."""
    civil=time_reg(request.get('civil'))
    old=optional_old_day(civil,request.get('old_day_boundary'))
    epoch=optional_accumulation(civil,request.get('ancient_epoch'))
    sun=reference_sun(civil['jd_ut']) if civil['status']=='REGISTERED' else {'status':'NO_VALID_UTC_INSTANT'}
    solar=encode_solar_branch(sun,request.get('solar_encoding'))
    hour=encode_birth_hour(civil,request.get('birth_hour_policy'))
    payload={'status':'PARTIAL','civil_register':civil,'traditional_day_register':old,
             'ancient_accumulation_register':epoch,'modern_sun_reference':sun,
             'modern_asc_reference':optional_modern_asc(civil,request.get('civil')),
             'holdout_qualification':({'status':'NOT_SUBMITTED'} if request.get('holdout_record') is None
                 else p93_module().e3_gate(request['holdout_record'])),
             'solar_palace_encoding':solar,'hour_encoding':hour,
             'birth_palace':{'status':'UNRESOLVED_REQUIRED_INPUT'},
             'birth_degree':{'status':'UNRESOLVED_REQUIRED_INPUT'}}
    if not solar.get('branch') or not hour.get('branch'):
        return payload
    p93=p93_module()
    m=p93.palace_count(solar['branch'],hour['branch'])
    payload['birth_palace']=m
    if request.get('solar_lodge') is None:
        payload['birth_degree']={'status':'MISSING_HISTORICAL_SOLAR_LODGE',
             'reason':'modern tropical sun longitude is not old 宿度 without an epoch-matched lunar-mansion boundary table'}
        return payload
    src=request['solar_lodge']
    if not isinstance(src,dict) or not all(src.get(k) is not None for k in ('lodge','degree','frame','epoch_id','witness')):
        payload['birth_degree']={'status':'INCOMPLETE_SOLAR_LODGE_PROVENANCE'}
        return payload
    dm=p93.degree_map(solar['branch'],src['lodge'],src['degree'],hour['branch'],mode=request.get('degree_mode'))
    dm['source_lodge_provenance']={k:src[k] for k in ('frame','epoch_id','witness')}
    payload['birth_degree']=dm
    return payload


EX1113={'civil':{'year':1113,'month':1,'day':15,'hour':2,
                'calendar':'julian','time_basis':'LMT','longitude_east_deg':135.75,
                'latitude_north_deg':35.0,'site_model_id':'hypothetical_HeianKyo_not_documented_birthplace'},
        'old_day_boundary':{'cutoff_local_hour':3,'hypothesis_id':'P86 conditional 03 (not proven)'},
        'ancient_epoch':{'zero_jdn':1962168,'model_id':'P86/J95 Futian 660 conditional'},
        'birth_hour_policy':{'mode':'uniform_zi_at_23_lmt'}}
EX1268={'civil':{'year':1268,'month':8,'day':6,'hour':22,
                'calendar':'julian','time_basis':'LMT','longitude_east_deg':135.75,
                'latitude_north_deg':35.0,'site_model_id':'hypothetical_HeianKyo_not_documented_birthplace'},
        'ancient_epoch':{'zero_jdn':1962168,'model_id':'P86/J95 Futian 660 conditional'},
        'birth_hour_policy':{'mode':'uniform_zi_at_23_lmt'}}

class Regression(unittest.TestCase):
    def test_julian_calendar_jdn(self):
        self.assertEqual(cal_jdn(1113,1,15,'julian'),2127596)
        self.assertEqual(cal_jdn(1268,8,6,'julian'),2184413)
        self.assertEqual(cal_jdn(660,2,15,'julian'),1962168)
    def test_gregorian_same_label_is_seven_days_earlier(self):
        j=cal_jdn(1113,1,15,'julian');g=cal_jdn(1113,1,15,'proleptic_gregorian')
        self.assertEqual(j-g,7)
        self.assertEqual(j%7,g%7) # weekday phase is an insufficient calendar discriminator
        self.assertNotEqual(ganzhi(j),ganzhi(g))
    def test_invalid_calendar_fails_closed(self):
        with self.assertRaises(ValueError):cal_jdn(1700,2,29,'proleptic_gregorian')
        self.assertEqual(cal_jdn(1700,2,29,'julian'),2342042)
        self.assertEqual(time_reg(dict(EX1113['civil'],time_basis='JST'))['status'],'UNSUPPORTED_TIME_BASIS')
    def test_local_and_ut_day_can_differ(self):
        z=time_reg(EX1113['civil']);self.assertEqual(z['jdn_local'],2127596)
        self.assertEqual(z['jdn_ut_day'],2127595)
        self.assertAlmostEqual(z['jd_ut'],2127595.20625,places=7)
        self.assertEqual(z['local_civil_weekday'],'水')
        self.assertEqual(z['local_civil_ganzhi'],'己酉')
    def test_1268_local_ut_same_day(self):
        z=time_reg(EX1268['civil']);self.assertEqual(z['jdn_local'],2184413)
        self.assertEqual(z['jdn_ut_day'],2184413)
        self.assertAlmostEqual(z['jd_ut'],2184413.039583333,places=7)
    def test_old_day_is_separate(self):
        z=time_reg(EX1113['civil'])
        old=optional_old_day(z,EX1113['old_day_boundary'])
        self.assertEqual(old['ganzhi_label'],'戊申')
        self.assertEqual(z['local_civil_weekday'],'水')
        self.assertEqual(optional_old_day(z,None)['status'],'UNSPECIFIED_TRADITIONAL_DAY_BOUNDARY')
    def test_ancient_accumulation_separate(self):
        self.assertEqual(optional_accumulation(time_reg(EX1113['civil']),EX1113['ancient_epoch'])['accumulated_day'],165428)
        self.assertEqual(optional_accumulation(time_reg(EX1268['civil']),EX1268['ancient_epoch'])['accumulated_day'],222245)
    def test_equal_hour_branch_conditional(self):
        self.assertEqual(encode_birth_hour(time_reg(EX1113['civil']),EX1113['birth_hour_policy'])['branch'],'丑')
        self.assertEqual(encode_birth_hour(time_reg(EX1268['civil']),EX1268['birth_hour_policy'])['branch'],'亥')
    def test_no_silent_solar_branch(self):
        x=pipeline(EX1113)
        self.assertEqual(x['solar_palace_encoding']['status'],'MISSING_HISTORICAL_SOLAR_ALIGNMENT')
        self.assertEqual(x['birth_palace']['status'],'UNRESOLVED_REQUIRED_INPUT')
    def test_bad_frame_rejected(self):
        sun={'status':'MODERN_TROPICAL_REFERENCE','longitude_deg':301.3}
        enc={'mode':'equal_30_hypothesis','origin_deg':300,'origin_branch':'子',
             'direction':'increasing','hypothesis_id':'hyp-example','frame':'lahiri_sidereal'}
        self.assertEqual(encode_solar_branch(sun,enc)['status'],'FRAME_MISMATCH')
    def test_documented_palace_can_feed_documented_hour(self):
        sample={'civil':EX1113['civil'],
         'solar_encoding':{'mode':'documented_palace','branch':'子','witness':'textual example, not astronomical inference'},
         'birth_hour_policy':{'mode':'documented_branch','branch':'酉','witness':'textual example'},
         'solar_lodge':{'lodge':'虚','degree':6,'frame':'historical_chi','epoch_id':'unspecified_test','witness':'book example'},
         'degree_mode':'next_column'}
        got=pipeline(sample)
        self.assertEqual(got['birth_palace']['palace'],'午')
        self.assertEqual(got['birth_degree']['degree'],{'lodge':'星','number':5})
        self.assertEqual(got['birth_degree']['historical_validation'],'NOT_ESTABLISHED')
    def test_missing_lodge_not_inferred_from_longitude(self):
        h=dict(EX1113)
        h['solar_encoding']={'mode':'documented_palace','branch':'子','witness':'hyp test only'}
        x=pipeline(h)
        self.assertEqual(x['birth_degree']['status'],'MISSING_HISTORICAL_SOLAR_LODGE')
    def test_history_e3_gate_stays_blocked(self):
        z=dict(EX1113)
        z['holdout_record']={'calendar_and_month_day':'ninth month day14',
             'original_natal_lodge_degree':'胃土十五度'}
        result=pipeline(z)
        self.assertEqual(result['holdout_qualification']['status'],'BLOCKED_E3')
        self.assertIn('independently_dated_year',result['holdout_qualification']['missing'])
    def test_geometric_asc_is_not_natal_palace(self):
        try:import swisseph
        except ImportError:self.skipTest('Swiss Ephemeris unavailable')
        x=pipeline(EX1113)
        self.assertEqual(x['modern_asc_reference']['status'],'MODERN_GEOMETRIC_REFERENCE_ONLY')
        self.assertAlmostEqual(x['modern_asc_reference']['asc_deg'],229.7506792037,places=2)
        self.assertEqual(x['birth_palace']['status'],'UNRESOLVED_REQUIRED_INPUT')

    def test_optional_swiss_reference_crosscheck(self):
        try:import swisseph as swe
        except ImportError:self.skipTest('Swiss Ephemeris unavailable')
        for req,solar_expected in [(EX1113,301.3086577806),(EX1268,141.0549561944)]:
            reg=time_reg(req['civil']); astro=reference_sun(reg['jd_ut'])
            self.assertEqual(astro['status'],'MODERN_TROPICAL_REFERENCE')
            self.assertAlmostEqual(astro['longitude_deg'],solar_expected,places=2)
            n=swe.julday(req['civil']['year'],req['civil']['month'],req['civil']['day'],req['civil']['hour']-135.75/15,swe.JUL_CAL)
            self.assertAlmostEqual(n,reg['jd_ut'],places=7)
    def test_synthetic_modern_30deg_is_conditional_only(self):
        try:import swisseph
        except ImportError:self.skipTest('Swiss Ephemeris unavailable')
        h=dict(EX1113);h['solar_encoding']={'mode':'equal_30_hypothesis','origin_deg':300,'origin_branch':'子',
               'direction':'increasing','hypothesis_id':'not historical','frame':'tropical_ecliptic_of_date'}
        a=pipeline(h)
        self.assertEqual(a['solar_palace_encoding']['status'],'CONDITIONAL_EQUAL_30_ENCODING')
        self.assertEqual(a['solar_palace_encoding']['branch'],'子')
        self.assertEqual(a['birth_palace']['palace'],'寅')
        self.assertEqual(a['birth_degree']['status'],'MISSING_HISTORICAL_SOLAR_LODGE')
    def test_utc_lmt_physical_instant_agree(self):
        z=time_reg(EX1113['civil'])
        equivalent={'year':1113,'month':1,'day':14,'hour':16.95,'calendar':'julian',
                    'time_basis':'UTC','longitude_east_deg':135.75}
        w=time_reg(equivalent)
        self.assertAlmostEqual(w['jd_ut'],z['jd_ut'],places=7)
        self.assertEqual(w['jdn_local'],z['jdn_local'])
        self.assertAlmostEqual(w['local_hour'],z['local_hour'],places=5)


def demo():
    examples=[('1113 no ancient solar branch',EX1113),('1268 no ancient solar branch',EX1268)]
    for title,x in examples:
        y=pipeline(x)
        print(json.dumps({'sample':title,'civil':y['civil_register'],
             'old_day':y['traditional_day_register'],
             'ancient_d':y['ancient_accumulation_register'],
             'solar':y['modern_sun_reference'],
             'solar_branch':y['solar_palace_encoding'],
             'birth_palace':y['birth_palace'], 'birth_degree':y['birth_degree']},ensure_ascii=False))

if __name__=='__main__':
    if '--test' in sys.argv:unittest.main(argv=[sys.argv[0]],verbosity=2)
    else:demo()
