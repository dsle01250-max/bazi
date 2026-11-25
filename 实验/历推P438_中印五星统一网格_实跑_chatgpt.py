"""P438: common local-midnight mask, five-day primary and daily sensitivity.
Frozen P437 inner and P412/P425 outer candidates. No gap filling or fitting.
"""
from pathlib import Path
from itertools import combinations
import json, hashlib
p=Path(__file__).with_name('历推P437_中印内星地方夜半配对_实跑_chatgpt.py')
raw=p.read_bytes()
assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='078ce081c78056bcd2e352fa1ea06e76d65194f0'
# Reuse definitions, not P437's report-generation loops.
exec(compile(raw.decode().split('\nchina_res={}')[0],str(p),'exec'))
# P412/P425 tables, integer units of 1/760.
def g(d,n=0):return d*760+n
J=[(g(17,332),g(3,332),g(1,357)),(g(112),g(18,656),g(9,337)),(g(27),0,g(2,220)),(g(43),-g(5,369),g(3,475)),(g(43),-g(5,369),g(3,475)),(g(27),0,g(3,210)),(g(112),g(18,65),g(9,337)),(g(17,332),g(3,332),g(1,358))]
Mars=[(g(71,735),g(54,735),g(38,201)),(g(214),g(136),g(113,596)),(g(60),g(25),g(31,685)),(g(13),0,g(6,693)),(g(31),-g(8,473),g(16,367)),(g(31),-g(8,473),g(16,367)),(g(13),0,g(6,693)),(g(60),g(25),g(31,685)),(g(214),g(136),g(113,596)),(g(71,736),g(54,736),g(38,201))]
Sa=[(g(18,415),g(1,415),480),(g(83),g(7,241),g(2,623)),(g(37,380),0,g(1,208)),(g(50),-g(2,334),g(1,531)),(g(50),-g(2,334),g(1,531)),(g(37,380),0,g(1,208)),(g(83),g(7,241),g(2,623)),(g(18,415),g(1,415),480)]
JK=[(350,281),(350,281),(267,221),(470,403),(510,467),(270,222),(267,227),(350,281)]
MK=[(127,30),(127,30),(203,54),(203,54),(203,48),(203,48),(203,48),(203,54),(203,54),(127,30),(127,30)]
SK=[(12,11),(12,11),(10,9),(20,17),(5,4),(20,17),(10,9),(12,11)]
Jc=J.copy();Jc[2]=Jc[5]=(g(27),0,g(2,210));Jc[6]=(g(112),g(18,656),g(9,337));Jc[-1]=(g(17,333),g(3,333),g(1,358))
outer={'Jupiter':(J,JK,121257906,3414,[773,721,630,500,331,123]),'Jcandidate':(Jc,JK,121257906,3414,[773,721,630,500,331,123]),'Mars':(Mars,MK,237100386,3202,[1237,1143,991,781,513,187]),'Saturn':(Sa,SK,114939998,2292,[1684,1544,1330,1042,680,244])}
def outer_events(rows,ks,R,d,rs):
 R=F(R,100);d=F(d,100);prog=make_prog(rs,d)
 K=[F(m,760*n) for m,n in ks+[ks[0]]];ls=[F(0)]
 for t,a,l in rows:ls.append(ls[-1]+F(l,760))
 out=[]
 for n in range(N0-3,N0+102):
  Dn=n*S//U;P=(R-Dn*U%R)/U;O=(n*d%(C*U))/U
  if P>=(n+1)*S//U-Dn:continue
  tc=jd0+Dn-D0+float(P+prog(P-O)*K[0]);a=sol(tc)
  t=tc+a;x=P-O+prog(P-O)*K[0]+F(a)
  bb=[prog(x+l)*k for l,k in zip(ls,K)];ds=[v-u for u,v in zip(bb,bb[1:])]
  days=np.array([float(F(row[0],760)+z) for row,z in zip(rows,ds)])
  arcs=np.array([float(F(row[1],760)+(z if row[1] else 0)) for row,z in zip(rows,ds)])
  for i,row in enumerate(rows):
   if row[1]==0:arcs[i-1 if i<len(rows)/2 else i+1]+=float(ds[i])
  assert np.all(days>0)
  out.append((t,days,arcs))
 assert all(a[0]<b[0] for a,b in zip(out,out[1:]))
 return out
EV={k:outer_events(*v) for k,v in outer.items()}
def outer_calc(k,grid):
 e=EV[k];ts=[v[0] for v in e];out=np.full(len(grid),np.nan)
 for i,t in enumerate(grid):
  j=bisect_right(ts,t)-1
  if j<0:continue
  st,D,V=e[j];B=np.r_[0,np.cumsum(D)];ar=np.r_[0,np.cumsum(V)];u=t-st
  if u>=B[-1]:continue
  h=np.searchsorted(B,u,side='right')-1
  out[i]=(sun(st)+(ar[h]+(u-B[h])*V[h]/D[h])*360/float(C))%360
 return out
# Additional P435 outer constants; inner definitions from verified P437.
RI.update(Mars=2296832,Jupiter=364220,Saturn=146568)
apsI.update(Mars=204,Jupiter=900,Saturn=39)
paramsI.update(Mars=((75,72),(235,232)),Jupiter=((33,32),(70,72)),Saturn=((49,48),(39,40)))
names=['Mercury','Venus','Mars','Jupiter','Saturn'];spids=[swe.MERCURY,swe.VENUS,swe.MARS,swe.JUPITER,swe.SATURN]
pairs=list(combinations(range(5),2));flags=swe.FLG_MOSEPH|swe.FLG_NONUT

