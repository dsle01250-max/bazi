import math,json
# IR047 frozen rows: k, a, s, u, beta1, beta2, total; degrees / arcminutes.
DATA={
 'Saturn': {'e':3+25/60,'r':6.5,'j':4.5,'i':2.5,'rows':[(152.3124065046469,186.7325127525255,199.0449192571724,187.8543282893258,-34.52988454849199,-150,-176),(152.647017933921,196.25398013507947,208.90099806900048,187.06110797258344,-32.15202000505478,-150,-174)]},
 'Jupiter': {'e':2.75,'r':11.5,'j':2.5,'i':1.5,'rows':[(338.4700160953345,72.55823649524245,211.02825259057693,329.604847900501,-23.164521273708882,77.604847900501,55),(339.3009664863746,81.58336491603404,220.88433140240863,331.01385588553285,-20.93776272089928,79.01385588553285,58)]}}
rad=math.pi/180
results=[]
for planet,p in DATA.items():
 for day,row in zip(['497-10-28','497-11-07'],p['rows']):
  k,a,s,u,b1,b2,target=row
  e,r,j,i=(p[z] for z in ('e','r','j','i'))
  rho=-e*math.cos(k*rad)+math.sqrt(3600-e**2*math.sin(k*rad)**2)
  X=2*e+rho*math.cos(k*rad)+r*math.cos((k+a)*rad)
  Y=rho*math.sin(k*rad)+r*math.sin((k+a)*rad)
  R=math.hypot(X,Y)
  p1=math.asin(r*math.sin(j*rad)*math.cos(s*rad)/R)/rad*60
  p2=i*60*math.cos(u*rad)
  total=p1+p2
  results.append(dict(planet=planet,day=day,R=R,table_beta1=b1,table_beta2=b2,geometric_beta1=p1,geometric_beta2=p2,table_total=b1+b2,geometric_total=total,table_minus_geometric=b1+b2-total,target_HT=target,geometric_minus_HT=total-target,table_minus_HT=b1+b2-target))
checks={'all_finite':all(math.isfinite(x['geometric_total']) for x in results),'direction_preserved':all(x['geometric_total']*x['table_total']>0 for x in results),'saturn_geometry_does_not_close_HT_gap':all(abs(x['geometric_minus_HT'])>5 for x in results if x['planet']=='Saturn'),'jupiter_geometric_within_3_arcmin':all(abs(x['geometric_minus_HT'])<3 for x in results if x['planet']=='Jupiter')}
print(json.dumps(dict(scope='conditional geometric diagnostic, not an original-table producer',results=results,checks=checks),indent=2))
assert all(checks.values()),checks
