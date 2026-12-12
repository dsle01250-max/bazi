import json, swisseph as s
# Conditional geographical range, not a documented historical location.
CASES=[(101,1129,2,5),(102,1129,4,20),(103,1129,6,19),(104,1128,7,12),(105,1128,12,11)]
B='子丑寅卯辰巳午未申酉戌亥'
rows=[]
for i,y,m,d in CASES:
    j=s.julday(y,m,d,0,s.JUL_CAL)
    def sample(a,b):
        l=[s.calc_ut(j+x,s.SUN,s.FLG_MOSEPH)[0][0] for x in [a,b]]
        return {'longitudeEndpoints':l,'monthGeneralEndpoints':[B[(10-int(v//30))%12] for v in l]}
    rows.append({'id':i,'julian':[y,m,d],'jdn':int(j+.5),'localDate':sample(-125/360,1-100/360),'wide':sample(-1-125/360,2-100/360)})
print(json.dumps({'version':s.version,'model':'Moshier geocentric apparent tropical longitude; longitude 100–125 E; endpoint checks, not ancient clock','rows':rows},ensure_ascii=False,indent=2))
