#!/usr/bin/env python3
"""J37: Historical P.Ch.4071 astronomical cross-system control, 930-10-03 JULIAN.

Repro: pip install pyswisseph==2.10.3.2 ; python <this_file.py>
Uses built-in Swiss Ephemeris Moshier mode (no JPL files).  True astronomical
positions = MODERN RETRO-CALCULATION, not a claim of exact 10th-c. ephemerides.
Birth time in source: 申 (15-17), competing scholarly emendation 辰 (07-09).
Dunhuang (40.14N,94.66E) is HYPOTHETICAL site; actual birthplace unknown.
Clock = local MEAN solar time; historical apparent-time / ΔT uncertainty remains.
Source comparison: Kotyk, SPP 282 (2018) pp44-46, 79-81; Ge (2025).
"""
from math import floor
try:
    import swisseph as swe
except ImportError as e:
    raise SystemExit('Install pyswisseph; no ephemeris data files needed') from e

LAT=40.14
LON=94.66
FLAG=swe.FLG_MOSEPH  # force no external data files
ZODIAC=['白羊','金牛','双子','巨蟹','狮子','室女','天秤','天蝎','人马','摩羯','宝瓶','双鱼']
PLANETS=[('太阳',swe.SUN,6),('月亮',swe.MOON,5),('水星',swe.MERCURY,5),('金星',swe.VENUS,6),('火星',swe.MARS,5),('木星',swe.JUPITER,10),('土星',swe.SATURN,9)]
# Historic signs from ONE P.4071 manuscript, scholarly transcription Kotyk 2018.
# Moon/翼=Virgo is distinct from daily 28-lodge label 房日兔 and 命宫=天蝎.

def jd_from_local_mean_hour(local_hour, longitude=LON):
    return swe.julday(930,10,3,local_hour-longitude/15.0,swe.JUL_CAL)

def sky(local_hour, latitude=LAT, longitude=LON):
    jd=jd_from_local_mean_hour(local_hour,longitude)
    coords={}
    for name,code,_ in PLANETS:
        pos,flag=swe.calc_ut(jd,code,FLAG)
        coords[name]=pos[0]%360.0
    asc=swe.houses_ex(jd,latitude,longitude,b'P')[1][0]
    e=(coords['月亮']-coords['太阳'])%360
    swe.set_sid_mode(swe.SIDM_LAHIRI)
    sid_moon=swe.calc_ut(jd,swe.MOON,FLAG|swe.FLG_SIDEREAL)[0][0]
    ayan=swe.get_ayanamsa_ut(jd)
    return jd,coords,asc,e,sid_moon,ayan

def lunar_month_by_modern_jie(sun_tropical):
    # zero=寅, 315° 立春; index7=酉, index8=戌 at 195° 寒露
    return floor(((sun_tropical-315)%360)/30)

def spirit_fortune(asc,sun,moon):
    # Daytime, Sun above horizon at BOTH 08:00 and 16:00 test times.
    degree_fortune=(asc+moon-sun)%360
    degree_spirit=(asc+sun-moon)%360
    signs=[floor(l%360/30) for l in (asc,sun,moon)]
    A,S,M=signs
    # Tang Chinese whole-sign approximation is a candidate documented by Kotyk,
    # NOT a claim every historical Chinese/Greek author used one convention.
    whole_fortune=(A+M-S)%12
    whole_spirit=(A+S-M)%12
    return degree_fortune,degree_spirit,whole_fortune,whole_spirit

def test():
    assert swe.julday(930,10,3,12,swe.JUL_CAL)==2061016.0
    j,places,asc,elong,sidmoon,ayan=sky(16)
    assert floor(j+0.5)==2061016 and (2061016+49)%60==5  # 己巳
    assert abs(swe.deltat(j)*86400-1847.5299)<1
    assert abs(places['太阳']-194.7161936)<0.01
    assert abs(places['月亮']-295.2150846)<0.02
    assert abs(asc-337.223666)<0.02
    assert int(elong//12)+1==9
    assert 8.8<ayan<9.2
    assert 285<sidmoon<287 and floor(sidmoon/(360/27))==21  # modern Lahiri Śravaṇa
    matches=[(name,ZODIAC[int(places[name]//30)],ZODIAC[historic],
              int(places[name]//30)==historic)
             for name,code,historic in PLANETS]
    assert sum(x[-1] for x in matches)==6 and matches[1][-1] is False
    for name,actual,source,matched in matches:
        print('930_P4071_SIGN',name,'modern=',actual,'historical=',source,'matched=',matched)

    shen_sun=[]
    for h in (15,16,17):
        _,p,a,e,_,_=sky(h)
        shen_sun.append(p['太阳'])
        assert lunar_month_by_modern_jie(p['太阳'])==7  # 酉 not 戌
        assert int(e//12)+1==9
    assert 194.6<shen_sun[0]<shen_sun[-1]<195
    lo=jd_from_local_mean_hour(16)
    hi=jd_from_local_mean_hour(24)
    for i in range(45):
        mid=(lo+hi)/2
        sun=swe.calc_ut(mid,swe.SUN,FLAG)[0][0]
        if sun<195:lo=mid
        else:hi=mid
    cross=(lo+hi)/2
    local_h=(swe.revjul(cross,swe.JUL_CAL)[3]+LON/15)%24
    assert 22.7<local_h<23.0
    print('SOLAR_BOUNDARY_195','Julian',swe.revjul(cross,swe.JUL_CAL),
          'Dunhuang local-mean-hour',round(local_h,3))
    print('RECORDED_MONTH=丙戌','modern solar-term month=乙酉 at 申时',
          'possible lunar-month vs Jie boundary')

    # Original 申 vs scholarly emendation 辰: ASC shifts four zodiac signs.
    for label,hours in [('literal_申',(15,16,17)),('emend_辰',(7,8,9))]:
        records=[]
        for h in hours:
            _,p,a,e,_,_=sky(h)
            records.append((h,a,ZODIAC[int(a//30)]))
        print('ASC_HYPOTHESIS',label,records)
        if label=='literal_申':
            assert [int(a//30) for h,a,z in records]==[10,11,0]
        else:
            assert [int(a//30) for h,a,z in records]==[6,7,7]
    for lat in (35,38,40.14,45):
        assert int(sky(16,lat)[2]//30)==11
        assert int(sky(8,lat)[2]//30)==7

    # Greek/Arab degree-based Fortune & Spirit vs whole-sign Tang form.
    # This is COUNTERFACTUAL use of 930 input; P.4071 does not report either lot.
    df,ds,wf,ws=spirit_fortune(asc,places['太阳'],places['月亮'])
    assert int(df//30)==wf==2
    assert int(ds//30)==7 and ws==8
    print('LOTS_AT_SHEN16','degree_fortune=',round(df,6),ZODIAC[int(df//30)],
          'whole-sign=',ZODIAC[wf])
    print('LOTS_AT_SHEN16','degree_spirit=',round(ds,6),ZODIAC[int(ds//30)],
          'whole-sign=',ZODIAC[ws])
    for delta in (-30,-1,0,1,30):
        n=sum(int(swe.calc_ut(j+delta,code,FLAG)[0][0]//30)==historic
              for name,code,historic in PLANETS)
        print('DATE_SHIFT_NEGATIVE_CONTROL',delta,'days, matched=',n,'/7')
        if delta in (-1,0,1): assert n==6
    print('RESULT: MODERN astronomical benchmark; ONE ancient witness; 申/辰 unresolved')
    print('LIMIT: modern TRUE solar-term boundary is NOT proven 930 historical calendar')

if __name__=='__main__': test()
