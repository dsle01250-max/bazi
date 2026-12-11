import json,math
X='虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸角亢氐房心尾箕斗牛女'
W='日月火水木金土'
G='甲乙丙丁戊己庚辛壬癸';B='子丑寅卯辰巳午未申酉戌亥'
def j(y,m,d,greg):
    a=(14-m)//12; y=y+4800-a; m=m+12*a-3
    return d+(153*m+2)//5+365*y+y//4+(-(y//100)+y//400 if greg else 0)-(32045 if greg else 32083)
def gz(k):return G[k%10]+B[k%12]
A=j(1256,8,27,False)
assert A==2180051
def state(n):
    k=(n-A)%420
    return dict(jdn=n,offset=n-A,rank=k,epoch=k//60+1,epochDay=k%60+1,ganZhi=gz(k),lodge=X[k%28],weekday=W[(n+1)%7],lodgeWeekday=W[k%7])
late=[state(j(*d,g)) for d,g in [((1365,11,23),False),((1794,11,2),True),((1909,10,31),True)]]
labelAudit=[dict(date=d,printedJDN=n,julian=j(*d,False),gregorian=j(*d,True)) for d,n in [((1256,8,27),2180051),((1365,11,23),2219951),((1794,11,2),2376611),((1909,10,31),2418611)]]
target=state(j(930,10,3,False)); wrong=state(j(930,10,3,True))
months=[7,8,9,10,11,12]; obs='参井鬼星张轸'; gobs=['甲戌','癸卯','壬申','壬寅','辛未','辛丑']
dates={1171:[(8,4),(9,2),(10,1),(10,31),(11,29),(12,29)],1047:[(7,26),(8,24),(9,22),(10,22),(11,20),(12,20)]}
xia={}
for y,ds in dates.items():
    r=[dict(month=m,date=[y,*d],observedLodge=x,observedGanZhi=g,**state(j(y,*d,False))) for m,d,x,g in zip(months,ds,obs,gobs)]
    xia[y]=dict(rows=r,lodgeHits=sum(v['lodge']==v['observedLodge'] for v in r),gzHits=sum(v['ganZhi']==v['observedGanZhi'] for v in r),weekdayHits=sum(v['weekday']==W[X.index(v['observedLodge'])%7] for v in r))
# Day labels by weekday alone have four possible phases, separated by 7.
phase=[X[(target['rank']+7*i)%28] for i in range(4)]
# Same weekday and sexagenary day repeat every 420 days, not enough to distinguish one of four lodge labels without the named association.
assert math.lcm(60,28)==math.lcm(60,7)==420
assert len({(gz(i),X[i%28]) for i in range(420)})==420
assert len({(gz(i),W[i%7]) for i in range(420)})==420
print(json.dumps(dict(anchor=state(A),labelAudit=labelAudit,later=late,p4071=target,wrongCalendar=wrong,xia=xia,xiaSixth1171=state(j(1171,7,5,False)),weekdayOnlyCandidates=phase,epochStarts=[X[(60*i)%28] for i in range(7)],futianEpochJulian=state(j(660,2,18,False)),futianEpochGregorian=state(j(660,2,18,True)),checks=dict(targetLodge=target['lodge']=='房',targetGanZhi=target['ganZhi']=='己巳',lateAllFirst=all(v['rank']==0 for v in late),xia1171All=xia[1171]['lodgeHits']==6,xia1047All=xia[1047]['lodgeHits']==6)),ensure_ascii=False,separators=(',',':')))