def stats(e,rel):
 c=e.mean(1);res=e-c[:,None];pe=np.stack([wrap(e[:,i]-e[:,j]) for i,j in pairs],1)
 assert np.max(abs(e))<90 and np.max(abs(pe))<180
 assert np.allclose(np.mean(e*e),np.mean(c*c)+np.mean(res*res))
 assert np.allclose(np.mean(pe*pe),2.5*np.mean(res*res))
 assert np.max(abs(wrap(pe-np.stack([wrap(rel[:,i]-rel[:,j]) for i,j in pairs],1))))<1e-10
 return dict(abs_mae=np.abs(e).mean(0).tolist(),relative_mae=np.abs(rel).mean(0).tolist(),pair_mae=np.abs(pe).mean(0).tolist(),abs_all=float(np.abs(e).mean()),relative_all=float(np.abs(rel).mean()),pair_all=float(np.abs(pe).mean()),mse=float(np.mean(e*e)),common_mse=float(np.mean(c*c)),centered_mse=float(np.mean(res*res)),pair_mse=float(np.mean(pe*pe)),max_abs=float(np.max(abs(e))))

def main():
 out={};cache={};audit={}
 for lo,hi in wins:
  start=swe.julday(lo,1,1,0,swe.JUL_CAL);end=swe.julday(hi+1,1,1,0,swe.JUL_CAL)
  ids=np.arange(math.ceil(start-jd0),math.ceil(end-jd0),dtype=np.int64);grid=jd0+ids
  v,vm=get_china(lo,hi,'Venus',base,dv,'leave');m,mm=get_china(lo,hi,'Mercury',water,dm,'special')
  audit[lo]=[len(v),len(m)]
  def inner(rr):return np.array([rr[i][1] if i in rr else np.nan for i in ids])
  cn=np.column_stack([inner(m),inner(v),*[outer_calc(k,grid) for k in names[2:]]]);jc=outer_calc('Jcandidate',grid)
  va,_=get_china(lo,hi,'Venus',alt7,dv,'leave');vb,_=get_china(lo,hi,'Venus',alt43,dv,'leave')
  alt=np.column_stack([inner(va),inner(vb),jc]);d=[F(j-jdK)+offsetI for j in grid];s=angleI(d,RI['Sun']);ap=angleI(d,apsI['Sun'],1000*BI)
  st=(s+eq(s,ap,(14,13+2/3),'m'))/60;ay=np.array([float(ayana(x-offsetI)) for x in d]);cs=np.array([sun(t) for t in grid]);pred=[]
  for k in names:
   body=angleI(d,RI[k]);a=angleI(d,apsI[k],1000*BI);u,vv=(s,body) if k in names[:2] else (body,s)
   pred.append(four(u,vv,a,*paramsI[k])/60)
  ip=np.array(pred).T;truth=np.array([[swe.calc_ut(j,p,flags)[0][0] for p in spids] for j in grid]);ts=np.array([swe.calc_ut(j,swe.SUN,flags)[0][0] for j in grid])
  mask=np.all(np.isfinite(cn),axis=1);altmask=mask&np.all(np.isfinite(alt),axis=1)
  for step in (5,1):
   gmask=np.arange(len(grid))%step==0;sel=gmask&mask;selalt=gmask&altmask
   ce=wrap(cn[sel]-truth[sel]);ie=wrap(ip[sel]+ay[sel,None]-truth[sel]);cr=wrap(ce-wrap(cs[sel]-ts[sel])[:,None]);ir=wrap((ip[sel]-st[sel,None])-(truth[sel]-ts[sel,None]))
   cache[step,lo]=(ce,ie,cr,ir)
   out[f'{step}/{lo}']=dict(grid=int(gmask.sum()),coverage=np.sum(np.isfinite(cn[gmask]),axis=0).tolist(),common=int(sel.sum()),alt_common=int(selalt.sum()),china=stats(ce,cr),india=stats(ie,ir),china_wins=np.sum(abs(ce)<abs(ie),axis=0).tolist())
   for k,col,newcol in [('Venus7',1,0),('Venus43',1,1),('Jcandidate',3,2)]:
    old=wrap(cn[selalt,col]-truth[selalt,col]);new=wrap(alt[selalt,newcol]-truth[selalt,col]);out[f'{step}/{lo}'][k]=[float(abs(old).mean()),float(abs(new).mean())]
 for step in (5,1):
  ce,ie,cr,ir=[np.concatenate([cache[step,lo][i] for lo,hi in wins]) for i in range(4)]
  out[f'{step}/all']=dict(grid=sum(out[f'{step}/{lo}']['grid'] for lo,hi in wins),common=len(ce),china=stats(ce,cr),india=stats(ie,ir),china_wins=np.sum(abs(ce)<abs(ie),axis=0).tolist())
  for k in ['Venus7','Venus43','Jcandidate']:
   n=sum(out[f'{step}/{lo}']['alt_common'] for lo,hi in wins);out[f'{step}/all'][k]=(sum(np.array(out[f'{step}/{lo}'][k])*out[f'{step}/{lo}']['alt_common'] for lo,hi in wins)/n).tolist()
  out[f'{step}/all']['alt_common']=n
 result=dict(version=swe.version,numpy=np.__version__,jd0=jd0,jdK=jdK,names=names,pairs=[names[i]+'-'+names[j] for i,j in pairs],audit=audit,out=out)
 Path(__file__).with_name('result.json').write_text(json.dumps(result,indent=2)+'\n')
 print(json.dumps(result,indent=2))
if __name__=='__main__':main()
