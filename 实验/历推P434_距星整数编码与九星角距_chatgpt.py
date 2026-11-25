import json, tempfile
from pathlib import Path
from itertools import combinations
import numpy as np
import swisseph as swe
# Burgess VIII.2-9. Order includes Abhijit at row 22.
names="Asvini Bharani Krittika Rohini Mrgasirsa Ardra Punarvasu Pusya Aslesa Magha Purva-Phalguni Uttara-Phalguni Hasta Citra Svati Visakha Anuradha Jyestha Mula Purva-Asadha Uttara-Asadha Abhijit Sravana Sravistha Satabhisaj Purva-Bhadrapada Uttara-Bhadrapada Revati".split()
units=[48,40,65,57,58,4,78,76,14,54,64,50,60,40,74,78,64,14,6,4,None,None,None,None,80,36,22,79]
lat=[10,12,5,-5,-10,-9,6,0,-7,0,12,13,-11,-2,37,-1.5,-3,-4,-9,-5.5,-5,60,30,36,-.5,24,26,0]
printed=[480,1200,2250,2970,3780,4040,5580,6360,6540,7740,8640,9300,10200,10800,11940,12780,13440,13740,14460,15240,15600,16000,16800,17400,19200,19560,20220,21590]
special={20:19*800+400,21:20*800,22:21*800,23:21*800+600}
def wrap(x): return (x+180)%360-180
def polar(l,b,e):
    l,b,e=np.deg2rad([l,b,e])
    x=np.cos(b)*np.cos(l); y=np.cos(e)*np.cos(b)*np.sin(l)-np.sin(e)*np.sin(b); z=np.sin(e)*np.cos(b)*np.sin(l)+np.cos(e)*np.sin(b)
    a=np.arctan2(y,x); d=np.arcsin(z); p=np.arctan2(np.sin(a),np.cos(a)*np.cos(e))
    return np.rad2deg(p)%360,np.rad2deg(d-np.arcsin(np.sin(e)*np.sin(p)))
def inverse(p,v,e):
    p,v,e=np.deg2rad([p,v,e])
    a=np.arctan2(np.cos(e)*np.sin(p),np.cos(p)); d=np.arcsin(np.sin(e)*np.sin(p))+v
    x=np.cos(d)*np.cos(a); y=np.cos(d)*np.sin(a); z=np.sin(d)
    return np.rad2deg(np.arctan2(y*np.cos(e)+z*np.sin(e),x))%360,np.rad2deg(np.arcsin(z*np.cos(e)-y*np.sin(e)))
def vectors(l,b):
    l,b=np.deg2rad([l,b]);return np.array([np.cos(b)*np.cos(l),np.cos(b)*np.sin(l),np.sin(b)])
def separation(a,b):
    return np.rad2deg(np.arctan2(np.linalg.norm(np.cross(a,b)),np.dot(a,b)))
