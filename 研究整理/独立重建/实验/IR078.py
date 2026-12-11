import json,swisseph as s
X='虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸角亢氐房心尾箕斗牛女'
Y=X.replace('牛',''); F='翼角氐心箕女室娄昴觜鬼星'; A='室奎胃毕参鬼张角氐心斗虚'
J=lambda y,m,d,c=s.JUL_CAL:int(s.julday(y,m,d,12,c))
D=lambda n:list(s.revjul(n,s.JUL_CAL)[:3])
base=J(660,2,18,s.GREG_CAL); rain=J(660,2,18); newyear=1962169
cases=[('P4071',J(930,10,3),22073),('Japan1113',J(1113,1,15),165428),('Japan1268',J(1268,8,6),222245),('Japan1240',2174273,212105),('Japan1113alt',J(1113,1,14),165428)]
rows=[dict(name=name,jdn=j,date=D(j),observed=v,origin0=D(j-v),origin1=D(j-v+1),residuals=[j-e+b-v for e,b in [(rain,0),(rain,1),(base,0),(newyear,1),(newyear,0)]]) for name,j,v in cases]
assert base+1==newyear and all(x['residuals'][2:4]==[0,0] for x in rows[1:4])
months=[dict(month=m,first=Y[(Y.index(f)-14)%27],table=a) for m,(f,a) in enumerate(zip(F,A),1)]
def lodge(m,d):return Y[(Y.index(F[m-1])+d-15)%27]
labels=[dict(name=name,month=m,day=d,continuous=X[(j-2180051)%28],monthly=lodge(m,d)) for (name,j,_),(m,d) in zip(cases[:3],[(9,9),(12,25),(6,26)])]
# Modern geometry conditional on Kyoto 35.01N, 135.77E; local mean solar clock, no historical location claim.
geo=[]
for name,day,hour in [('Japan1113',J(1113,1,15),1),('Japan1268',J(1268,8,6),21),('Japan1113alt',J(1113,1,14),1)]:
    counts={}
    for k in range(120):
        t=day-.5+(hour+(k+.5)/60)/24-135.77/360
        asc=s.houses(t,35.01,135.77,b'P')[1][0]; moon=s.calc_ut(t,s.MOON,s.FLG_MOSEPH)[0][0]
        key=f'{int(asc//30)+1}/{int(moon//30)+1}'; counts[key]=counts.get(key,0)+1
    geo.append(dict(name=name,ascMoonSigns=counts))
write=J(975,1,25); birth=cases[0][1]
print(json.dumps(dict(version=s.version,originDates=[D(rain),D(base),D(newyear)],rows=rows,weekday1240=(2174273+1)%7,ganZhi1240=(2174273-2180051)%60,rod=dict(interval=write-birth,residual=write-birth-15873,relativeToJiuzhi=16169-15873),months=months,labels=labels,example=lodge(2,17),geo=geo,year1164=dict(accumulated=504*3652450,days=504*3652450/10000)),ensure_ascii=False,separators=(',',':')))
