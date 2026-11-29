import swisseph as s, math, json
def lon(t): return s.calc_ut(t,s.SUN,s.FLG_MOSEPH)[0][0]
def root(guess,angle):
    lo,hi=guess-10,guess+10
    for i in range(45):
        mid=(lo+hi)/2
        if (lon(mid)-angle+180)%360-180<0:lo=mid
        else:hi=mid
    return (lo+hi)/2
def run():
    results=[]
    for y in [1000,1500,2025]:
        start=root(s.julday(y,2,4,0),315)
        terms=[root(start+i*365.2422/24,(315+i*15)%360) for i in range(25)]
        end=terms[-1]
        season=[terms[i] for i in [0,6,12,18,24]]
        a=[(x-18,x) for x in season[1:]]
        b=[(root(x-18,(315+i*90-18)%360),x) for i,x in enumerate(season[1:],1)]
        c=[(v-.2*(v-u),v) for u,v in zip(season,season[1:])]
        d=[(terms[i]-18,terms[i]) for i in [3,9,15,21]]
        p=[(start+i*(end-start)/4-18,start+i*(end-start)/4) for i in range(1,5)]
        def overlap(a,b):return sum(max(0,min(v,z)-max(u,w)) for u,v in a for w,z in b)
        def total(a):return sum(v-u for u,v in a)
        def diff(a,b):return total(a)+total(b)-2*overlap(a,b)
        results.append(dict(year=y,year_days=end-start,season_days=[v-u for u,v in zip(season,season[1:])],earth18deg_days=[v-u for u,v in b],earth18d_longitudes=[(lon(v)-lon(u))%360 for u,v in a],earth_prop_days=[v-u for u,v in c],differ_days={"fixed_vs_degrees":diff(a,b),"fixed_vs_proportional":diff(a,c),"fixed_vs_solstice":diff(a,d),"fixed_vs_mean":diff(a,p)},earth_totals=[total(z) for z in [a,b,c,d,p]],solar_t=[float(t) for t in terms]))
    return results
if __name__=="__main__":print(json.dumps(run(),ensure_ascii=False,indent=2))
