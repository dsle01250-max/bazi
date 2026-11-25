"""P442 Ptolemaic solar eccentric and anomaly table, frozen historical candidates."""
from fractions import Fraction as F
from pathlib import Path
import hashlib,json,math
import numpy as np,swisseph as swe

def sex(*v):return sum((F(x,60**i) for i,x in enumerate(v)),F(0))
year=sex(365,14,48);rate=sex(0,59,8,17,13,12,31);epoch=sex(330,45);ap=sex(65,30);ecc=F(1,24)
# Toomer III.6, p167. Zero at 0 inferred from symmetry.
x=np.array([0,*range(6,91,6),*range(93,181,3)])
y=np.array([0,14,28,42,56,69,81,92,103,113,121,128,134,138,141,143,143,143,142,141,140,138,136,133,130,126,122,118,114,109,104,99,93,87,81,74,67,60,53,46,39,32,24,16,8,0])/60
assert len(x)==len(y)==46
wrap=lambda z:(z+180)%360-180
def geom(k):
 a=np.deg2rad(k);return np.rad2deg(np.arctan2(-float(ecc)*np.sin(a),1+float(ecc)*np.cos(a)))
def tab(k):
 k=np.asarray(k)%360;return np.where(k<=180,-1,1)*np.interp(np.minimum(k,360-k),x,y)
# Epoch local mean noon at Alexandria, conditional geographic longitude 29.9 E.
jdG=swe.julday(-746,2,26,12,swe.JUL_CAL)-29.9/360

def greek(j,epoch_jd=jdG):
 k=(float(epoch-ap)+(j-epoch_jd)*float(rate))%360;m=(k+float(ap))%360
 return np.column_stack([m,m+geom(k),m+tab(k),m-geom(k)])

def main():
 a=np.arange(0,360,.01);p=np.exp(1j*np.deg2rad(a))+float(ecc);q=np.exp(1j*np.deg2rad(a))*(1+float(ecc)*np.exp(-1j*np.deg2rad(a)))
 assert np.max(abs(p-q))<1e-14
 delta=abs(abs(geom(x))-y)*60
 print('constants',float(year),float(rate),float(360/year-rate),jdG,'max_eq',math.degrees(math.asin(float(ecc))),'table_arcmin',float(delta.mean()),float(delta.max()),x[np.argmax(delta)],'geom_equiv',float(np.max(abs(p-q))))
 durations=[540*365,7*365,150,8,F(13,24),F(1,72)]
 vals=[sex(228,42,48),sex(358,17,53),sex(147,50,43),sex(7,53,6),sex(0,32,2),sex(0,0,49)]
 printed=sum(vals)%360;k=(printed+epoch-ap)%360;L=k+ap+F(str(float(tab(float(k)))))
 print('example_printed',float(printed),float(k),float(L),'resid_arcsec',(float(L)-float(sex(356,15,49)))*3600)
 for h in [F(40,3),F(27,2)]:
  d=547*365+158+h/24;k=(epoch-ap+d*rate)%360
  print('example_exact',str(h),float(k),float(k+ap)+float(tab(float(k))),float(k+ap)+float(geom(float(k))))
 d=879*365+66+F(2,24);k=(epoch-ap+d*rate)%360
 print('Hadrian',float(d*rate%360),float(k),float(k+ap)+float(geom(float(k))))
 # Load the exact frozen P438 definitions, including China and Indian sun. No report loops.
 path=Path(__file__).with_name('历推P438_中印五星统一网格_实跑_chatgpt.py');raw=path.read_bytes();assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='485d670957aeabbdc76f1bcf7f6f1b41032f26c6'
 ns={'__file__':str(path),'__name__':'p438_defs'};exec(compile(raw.decode().split('\ndef stats(e,rel):')[0],str(path),'exec'),ns)
 jd0=ns['jd0'];jdK=ns['jdK'];out=[];old=[];flags=swe.FLG_MOSEPH|swe.FLG_NONUT
 for lo,hi in [(100,199),*ns['wins'],(820,839)]:
  ids=np.arange(math.ceil(swe.julday(lo,1,1,0,swe.JUL_CAL)-jd0),math.ceil(swe.julday(hi+1,1,1,0,swe.JUL_CAL)-jd0),5);j=jd0+ids
  real=np.array([swe.calc_ut(t,swe.SUN,flags)[0][0] for t in j]);g=greek(j);e=wrap(g-real[:,None]);geo_alt=wrap(greek(j,jdG+29.9/360)[:,1]-real)
  if lo>=724:
   d=[F(t-jdK)+ns['offsetI'] for t in j];s=ns['angleI'](d,ns['RI']['Sun']);a=ns['angleI'](d,ns['apsI']['Sun'],1000*ns['BI']);ind=(s+ns['eq'](s,a,(14,13+2/3),'m'))/60+np.array([float(ns['ayana'](v-ns['offsetI'])) for v in d]);cn=np.array([ns['sun'](t) for t in j]);e=np.column_stack([e,wrap(cn-real),wrap(ind-real)])
   if lo<820:old.append(e)
  row=dict(lo=lo,hi=hi,n=len(j),mae=abs(e).mean(0).tolist(),bias=e.mean(0).tolist(),rmse=np.sqrt((e*e).mean(0)).tolist(),greenwich_epoch_mae=float(abs(geo_alt).mean()),geom_table_max=float(max(abs(wrap(g[:,1]-g[:,2])))))
  out.append(row)
 e=np.concatenate(old);out.append(dict(lo='old',hi='old',n=len(e),mae=abs(e).mean(0).tolist(),bias=e.mean(0).tolist(),rmse=np.sqrt((e*e).mean(0)).tolist()))
 print(json.dumps(out,indent=2));Path(__file__).with_name('p442_result.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()
