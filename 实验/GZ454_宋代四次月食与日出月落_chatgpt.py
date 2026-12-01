import swisseph as s, json, math
F=s.FLG_MOSEPH
LOC={"Linan":(120.155,30.274,0),"Yuetai_proxy":(114.31,34.80,0),"same_lon_Yuetai_lat":(120.155,34.80,0)}
def dt(j,lon=0):
 y,m,d,h=s.revjul(j+lon/360,s.JUL_CAL)
 return [y,m,d,round(h,6)]
def event(j,p,g,mode,apparent=False):
 fl=mode if apparent else mode|s.BIT_DISC_CENTER|s.BIT_NO_REFRACTION
 return s.rise_trans(j,p,fl,g,1013.25,10,F)[1][0]
def alt(j,p,g):
 return s.azalt(j,s.ECL2HOR,g,0,10,s.calc_ut(j,p,F)[0][:3])[1]
def r(x):return round(x,6)
def totality():
 g=LOC["Linan"];_,t=s.lun_eclipse_when(s.julday(1186,9,29,0,s.JUL_CAL),F)
 m0=math.floor(t[0]+g[0]/360+.5)-.5-g[0]/360
 result={"U2":dt(t[4],g[0]),"U3":dt(t[5],g[0])}
 for app in [False,True]:
  j=event(m0,s.MOON,g,s.CALC_RISE,app)
  result["apparent" if app else "geometric"]={"rise":dt(j,g[0]),"mag":r(s.lun_eclipse_how(j,g,F)[1][0]),"sunAlt":r(alt(j,s.SUN,g))}
 return result
def run():
 out=[]
 for y,m,d in [(1185,4,16),(1185,10,10),(1186,4,5),(1186,9,30)]:
  typ,t=s.lun_eclipse_when(s.julday(y,m,d,0,s.JUL_CAL)-1,F)
  mx=t[0];um=s.lun_eclipse_how(mx,LOC["Linan"],F)[1][0]
  row={"maxUT":dt(mx),"deltaT_s":r(s.deltat(mx)*86400),"mag":r(um),"contactsUT":{k:dt(t[i]) for k,i in [("U1",2),("MAX",0),("U4",3)]},"sites":{}}
  for name,g in LOC.items():
   localmid=math.floor(mx+g[0]/360+.5)-.5-g[0]/360
   sr=event(localmid,s.SUN,g,s.CALC_RISE);ss=event(localmid,s.SUN,g,s.CALC_SET)
   ms=event(localmid,s.MOON,g,s.CALC_SET);mr=event(localmid,s.MOON,g,s.CALC_RISE)
   sar=event(localmid,s.SUN,g,s.CALC_RISE,True);mas=event(localmid,s.MOON,g,s.CALC_SET,True)
   cs={}
   for k,i in [("U1",2),("MAX",0),("U4",3)]:
    j=t[i];at=s.lun_eclipse_how(j,g,F)[1]
    cs[k]={"LMT":dt(j,g[0]),"sunAlt":r(alt(j,s.SUN,g)),"moonAlt":r(at[5]),"afterSunriseMin":r((j-sr)*1440),"afterMoonsetMin":r((j-ms)*1440)}
   def mag(j):return r(s.lun_eclipse_how(j,g,F)[1][0]) if t[2]<=j<=t[3] else None
   z={"sunrise":dt(sr,g[0]),"moonset":dt(ms,g[0]),"sunset":dt(ss,g[0]),"moonrise":dt(mr,g[0]),"apparentSunrise":dt(sar,g[0]),"apparentMoonset":dt(mas,g[0]),"atSunriseMag":mag(sr),"atMoonsetMag":mag(ms),"atApparentMoonsetMag":mag(mas),"contacts":cs}
   if y==1185 and m==4:
    nextsr=event(ss+.01,s.SUN,g,s.CALC_RISE)
    z["watchCandidates"]=[]
    for trim in [0,2.5*1440/100]:
     start=ss+trim/1440;end=nextsr-trim/1440
     z["watchCandidates"].append({"twilightTrimMinEach":trim,"secondWatchSecondPoint":dt(start+6*(end-start)/25,g[0]),"thirdWatchSecondPoint":dt(start+11*(end-start)/25,g[0]),"actualU1PointIndex":r((t[2]-start)/(end-start)*25),"actualMaxPointIndex":r((mx-start)/(end-start)*25)})
   row["sites"][name]=z
  out.append(row)
 return {"version":s.version,"rows":[{"maxUT":v["maxUT"],"deltaT_s":v["deltaT_s"],"mag":v["mag"],"contactsUT":v["contactsUT"],"sites":{k:{kk:vv for kk,vv in site.items() if kk in ["sunrise","moonset","apparentSunrise","apparentMoonset","atSunriseMag","atMoonsetMag","atApparentMoonsetMag","watchCandidates","moonrise","sunset"]}|{"contacts":{ck:[cv["LMT"][3],cv["sunAlt"],cv["moonAlt"]] for ck,cv in site["contacts"].items()}} for k,site in v["sites"].items() if k=="Linan" or v["maxUT"][:3]==[1185,10,10]} } for v in out],"totality1186":totality()}
if __name__=="__main__":print(json.dumps(run(),ensure_ascii=False,indent=2))
