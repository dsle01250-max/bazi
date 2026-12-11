import json
D=10000;Y=3652436;M=295306;N=275556
# Isahaya 2013, pp. 171-181; 633 Yazdigird = epoch year.
def init(n):
    q=117660+n*Y
    r=(144676+108764*n)%M
    s=608740-r
    l=9*((783948+70338*n-r)%N)%(248*D)
    return q,r,s,l,q+152185-r
# p.184, month 1..13 and following first month. All numeric subfields preserved.
obs=[
(37,0,18,26,69,1,9,48,1192,3795,4987,50,1,8,55,50,2,32,2,29,'乙卯'),
(66,1,46,52,87,0,32,22,1701,3239,4940,19,2,37,21,20,1,13,1,30,'甲申'),
(96,0,28,38,104,2,41,36,1835,2080,3915,49,1,19,7,49,2,24,22,29,'甲寅'),
(125,1,57,4,122,2,4,10,1583,244,1827,19,0,0,53,19,0,31,20,29,'癸未'),
(155,0,38,50,140,1,26,44,930,-1728,-798,48,1,29,19,48,1,16,1,30,'壬子'),
(184,2,7,16,158,0,49,18,-80,-3060,-3140,18,0,11,5,17,2,5,25,29,'壬午'),
(214,0,49,2,176,0,11,52,-1067,-3744,-4811,47,1,39,31,47,0,19,20,29,'辛亥'),
(243,2,17,28,193,2,21,6,-1640,-3795,-5435,17,0,21,17,16,1,37,22,30,'庚辰'),
(273,0,59,14,211,1,43,40,-1840,-3219,-5059,46,1,49,43,46,0,25,24,30,'庚戌'),
(302,2,27,40,229,1,6,14,-1653,-1995,-3648,16,0,31,29,15,2,17,21,29,'庚辰'),
(332,1,9,26,247,0,28,48,-1067,-123,-1190,45,1,59,55,45,1,40,5,30,'己酉'),
(361,2,37,52,16,2,38,2,-119,1728,1609,15,0,41,41,15,1,8,30,30,'己卯'),
(26,0,39,2,34,2,0,36,901,3060,3961,44,2,10,7,45,0,29,28,30,'己酉'),
(55,2,7,28,52,1,23,10,1552,3744,5296,14,0,51,53,14,2,20,9,None,'己卯')]
def sex(x):
    d,a,b,c=x;return D*d+3600*a+60*b+c
def gz(n): return '甲乙丙丁戊己庚辛壬癸'[n%10]+'子丑寅卯辰巳午未申酉戌亥'[n%12]
def q(n,L):
    return n*(L-n) if n<=L else -(n-L)*(2*L-n)
