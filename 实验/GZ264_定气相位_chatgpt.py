import swisseph as swe, numpy as np
from scipy.optimize import brentq
import json
flags=swe.FLG_MOSEPH|swe.FLG_SPEED
def sl(t): return swe.calc_ut(t,swe.SUN,flags)[0][0]
def wrap(x): return (x+180)%360-180
def get_root(guess,target):
    return brentq(lambda t:wrap(sl(t)-target),guess-6,guess+6,xtol=1e-8)
start=get_root(swe.julday(99,12,22,0,swe.JUL_CAL),270)
roots=np.array([get_root(start+k*365.25/24,(270+15*k)%360) for k in range(601)])
civil=lambda t:np.floor(t+.5+8/24).astype(int)
ds=civil(roots)-civil(start)
phase=ds[:-1]%15
mean=civil(start+np.arange(601)*365.25/24)-civil(start)
diff=ds-mean
counts=np.bincount(phase,minlength=15)
lengths=np.diff(ds)
gate=lambda r:np.where(r<12,0,r-11)
summary={'version':swe.version,'start_jd':float(start),'end_jd':float(roots[-1]),'years':25,'terms':600,'exact_interval_minmax':[float(np.diff(roots).min()),float(np.diff(roots).max())],'civil_lengths':{int(x):int((lengths==x).sum()) for x in np.unique(lengths)},'phase_counts':counts.tolist(),'per_term_phase_distinct':[len(set(phase[i::24])) for i in range(24)],'mean_civil_day_diff_counts':{int(x):int((diff==x).sum()) for x in np.unique(diff)},'term_same_phase':int(np.sum(ds[:-1]%15==mean[:-1]%15)), 'mean_vs_true_gate_agreement':int(np.sum(gate(ds[:-1]%15)==gate(mean[:-1]%15)))}
print(json.dumps(summary,ensure_ascii=False,indent=2))
