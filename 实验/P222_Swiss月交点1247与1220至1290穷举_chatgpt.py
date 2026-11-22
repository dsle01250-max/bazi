#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P222: PRE-REGISTERED Swiss/Moshier node epoch identifiability negative control.
Daily samples at UTC 12:00, Gregorian calendar NOT used; year 0 excluded.
Mean asc node in tropical geocentric longitude; descending=ascending+180, not independent.
Install: pip install pyswisseph ; Python 3.10+
"""
import swisseph as swe
import json
P=swe.FLG_MOSEPH
def sd(a,b):return (a-b+180)%360-180
def julian(y,m,d):return swe.julday(y,m,d,12.0,swe.JUL_CAL)
def astrnode(j,kind):
    return swe.calc_ut(j,swe.MEAN_NODE if kind=="mean" else swe.TRUE_NODE,P)[0][0]
def ymddate(j):
    y,m,d,h=swe.revjul(j,swe.JUL_CAL)
    return "%04d-%02d-%02d"%(y,m,d)
def clipped_ranges(jds):
    blocks=[]
    if not jds:return blocks
    a=b=jds[0]
    for j in jds[1:]:
        if j>b+1:
            blocks.append([ymddate(a),ymddate(b),b-a+1]);a=j
        b=j
    blocks.append([ymddate(a),ymddate(b),b-a+1])
    return blocks
base=julian(1247,3,12)
near={}
for kind in ("mean","true"):
  for limit in (0.5,1.0):
    hits=[base+offset for offset in range(-30,31) if abs(sd(astrnode(base+offset,kind),285))<=limit]
    near[kind+"_"+str(limit)]=clipped_ranges(hits)
fromJ=julian(1220,1,1);toJ=julian(1291,1,1)
hits=[float(j) for j in range(int(fromJ),int(toJ)) if abs(sd(astrnode(float(j),"mean"),285))<=0.5]
global_blocks=clipped_ranges(hits)
assert near["mean_0.5"]==[["1247-02-27","1247-03-17",19]]
assert near["true_0.5"]==[["1247-03-11","1247-03-21",11]]
assert [x[2] for x in global_blocks]==[19,19,18,19]
assert [x[0][:4] for x in global_blocks]==["1228","1247","1265","1284"]
print(json.dumps({"status":"PASS_E1_CONDITIONAL","engine":swe.version,
 "criterion":"daily at UTC12; Julian calendar; target 285 deg, swapped Ketu=ascending",
 "near":near,"global_1220_1290_mean_half_degree":global_blocks,
 "node_independent_constraint_count":1,
 "manuscript_original_glyphs_verified":False},ensure_ascii=False,indent=2))
