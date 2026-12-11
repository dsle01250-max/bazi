import swisseph as s, json, math
from scipy.optimize import brentq
lon,lat=74.63,26.45
flags=s.FLG_MOSEPH
L=['Mars','Venus','Mercury','Moon','Sun','Mercury','Venus','Mars','Jupiter','Saturn','Saturn','Jupiter']
Tday=['Sun','Venus','Saturn','Venus','Jupiter','Moon','Mercury','Mars','Saturn','Mars','Jupiter','Moon']
Tnight=['Jupiter','Moon','Mercury','Mars','Sun','Venus','Saturn','Venus','Saturn','Mars','Jupiter','Moon']
mod=lambda x:x%360
sign=lambda x:int(mod(x)//30)
lord=lambda x:L[sign(x)]
def lat_ut(y,m,d,h): return s.lat_to_lmt(s.julday(y,m,d,h,s.GREG_CAL),lon)-lon/360
def alt(t):
    p,_=s.calc_ut(t,s.SUN,flags)
    return s.azalt(t,s.ECL2HOR,(lon,lat,0),0,15,p[:3])[1]
# Source monthly example: Monday about 30 days after 1648-07-03, 23 ghaṭī 49 pala after sunrise.
# 1648-08-03 is the Monday 31 civil days after; geometric center sunrise is a modern proxy.
year=lat_ut(1648,7,3,1+41/60)
sunrise=brentq(alt,lat_ut(1648,8,3,3),lat_ut(1648,8,3,9),xtol=1e-9)
month=sunrise+(23+49/60)/60
birth_asc=240+26+42/60 # editor reconstruction, Sagittarius 26°42′; only sign given directly
ayan0=16+45/60+18/3600
n=32
# Constant 30-degree house and annual natal fractional degree convention, source 5.1 alternatives remain open.
muY=mod(birth_asc+30*n);muM=mod(muY+30/12)
def chart(t,ayan,mu):
    a=s.houses_ex(t,lat,lon,b'P')[1][0]
    sun=s.calc_ut(t,s.SUN,flags)[0][0]; moon=s.calc_ut(t,s.MOON,flags)[0][0]
    A,S,M=[mod(x-ayan) for x in [a,sun,moon]]
    day=alt(t)>0
    return dict(ut_jd=t,local_apparent_hour=s.revjul(s.lmt_to_lat(t+lon/360,lon),s.GREG_CAL)[3],ayanamsa=ayan,asc=A,sun=S,moon=M,day=day,altitude=alt(t),muntha=mu,asc_lord=lord(A),mu_lord=lord(mu),trip=(Tday if day else Tnight)[sign(A)],sect_lord=lord(S if day else M))
Y=chart(year,ayan0+n/60,muY);M=chart(month,ayan0+(n+1/12)/60,muM)
N=lord(birth_asc)
# Named slots (not merely unique planet identities). Three active chart local roles refreshed.
def common(c):return dict(muntha=c['mu_lord'],triplicity=c['trip'],sect=c['sect_lord'])
annual=dict(natal_asc=N,annual_asc=Y['asc_lord'],**common(Y))
# Yadava five-slot substitution vs Varshatantra six slots retaining natal role.
month5=dict(parent_asc=Y['asc_lord'],current_asc=M['asc_lord'],**common(M))
month6=dict(natal_asc=N,annual_asc=Y['asc_lord'],monthly_asc=M['asc_lord'],**common(M))
# Competing simple monthly current lord; frozen-parent negative control; three slots still recomputed.
monthFrozen=dict(parent_asc=N,current_asc=Y['asc_lord'],**common(M))
# Slot provenance: source 8.9 includes selected year ruler (not necessarily annual asc lord).
day_slots=['muntha','triplicity','sect','selected_year_ruler','annual_asc','monthly_asc','daily_asc']
unique=lambda d:sorted(set(d.values()))
assert sign(muY)==4 and sign(muM)==4
assert N=='Jupiter'
assert len(annual)==len(month5)==5 and len(month6)==6
assert len(day_slots)==7 and 'selected_year_ruler' in day_slots and 'monthly_asc' in day_slots
assert abs(alt(sunrise))<1e-5
assert Y['day']==False and M['day']==True
assert set(month5.values())<=set(month6.values())
assert month5!=monthFrozen
res=dict(scope='historical source time and natal sign; conditional modern ephemeris/site/ayanamsa/muntha model; no native lord winner or historical month ascendant recovered',version=s.version,site=[lon,lat],natal_asc_editor=birth_asc,years=n,year=Y,month=M,annual=annual,month5=month5,month6=month6,month_frozen=monthFrozen,month_simple=M['asc_lord'],unique=dict(annual=unique(annual),month5=unique(month5),month6=unique(month6),frozen=unique(monthFrozen)),month6_only=sorted(set(month6.values())-set(month5.values())),day_slots=day_slots,assertions=8)
# Sensitivity to the source month time and location/ayanamsa ambiguity: only time perturbed here.
bound=brentq(lambda t:chart(t,M['ayanamsa'],muM)['asc']-240,month-5/1440,month+5/1440,xtol=1e-9)
sensitivity=[]
for minutes in [-5,0,5]:
    c=chart(month+minutes/1440,M['ayanamsa'],muM)
    five=dict(parent_asc=Y['asc_lord'],current_asc=c['asc_lord'],**common(c))
    six=dict(natal_asc=N,annual_asc=Y['asc_lord'],monthly_asc=c['asc_lord'],**common(c))
    sensitivity.append(dict(minutes=minutes,asc=c['asc'],asc_lord=c['asc_lord'],trip=c['trip'],six_only=sorted(set(six.values())-set(five.values()))))
assert 0<(bound-month)*1440<5
assert sensitivity[0]['six_only']==['Jupiter'] and sensitivity[-1]['six_only']==[]
res.update(cusp_minutes=(bound-month)*1440,time_sensitivity=sensitivity,assertions=10)
print(json.dumps(res,ensure_ascii=False,indent=2))
