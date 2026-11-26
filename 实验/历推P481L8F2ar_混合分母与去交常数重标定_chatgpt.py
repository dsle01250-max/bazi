# P481L8F2ar — exact unit rebasing and mixed radix audit
# Notebook core executed. Assembled standalone entry point not independently run.
from fractions import Fraction as F
import json
def rounded(x): return (2*x.numerator+x.denominator)//(2*x.denominator)
def run():
    conv={}
    for m in (76,84):
        for b in (7,15,19,30):
            step=15*b
            e=[abs(F(rounded(F(n*120,m)*step),step*120)-F(n,m)) for n in range(m)]
            conv[f"{m}_{b}"]={"n":m,"exact":sum(x==0 for x in e),"max":str(max(e))}
    s=F(53,28)
    mixed=[]
    for b in (15,19,30,60,84,120):
        a=1+(106+F(13,15)+F(14,15*b))/120
        h=(113+F(7,15)+F(1,15*b))/120
        mixed.append({"radix":b,"old":str(a),"old_minus_small":float(a-s),"new":str(h),"new_minus_half_old":str(h-a/2),"new_minus_half_target":float(h-s/2)})
    ud,us=3040,8400
    vd,vs=F(11*ud,2643),F(11*us,7303)
    rr=F(us,ud)
    limd=F(35239339,10000); lims=F(97371744,10000)
    return dict(conversion=conv,legacy_ratio=str(F(30,19)/F(10,7)),mixed=mixed,rebasing=dict(scale=str(rr),divisor_exact=str(2643*rr),divisor_nearest=rounded(2643*rr),ratio=str(vs/vd),relative_ppm=float((vs/vd-1)*10**6),speed=[float(vd),float(vs)],slope183=str(183*rr),slope_nearest=rounded(183*rr),total_threshold_pred=str(lims-15*506),total_threshold_old=str(limd-15*183),threshold_naive=str(779*rr),limit_diff=str(lims-limd*rr)))
out=run()
assert out['conversion']['76_19']['exact']==76
assert out['conversion']['84_7']['exact']==84
assert out['rebasing']['divisor_nearest']==7303
assert out['rebasing']['slope_nearest']==506
assert rounded(F(1341984,625))==2147 and rounded(F(7789339,10000))==779
print(json.dumps(out,indent=2))
