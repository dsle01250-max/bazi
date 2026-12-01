import swisseph as swe, math, json, bisect, collections
N=list("虚危室壁奎娄胃昴毕参井鬼柳星张翼轸角亢氐房心尾箕斗牛女")
w=[8,15,17,9,17,11,15,10,15,9,30,2,12,5,17,19,17,12,8,15,5,6,17,9,22,6,10]
cum=[0]
for a in w: cum.append(cum[-1]+a+1)
pal=list("子亥戌酉申未午巳辰卯寅丑")
ed=[("女",2),("危",13),("奎",2),("胃",4),("毕",7),("井",9),("柳",4),("张",15),("轸",10),("氐",2),("尾",3),("斗",4)]
raw=[30,32,33,31,30,30,32,32,33,29,27,27]
obs={"午":[[14,15,16],[12,13,14],[9,10,11],[7,8,9],[5,6,7],[2,3,4],[1,2],[26,27,28],[25,26,27],[22,23,24],[19,20,21],[15,16,17]],"酉":[[6,7,8],[4,5,6],[1,2,3],[1],[29,30],[26,27,28],[23,24,25],[18,19,20],[26,27,28],[14,15,16],[11,12,13],[8,9,10]],"子":[[30],[28,29,30],[26,27,28],[24,25,26],[19,20,21],[23,24],[26,27,28],[11,12,13],[9,10],[6,7,8],[3,4,5],[1,2]],"卯":[[22,23,24],[21,22,23],[18,19,20,21],[16,17,18],[14,15,16,17],[11,12,13,14],[8,9,10,11],[3,4,5,6],[1,2,3,4],[1,30],[27,28,29],[24,25,26,27]]}
starts=list("室奎胃毕参鬼张角氐心斗虚")
groups=["女虚危","斗牛","尾箕","氐房心","角亢","翼轸","柳星张","井鬼","觜参","胃昴毕","奎娄","室壁"]
br=list("子丑寅卯辰巳午未申酉戌亥")
n28=list("室壁奎娄胃昴毕觜参井鬼柳星张翼轸角亢氐房心尾箕斗牛女虚危")
tables={}
for k,rs in [('28',''),('33','奎井张翼氐'),('34','奎井张翼氐斗')]:
    seq=[n for n in n28 for _ in range(1+(n in rs))]
    tables[k]=[[br[next(j for j,x in enumerate(groups) if seq[(seq.index(st)+d)%len(seq)] in x)] for d in range(30)] for st in starts]
def lon(t,body):return swe.calc_ut(t,body,swe.FLG_MOSEPH)[0][0]
def phase(t):return (lon(t,swe.MOON)-lon(t,swe.SUN))%360
def moons(a,b):
    t=a; p=phase(t); out=[]
    while t<b:
        u=t+1; q=phase(u)
        if q<p:
            lo,hi=t,u
            for _ in range(32):
                mid=(lo+hi)/2
                if phase(mid)>180:lo=mid
                else:hi=mid
            out.append((lo+hi)/2)
        t,p=u,q
    return out
def month_at(a,b):
    x=lon(a,swe.SUN); y=(lon(b,swe.SUN)-x)%360
    return [m+1 for m in range(12) if ((330+30*m-x)%360)<y]
def run(nudegree):
    ed[0]=("女",nudegree)
    bounds=[cum[N.index(n)]+d for n,d in ed]
    rel=[(x-bounds[0])%365 for x in bounds]
    lengths=[b-a for a,b in zip(rel,rel[1:]+[365])]
    def fine_x(x):return pal[bisect.bisect_right(rel,(x-bounds[0])%365)-1]
    def fine(lon):return fine_x(((lon-315)%360)*365/360)
    def equal(lon):return pal[(1+int((lon-330)%360//30))%12]
    cohorts=[]
    for yr in [600,1000,1500,1800]:
        a=swe.julday(yr,1,1,0,swe.JUL_CAL); b=swe.julday(yr+10,1,1,0,swe.JUL_CAL)
        nm=moons(a-35,b+35)
        stats=collections.Counter(); per=collections.Counter(); examples=[]
        for x,y in zip(nm,nm[1:]):
            if not a<=x<b:continue
            terms=month_at(x,y)
            if len(terms)!=1:
                stats['excluded_months']+=1;continue
            m=terms[0];stats['months']+=1
            day0=math.floor(x+.5+8/24)-8/24
            next0=math.floor(y+.5+8/24)-8/24
            length=round(next0-day0)
            for d in range(1,length+1):
                t=day0+d-1
                moon=lon(t,swe.MOON); fp=fine(moon); ep=equal(moon)
                stats['days']+=1
                stats['fine_eq_equal']+=fp==ep
                labels=[p for p in obs if d in obs[p][m-1]]
                for label in labels:
                    stats['labels']+=1;stats['fine_label_hit']+=fp==label;stats['equal_label_hit']+=ep==label
                    for k,tab in tables.items():stats[k+'_label_hit']+=tab[m-1][d-1]==label
                for k,tab in tables.items():
                    p=tab[m-1][d-1]
                    stats[k+'_fine_hit']+=p==fp;stats[k+'_equal_hit']+=p==ep
                    per[(m,k,'n')]+=1;per[(m,k,'fine')]+=p==fp
                if d==15 and m in (1,3,9) and len(examples)<3:examples.append(dict(m=m,d=d,jd=t,moon=moon,fine=fp,equal=ep,labels=labels,p33=tables['33'][m-1][d-1]))
        cohorts.append(dict(year=yr,stats=dict(stats),examples=examples,per={str(k):v for k,v in per.items()}))
    cross=[]
    for i,n in enumerate(N):
        cnt=collections.Counter(fine_x(x+.5) for x in range(cum[i],cum[i+1]))
        coarse=br[next(j for j,g in enumerate(groups) if n in g)]
        cross.append(dict(n=n,coarse=coarse,counts=dict(cnt),wrong=sum(v for k,v in cnt.items() if k!=coarse)))
    agg=collections.Counter()
    for r in cohorts:agg.update(r['stats'])
    return dict(version=swe.version,cohorts=cohorts,aggregate=dict(agg),widths=lengths,source_days=raw,edges=list(zip(pal,ed,bounds,rel)),sum_printed=sum(raw),cross=cross)
if __name__=="__main__":
    print(json.dumps({"primary":run(2),"sensitivity":run(1)},ensure_ascii=False,indent=2))
