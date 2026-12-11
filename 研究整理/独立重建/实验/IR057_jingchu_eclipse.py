from fractions import Fraction as F
import json
D=4559; T=134630; C=F(673150,1843); L=F(T,D); H=790110; P=125621
# Song shu 12, six epoch offsets and table. Indices are zero based.
NODE=[412919,516529,620139,723749,37249,140859]
ANOM=[103947,73767,43587,13407,108848,78668]
RATE=[26,23,20,17,13,7,0,-6,-10,-13,-15,-18,-21,-23,21,19,17,14,11,8,4,0,-5,-11,-17,-23,-24]
ACC=[0,118534,223391,314571,392074,451341,483254,483254,455900,410310,351043,282658,200596,104857,0,95739,182360,259863,323689,373838,410310,428546,428546,405751,355602,278099,173242]
MOV=[280,277,274,271,267,261,254,248,244,241,239,236,233,231,233,235,237,240,243,246,250,254,259,265,271,277,278]
NAMES='子丑寅卯辰巳午未申酉戌亥'
# inherited IR056 month-label interpretation, no target date used to select lunation
floor=lambda x:x.numerator//x.denominator
def months(n):
 m=floor(F(n*235,19)); end=floor(F((n+1)*235,19)); k=11
 for j in range(m,end):
  a=floor(j*L); b=floor((j+1)*L)
  q=[i for i in range(12) if a<=floor(n*C+i*C/12)<b]
  if j!=m and q:k=k%12+1
  yield k,not q,a,j,b-a

def month(y,m):
 n=4046+y-237-1+(m>=11)
 a=[(a,j,w) for k,leap,a,j,w in months(n) if k==m and not leap]
 assert len(a)==1,(y,m,a)
 return n,*a[0]

def calc(y,m):
 n,a,j,w=month(y,m); era=n//1843; local=j-era*22795
 idx=era%6
 assert era==2
 mean=F(local*T+T//2,D); days=floor(mean); rem=(local*T+T//2)%D
 node=(local*T+NODE[idx]+T//2)%H
 dist=F(min(node,H-node),D)
 phase=(local*T+ANOM[idx]+T//2)%P
 i,r=divmod(phase,D)
 if i<27:
  accum=ACC[i]+RATE[i]*r
  correction=F(accum,MOV[i]-19)*(-1 if i<14 else 1)
  # preserve fractional quotient and separately truncate to integer per historical division
  trunc=int(correction)
 else:
  # textual final-day formula with competing table vs formula 626/226 unresolved; don't invent
  correction=None; trunc=None
 def timed(c):
  if c is None:return None
  d=F(days)+F(rem+c,D); fr=d-floor(d); k=12*fr; idx=floor(k)
  return dict(day=floor(d)-floor(F(local*T,D))+1,small_remainder=float(fr*D),hour_from_midnight=float(fr*24),branch_midnight=NAMES[idx],branch_zi_center=NAMES[floor(k+F(1,2))%12],branch_fraction=float(k-idx))
 return dict(year=y,month=m,local_lunation=local,mean=timed(0),node_remainder=node,node_distance=float(dist),gate=node<=67315 or node>=722795,classification='eclipse' if dist<=10 else 'grazing' if dist<15 else 'none',anomaly_day=i+1,anomaly_remainder=r,correction=None if correction is None else float(correction),corrected=timed(correction),truncated=timed(trunc))
# Seasonal limits in order from winter solstice; full 24-term reading versus 12 mid-term reading.
QI='冬至 小寒 大寒 立春 雨水 驚蟄 春分 清明 穀雨 立夏 小滿 芒種 夏至 小暑 大暑 立秋 處暑 白露 秋分 寒露 霜降 立冬 小雪 大雪'.split()
LIMIT=[1254,1235,1213,1172,1122,1065,1008,951,900,857,823,800,798,805,825,859,907,962,1021,1080,1133,1181,1215,1242]
INTER=[1245,1224,1192,1147,1093,1036,979,925,879,840,812,799,801,815,842,883,935,992,1051,1107,1157,1198,1229,1248]
def seasonal(y,m,record):
 n,a,j,w=month(y,m); c=record['corrected']; day=a+c['day']-1
 out=[]
 for step in (1,2):
  q=min(range(-2,27,step),key=lambda k:abs(day-floor(n*C+k*C/24)))
  dist=day-floor(n*C+q*C/24)
  limit=(LIMIT if abs(dist)<=4 else INTER)[q%24]
  out.append([QI[q%24],dist,limit,c['day']-int(c['small_remainder']<=limit)])
 return out
CASES=[(434,7,16,'卯'),(436,12,16,'酉'),(437,12,16,'戌'),(437,11,16,'戌'),(438,5,15,'戌'),(440,9,16,'子')]
rows=[]
for y,m,day,branch in CASES:
 q=calc(y,m); c=q['corrected']; f=q['mean']; t=q['truncated']; r=seasonal(y,m,q)
 rows.append([y,m,day,branch,q['local_lunation'],q['node_remainder'],round(q['node_distance'],6),q['gate'],q['anomaly_day'],q['anomaly_remainder'],f['day'],f['small_remainder'],round(q['correction'],6),c['day'],round(c['small_remainder'],6),round(c['hour_from_midnight'],6),c['branch_midnight'],c['branch_zi_center'],t['small_remainder'],r])
checks=dict(node_recurrence=(22795*T)%H==103610,anomaly_recurrence=P-(22795*T)%P==30180,mean_half_month=F(T//2,D)==L/2,ordinary_table_recurrence=all(ACC[i]+RATE[i]*D==ACC[i+1] for i in range(26) if i!=13),gate_five_corrected=all(r[7] for i,r in enumerate(rows) if i!=2),raw_437_rejected=not rows[2][7],nominal_date_five=all(r[2]==r[13] for i,r in enumerate(rows) if i!=2),floor_branch_all=all(r[3]==r[16] for i,r in enumerate(rows) if i!=2),center_branch_all=all(r[3]==r[17] for i,r in enumerate(rows) if i!=2))
print(json.dumps(dict(scope='native Jingchu ordinary-day table, seasonal reading candidates, no target fit',columns='year month recorded_wang_day recorded_branch local_lunation node_remainder node_distance gate anomaly_day anomaly_remainder mean_day mean_small correction corrected_day corrected_small corrected_hour floor_branch centered_branch truncated_small seasonal_24_and_12'.split(),rows=rows,checks=checks),ensure_ascii=False,separators=(',',':')))
assert all(v for k,v in checks.items() if k not in ('floor_branch_all','center_branch_all'))
