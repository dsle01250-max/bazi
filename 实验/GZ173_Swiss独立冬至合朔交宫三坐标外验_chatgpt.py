# GZ173 reconstruction of executed Python core; frozen JS outputs to 9 decimals.
import numpy as np, scipy.optimize as so, json, math
import swisseph as swe
B=2188925.56-116.5/360
C=365.2575;k=360/C
data=json.loads(r'''{"19":{"z":114,"lo":[7184.696819441411,7184.698966590568],"hi":[7214.210016462448,7214.200856494261],"r":[3535.6,3566.0384,3596.4765,3626.9146,3657.3527,3687.7908,3718.2289,3748.667,3779.1051,3809.5432,3839.9813,3870.4194,3900.8575],"h":[3533.74234465,3566.448792729,3598.676022495,3628.684021842,3656.974299475,3685.64766537,3716.371251701,3749.077379951,3781.304619121,3811.312629392,3839.602911213,3868.276269455,3898.99984465],"none":[7184.957508776,7187.467758988,7190.024855309,7192.427023954,7194.664691714,7196.934638115,7199.349396752,7201.81032246,7204.109907967,7206.141726641,7208.022745398,7210.002080113,7212.250625942],"india":[7184.959620215,7187.471016355,7190.029426722,7192.432780186,7194.668745833,7196.936558869,7199.349219362,7201.798656278,7204.084648404,7206.104893926,7207.983761834,7209.972619587,7212.231942298]},"241":{"z":50,"lo":[88129.16499277754,88129.15794001045],"hi":[88158.55559251006,88158.54446598943],"r":[1590.9865,1621.4246,1651.8627,1682.3008,1712.7389,1743.1773,1773.6154,1804.0535,1834.4916,1864.9297,1895.3678,1925.8059,1956.244],"h":[1593.251633971,1623.012698486,1651.219546452,1680.074951117,1711.059119588,1743.873069018,1775.88053624,1805.641590008,1833.848435046,1862.703848133,1893.688027983,1926.50165675,1958.509133971],"none":[88130.940255735,88133.0168965,88134.906057955,88136.857646986,88139.053056131,88141.496927435,88144.021361337,88146.403529468,88148.679701726,88151.031579145,88153.441554438,88155.905113241,88158.209973064],"india":[88130.923380791,88132.982782301,88134.856218381,88136.795459164,88139.008147719,88141.472328966,88144.030661229,88146.452405399,88148.76794546,88151.155816584,88153.512950064,88155.932342749,88158.199640782]}}''')
wrap=lambda x:(x+180)%360-180
def pos(t,body=swe.MOON,flags=swe.FLG_MOSEPH):return swe.calc_ut(B+t,body,flags)[0]
def phase(t):return wrap(pos(t)[0]-pos(t,swe.SUN)[0])
def root(f,t):return so.brentq(f,t-1.5,t+1.5,xtol=1e-9)
def stats(x):
    x=np.array(x);return dict(n=len(x),bias=float(x.mean()),rmse=float(np.sqrt((x*x).mean())),max=float(abs(x).max()))
def ra0(t):
    l=np.radians(pos(t)[0]); e=np.radians(pos(t,swe.ECL_NUT)[0]);return np.degrees(np.arctan2(np.sin(l)*np.cos(e),np.cos(l)))%360
out={}
for N,d in data.items():
    tr={}
    for j,t in enumerate(d['none']):
        rr=(270+d['r'][j]*k)%360;hh=(270+d['h'][j]*k)%360
        roots={name:root(lambda x:wrap(f(x)-bound),t) for name,f,bound in [('ancient_ecliptic',lambda x:pos(x)[0],hh),('modern_ra_beta0',ra0,rr),('modern_ra_truebeta',lambda x:pos(x,flags=swe.FLG_MOSEPH|swe.FLG_EQUATORIAL)[0],rr)]}
        tr[str(d['z']+j)]=roots
    a=root(phase,d['lo'][0]);b=root(phase,d['hi'][0])
    rows={}
    for i,m in enumerate(['none','india']):
        t=np.array(d[m]);rows[m]={'newmoon_error_min':(d['lo'][i]-a)*1440,'next_newmoon_error_min':(d['hi'][i]-b)*1440,'length_error_min':((d['hi'][i]-d['lo'][i])-(b-a))*1440}
        for key in next(iter(tr.values())):
            q=np.array([r[key] for r in tr.values()]);e=(t-q)*1440
            rows[m][key]={'absolute':stats(e),'relative_to_newmoon':stats(e-rows[m]['newmoon_error_min']),'successive_interval':stats(np.diff(e)),'pred_inside_modern_month':int(((t>=a)&(t<b)).sum()),'truth_inside_modern_month':int(((q>=a)&(q<b)).sum())}
    q=np.array([list(r.values()) for r in tr.values()])
    out[N]={'truth_newmoons':[a,b],'coordinates_shift_min':{'modern_ra0_minus_ancient':stats((q[:,1]-q[:,0])*1440),'truebeta_minus_ra0':stats((q[:,2]-q[:,1])*1440)},'results':rows,'roots':tr}
Ns=[0,19,313,166,319,95,241,47,287,62,222]
epoch=[]
for N in Ns:
    mid=N*(3652425-N//100)/1e4
    sol=so.brentq(lambda t:wrap(pos(t,swe.SUN)[0]-270),mid-2,mid+2,xtol=1e-9)
    epoch.append([N,mid,(mid-sol)*1440,swe.deltat(B+mid)*1440])
controls={name:stats([x[2]+off*1440 for x in epoch]) for name,off in [('Dadu',0),('Nanjing',(116.5-118.8)/360),('UT_as_local',116.5/360)]}
print(json.dumps(dict(swiss=swe.version,base=B,months=out,epoch=epoch,controls=controls),indent=2))