def compute(n,rounding='nearest',threshold=7500,solar_step=M):
    Q,R,S,L,B=init(n);rows=[]
    for k,o in enumerate(obs):
        s=(S+k*solar_step)%Y;l=(L+k*177754)%(248*D);m=B+k*M
        u=q(s//D,182)*2/9;v=q(l//D,124)
        a=(int(abs(u)+.5) if rounding=='nearest' else int(abs(u)))*(1 if u>=0 else -1)
        t=m+a+v; limit=threshold[k] if isinstance(threshold,list) else threshold; civil=t//D+int(t%D>=limit)
        rows.append(dict(k=k,s=s,l=l,a=a,v=v,c=a+v,mean=m%(60*D),true=t%(60*D),civil=civil,gz=gz(civil),observed=dict(s=sex(o[:4]),l=sex(o[4:8]),a=o[8],v=o[9],c=o[10],mean=sex(o[11:15]),true=sex(o[15:19]),length=o[19],gz=o[20])))
    for k,r in enumerate(rows[:-1]):r['length']=rows[k+1]['civil']-r['civil']
    keys=['s','l','a','v','c','mean','true','gz','length']
    score={key:sum(r.get(key)==r['observed'][key] for r in rows if r['observed'][key] is not None) for key in keys}
    return rows,score
rows,score=compute(9)
# day labels of 24 solar divisions: from same absolute origin; round each to nearest funk (as p.172 example).
Q,R,S,L,B=init(9);terms=[(Q+((i*Y+12)//24))//D for i in range(24)]
counts=[sum(r['civil']<=t<rows[k+1]['civil'] for t in terms) for k,r in enumerate(rows[:-1])]
# final solar division(s) from next year may be needed for last month.
terms2=terms+[(Q+Y+((i*Y+12)//24))//D for i in range(24)]
counts2=[sum(r['civil']<=t<rows[k+1]['civil'] for t in terms2) for k,r in enumerate(rows[:-1])]
# year-specific leap test from mean month counts, independent of p.184 labels.
months=(init(10)[4]-B)//M
out=dict(init=dict(lijun=Q%(60*D),run=R,solar=S,lunar=L,mean=B%(60*D),months=months),rows=rows,score=score,control={f'{r}_{t}':compute(9,r,t)[1] for r,t in [('nearest',10000),('trunc',7500)]},termCounts=counts2,leapCandidates=[i+1 for i,x in enumerate(counts2) if x==1])
# p.179: 26 printed annual lunar arguments; 638 reads 9, not 189; keep literal.
annual_obs=[(79,0,57,20),(44,2,6,46),(27,2,38,42),(241,1,1,32),(206,2,10,58),(9,2,42,54),(155,1,8,40),(138,1,37,36),(104,0,0,22),(69,1,9,48),(52,1,41,44),(18,0,4,30),(231,1,14,0),(214,1,45,56),(180,0,8,42),(163,0,40,38),(218,1,50,4),(94,0,12,50),(77,0,44,46),(42,1,54,12),(8,0,16,58),(239,0,48,58),(204,1,58,24),(170,0,21,10),(153,0,53,6),(6,2,2,36)]
annual=[dict(year=633+n,pred=init(n)[3],obs=sex(o),err=init(n)[3]-sex(o)) for n,o in enumerate(annual_obs)]
# Cross-year independent initialization vs within-year extrapolation. No target fit.
next_init=init(10)
out.update(annual=annual,annualHits=sum(a['err']==0 for a in annual),nextYear=dict(continuousL=rows[-1]['l'],annualL=next_init[3],deltaPhaseUnits=next_init[3]-rows[-1]['l'],continuousMean=rows[-1]['mean'],annualMean=next_init[4]%(60*D),continuousSolar=rows[-1]['s'],annualSolar=next_init[2]),variant=dict(epochA=783948,epochB=232836,difference=783948-232836,twiceN=2*N,annualAnomalisticDerived=(Y-70338)/13,tableAnomalistic=N,monthlyStep=177754,derivedMonthlyStep=9*(M-N),solarMonthTextVariant=295305,solarMonthTableValue=M))
# p.183 month-dependent thresholds, use month names produced by one-term rule.
month_names=[1,2,3,4,5,6,6,7,8,9,10,11,12,1]
limits=[7000+200*(min(m,13-m)-1) for m in month_names]
season,season_score=compute(9,threshold=limits)
out['seasonalControl']=dict(limits=limits,score=season_score,changedCivilRows=[r['k']+1 for r,s in zip(rows,season) if r['civil']!=s['civil']])
out['solarStepControl']=compute(9,solar_step=295305)[1]
# Retain every numerical field in compact row format; column meanings explicit.
out['columns']=['k','s','l','a','v','c','mean','true','civil','gz','length'];out['observedColumns']=['s','l','a','v','c','mean','true','gz','length'];out['rows']=[[r.get(c) for c in out['columns']] for r in rows];out['observations']=[[r['observed'][c] for c in out['observedColumns']] for r in rows]
print(json.dumps(out,ensure_ascii=False,separators=(',',':')))
