# GZ303 independent Swiss Moshier retrospective/predicted ephemeris proxy
import swisseph as s, collections as C, json
def test(y0,y1,cal):
    out={}
    for p in [s.MERCURY,s.VENUS,s.MARS,s.JUPITER,s.SATURN]:
        result=[]
        for mode in ['planet_from_sun','sun_from_planet']:
            c=C.Counter()
            for j in range(int(s.julday(y0,1,1,0,cal)+.5),int(s.julday(y1,1,1,0,cal)+.5)):
                sun=s.calc_ut(j-.5,s.SUN,s.FLG_MOSEPH|s.FLG_SPEED)[0][0]
                v=s.calc_ut(j-.5,p,s.FLG_MOSEPH|s.FLG_SPEED)[0]
                a,b=int(sun//30),int(v[0]//30)
                k=((b-a if mode=='planet_from_sun' else a-b)%12)+1
                pred=k in (5,6,7,8)
                actual=v[3]<0
                c[(pred,actual)]+=1
            result.append([mode,[c[True,True],c[True,False],c[False,True],c[False,False]]])
        out[s.get_planet_name(p)]=result
    return out
print(json.dumps(dict(version=s.version,ancient=test(100,125,s.JUL_CAL),modern=test(2020,2025,s.GREG_CAL)),indent=2))
