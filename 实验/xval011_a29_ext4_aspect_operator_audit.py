#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""MFP-v2.1 blind geometry audit for Arabic lunar-aspect election rules."""

ASPECT_ARCS_TENTH={
 "conjunction":(0,),
 "sextile":(600,3000),
 "square":(900,2700),
 "trine":(1200,2400),
 "opposition":(1800,)}

def circular_distance_tenths(a,b):
 d=(a-b)%3600
 return min(d,3600-d)

def aspect_residual_tenths(delta,aspect):
 if aspect not in ASPECT_ARCS_TENTH: raise ValueError('unknown aspect '+str(aspect))
 return min(circular_distance_tenths(delta,target) for target in ASPECT_ARCS_TENTH[aspect])

def exact_aspects(delta):
 return [name for name in ASPECT_ARCS_TENTH if aspect_residual_tenths(delta,name)==0]

def active_aspects(delta,orb_tenths):
 if not 0<=orb_tenths<=1800: raise ValueError('orb must be 0..180 degrees in tenths')
 return [name for name in ASPECT_ARCS_TENTH if aspect_residual_tenths(delta,name)<=orb_tenths]

def audit_aspect_circle():
 from collections import Counter
 exact=Counter(); orb_results={}
 for delta in range(3600):
  for name in exact_aspects(delta): exact[name]+=1
 for orb_deg in (0,5,14.9,15,20,30):
  orb=int(round(orb_deg*10)); multiplicity=Counter(); memberships=0
  for delta in range(3600):
   hits=active_aspects(delta,orb); multiplicity[len(hits)]+=1; memberships+=len(hits)
  covered=sum(n for k,n in multiplicity.items() if k>0)
  multi=sum(n for k,n in multiplicity.items() if k>1)
  orb_results[str(orb_deg)]={'orb_degrees':orb_deg,'covered_positions':covered,'multi_aspect_positions':multi,
    'membership_count':memberships,'multiplicity_histogram':{str(k):multiplicity[k] for k in range(0,4)}}
 return {'circle_grid_tenths':3600,'exact_oriented_roots':sum(exact.values()),
   'exact_roots_by_class':{k:exact[k] for k in ASPECT_ARCS_TENTH},
   'oriented_target_angles_degrees':{k:[x/10 for x in v] for k,v in ASPECT_ARCS_TENTH.items()},
   'orb_sensitivity':orb_results,'orb_source_value':'NOT_SPECIFIED',
   'applying_separating_source_value':'NOT_SPECIFIED'}

if __name__=='__main__':
 import json
 print(json.dumps(audit_aspect_circle(),ensure_ascii=False,indent=2))