# Numerical records from official Swiss ephe/sefstars.txt, retrieved 2026-11-25.
catalog="""Sheratan,beAri,ICRS,01,54,38.41099,+20,48,28.9133,98.74,-110.41,-3.1,55.6,2.65
Aldebaran,alTau,ICRS,04,35,55.23907,+16,30,33.4885,63.45,-188.94,54.26,48.94,0.86
Regulus,alLeo,ICRS,10,08,22.31099,+11,58,01.9516,-248.73,5.59,5.9,41.13,1.4
Spica,alVir,ICRS,13,25,11.57937,-11,09,40.7501,-42.35,-30.67,1,13.06,0.97
Arcturus,alBoo,ICRS,14,15,39.67207,+19,10,56.6730,-1093.39,-2000.06,-5.19,88.83,-0.05
Antares,alSco,ICRS,16,29,24.45970,-26,25,55.2094,-12.11,-23.3,-3.5,5.89,0.91
Vega,alLyr,ICRS,18,36,56.33635,+38,47,01.2802,200.94,286.23,-20.6,130.23,0.03
Altair,alAql,ICRS,19,50,46.99855,+08,52,05.9563,536.23,385.29,-26.6,194.95,0.76
Revati,zePsc,ICRS,01,13,43.88735,+07,34,31.2745,145,-55.69,15,18.76,5.187
"""
selected={0:"Sheratan",3:"Aldebaran",9:"Regulus",13:"Spica",14:"Arcturus",17:"Antares",21:"Vega",22:"Altair",27:"Revati"}
def main():
    p=[special[i] if i in special else (i-int(i>21))*800+10*u for i,u in enumerate(units)]
    assert p==printed
    gap=np.diff(p+[p[0]+21600])
    assert sum(gap)==21600
    g27=[x//800+1 for x in p];g28=[x*28//21600+1 for x in p]
    cnt27=np.bincount(g27,minlength=28)[1:];cnt28=np.bincount(g28,minlength=29)[1:]
    own27=[i+1-int(i>21) if i!=21 else None for i in range(28)]
    table=[dict(name=n,units=u,polar_arcmin=x,polar_lat_deg=b,own27=o,actual27=a,actual28=c,gap_next_arcmin=int(g)) for n,u,x,b,o,a,c,g in zip(names,units,p,lat,own27,g27,g28,gap)]
    print("table",json.dumps(table))
    print("occupancy",cnt27.tolist(),cnt28.tolist(),"same27",sum(o==a for o,a in zip(own27,g27)),"same28",sum(i+1==a for i,a in enumerate(g28)),"boundaries",[names[i] for i,x in enumerate(p) if x%800==0])
    print("gaps min max",gap.min(),gap.max())
    out=[]
    with tempfile.TemporaryDirectory() as td:
        Path(td,"sefstars.txt").write_text(catalog)
        swe.set_ephe_path(td)
        for year in [499,560,724,820]:
            j=1903396.8128240742 if year==499 else swe.julday(year,3,21,0,swe.JUL_CAL)
            eps=swe.calc_ut(j,swe.ECL_NUT,swe.FLG_MOSEPH)[0][1]
            rr=[]
            for i,n in selected.items():
                pos,ident,_=swe.fixstar2_ut(n,j,swe.FLG_MOSEPH|swe.FLG_NONUT|swe.FLG_TRUEPOS)
                pp,v=polar(*pos[:2],eps); l,b=inverse(pp,v,eps)
                assert abs(wrap(l-pos[0]))<1e-10 and abs(b-pos[1])<1e-10
                aa=inverse(p[i]/60,lat[i],24); ab=inverse(p[i]/60+(3 if i==13 else 0),lat[i],24)
                rr.append(dict(name=n,ident=ident,polar_lon=float(pp),polar_lat=float(v),offset=float(wrap(pp-p[i]/60)),offset183=float(wrap(pp-p[i]/60-(3 if i==13 else 0))),modern=vectors(*pos[:2]),ancient=vectors(*aa),variant=vectors(*ab)))
            pairs=[]
            for a,b in combinations(rr,2):
                actual=separation(a["modern"],b["modern"])
                d0=separation(a["ancient"],b["ancient"])-actual
                d1=separation(a["variant"],b["variant"])-actual
                pairs.append(dict(pair=a["name"]+"-"+b["name"],d180=float(d0),d183=float(d1)))
            anchors=[x for x in rr if x["name"] in ("Spica","Revati")]
            row=dict(year=year,eps=eps,stars=[{k:v for k,v in x.items() if k not in ("modern","ancient","variant")} for x in rr],pairs=pairs,all_mae=[float(np.mean([abs(x[k]) for x in pairs])) for k in ("d180","d183")],citra_mae=[float(np.mean([abs(x[k]) for x in pairs if "Spica" in x["pair"]])) for k in ("d180","d183")],anchor_gap=[float(wrap(anchors[1][k]-anchors[0][k])) for k in ("offset","offset183")])
            out.append(row)
        swe.close()
    return dict(version=swe.version,table=table,occupancy27=cnt27.tolist(),occupancy28=cnt28.tolist(),epochs=out)
if __name__=="__main__":
    print(json.dumps(main(),indent=2))
