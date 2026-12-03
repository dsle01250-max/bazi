# GZ580 actual Python blocks consolidated, standalone CLI/CI NOT_RUN.
import swisseph as swe
import statistics as st
print(swe.version)
dates=[(1094,3,19),(1095,3,9),(1097,7,12),(1100,5,11),(1101,4,30)]
site=(114.35,34.80,75)
for d in dates:
    jd=swe.julday(*d,0,swe.JUL_CAL)
    flag,t,a=swe.sol_eclipse_when_loc(jd-1,site,swe.FLG_MOSEPH)
    same=abs(t[0]-jd-.5)<1
    print(d,"match",same,"date",swe.revjul(t[0],swe.JUL_CAL),"flag",flag,"local mean hours",[(x-jd)*24+site[0]/15 if x else None for x in (t[1],t[0],t[4],t[5],t[6])],"mag",a[0],"duration",(t[4]-t[1])*1440,"alt",a[5])
actual=[143.22076342999935,125.34837864339352,168.52767571806908]
minsA=[65.0987376430524,80.3531691054768,118.01112309987053]
minsB=[88.15288359537708,95.06397359315761,102.75742094829806]
for a in [minsA,minsB]:
    for scale in [.01,1]:
        print(scale,st.mean(abs(x-2*y*scale) for x,y in zip(actual,a)))
mag=[8.200116936258327,2.8044207421694733,4.0742717648001414]
for a in [[3.6000910059,4.0353998573,7.3794927470],[5.5222856998,5.1233212497,5.6520011144]]:
    print("mag mae",st.mean(abs(x-y) for x,y in zip(a,mag)))
print("max time MAE",st.mean(abs(x-y)*60 for x,y in zip([15.219446828862031,8.93157569532593,10.4752521498998],[13.588544068377423,9.667296302364992,12.307072048339613])))
for m,h in [(7.616999497229189,98.89088660747836),(9.512690109474113,104.59571751105554)]:
    print("conditional sunrise magnitude",m*(1-(6.109103990427851-4.689054988236519)*60/h))
