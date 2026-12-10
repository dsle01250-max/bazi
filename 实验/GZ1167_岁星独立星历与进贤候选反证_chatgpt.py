import math as m, swisseph as s, json
from pathlib import Path
I=json.loads((Path(__file__).resolve().parent.parent / "原始证据/GZ1167_岁星独立星历与进贤候选反证输入_chatgpt.json").read_text())
R=m.pi/180
stars=I['stars']
def star(k,t,eps):
 a,d,pa,pd=stars[k]; y=(t-2451545)/365.25
 a+=y*pa/3600000/m.cos(d*R);d+=y*pd/3600000
 a*=R;d*=R;T=y/100
 zeta=(2306.2181*T+.30188*T*T+.017998*T**3)/3600*R
 z=(2306.2181*T+1.09468*T*T+.018203*T**3)/3600*R
 th=(2004.3109*T-.42665*T*T-.041833*T**3)/3600*R
 A=m.cos(d)*m.sin(a+zeta); B=m.cos(th)*m.cos(d)*m.cos(a+zeta)-m.sin(th)*m.sin(d); D=m.sin(th)*m.cos(d)*m.cos(a+zeta)+m.cos(th)*m.sin(d)
 a=(m.atan2(A,B)+z)%(2*m.pi);d=m.asin(D)
 l=m.atan2(m.sin(a)*m.cos(eps)+m.tan(d)*m.sin(eps),m.cos(a))%(2*m.pi)
 b=m.asin(m.sin(d)*m.cos(eps)-m.cos(d)*m.sin(eps)*m.sin(a))
 proj=m.atan2(m.sin(a)/m.cos(eps),m.cos(a))%(2*m.pi)
 return [v/R for v in [a,d,l,b,proj]]
def diff(x,y):return (x-y+180)%360-180
def event(jd,h):
 t=jd+h/24-I['longitude']/360; tt=t+s.deltat(t)
 flag=s.FLG_MOSEPH|s.FLG_NONUT|s.FLG_SPEED
 eq,ef=s.calc_ut(t,s.JUPITER,flag|s.FLG_EQUATORIAL);ecl,lf=s.calc_ut(t,s.JUPITER,flag)
 eps=s.calc_ut(t,s.ECL_NUT)[0][1]*R;st={k:star(k,tt,eps) for k in stars};g=st['gamma_Crv'];fac=I['C']/360
 near={}
 for k in ['theta_Vir','44_Vir']:
  a,d=st[k][:2];da=diff(eq[0],a);dd=eq[1]-d
  sep=m.acos(max(-1,min(1,m.sin(d*R)*m.sin(eq[1]*R)+m.cos(d*R)*m.cos(eq[1]*R)*m.cos(da*R))))/R
  near[k]=[da,dd,sep]
 return dict(local_h=h,UT=t,TT=tt,deltaT=s.deltat(t)*86400,eq=eq,ecl=ecl,flags=[ef,lf],stars=st,red=diff(eq[0],g[0])*fac,yellow_star=diff(ecl[0],g[2])*fac,yellow_projected=diff(ecl[0],g[4])*fac,near=near)
def run():
 jd=s.julday(*I['date'],0,s.JUL_CAL);rows=[event(jd,h) for h in [0,6,12,18,24]]
 def elong(t):return diff(s.calc_ut(t,s.MOON,s.FLG_MOSEPH)[0][0],s.calc_ut(t,s.SUN,s.FLG_MOSEPH)[0][0])
 a,b=jd-14,jd-5;assert elong(a)<0<elong(b)
 for _ in range(60):
  mid=(a+b)/2
  if elong(mid)<0:a=mid
  else:b=mid
 moon=(a+b)/2;prior=event(jd+I['priorOffset'],12)
 assert (int(jd+.5)+49)%60==6 and (int(jd+I['priorOffset']+.5)+49)%60==3
 assert all(r['ecl'][3]<0 and r['ecl'][1]>0 for r in rows)
 assert all(r['red']>14.9 and r['near']['theta_Vir'][2]<r['near']['44_Vir'][2] for r in rows)
 assert prior['near']['theta_Vir'][2]<prior['near']['44_Vir'][2]
 return dict(version=s.version,jd=jd,moonUT=moon,moonLocal=s.revjul(moon+I['longitude']/360,s.JUL_CAL),rows=rows,prior=prior)
if __name__=='__main__':print(json.dumps(run(),ensure_ascii=False,indent=2))
