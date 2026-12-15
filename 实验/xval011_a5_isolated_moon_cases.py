#!/usr/bin/env python3
"""Small reproducible XVAL-011-A5 conditional check; no ephemeris recomputation."""
import csv,json,hashlib,argparse
from pathlib import Path
Z='子丑寅卯辰巳午未申酉戌亥'
SOURCES=('N_Y','N_M','N_D','N_H')
POS={'5':'孤月独明','25':'孤月独明'}
CONTRAST={'14':'孤月躔奎；寒月单行（非严格阴性对照）'}
def truth(v): return str(v).lower() in ('true','1','yes')
def main():
 p=argparse.ArgumentParser();p.add_argument('input_csv',type=Path);p.add_argument('--json',type=Path,required=True);p.add_argument('--csv',type=Path,required=True);a=p.parse_args()
 raw=a.input_csv.read_bytes()
 with a.input_csv.open(encoding='utf-8-sig',newline='') as f: rows=list(csv.DictReader(f))
 assert len(rows)==114
 rows=[r for r in rows if not truth(r['leap'])]
 assert len(rows)==112 and len({r['case'] for r in rows})==40
 groups={'isolated_moon_positive':POS,'contrast_not_control':CONTRAST};out=[]
 for src in SOURCES:
  for g,cases in groups.items():
   rs=[r for r in rows if r['case'] in cases]; y=b=e=same=ps=py=pb=0
   for r in rs:
    sig=int(r['sign']);base=(int(r['Y'])+sig*(int(r['lunar_month'])-int(r['lunar_day'])+int(r['H'])))%12;n=int(r[src])
    yy=(base+sig*(n-1))%12;bb=(base-sig*(n-1))%12;moon=int(r['moon_pal'])
    yh=yy==moon;bh=bb==moon;y+=yh;b+=bh;e+=yh or bh;same+=yy==bb
    if truth(r['selected']): ps+=1;py+=yh;pb+=bh
   out.append(dict(nayin_source=src,group=g,candidate_rows=len(rs),yellow_hits=y,black_hits=b,either_hits=e,yellow_black_coincident_rows=same,prior_selected_rows=ps,prior_selected_yellow_hits=py,prior_selected_black_hits=pb))
 result={'status':'PASS','input_rows':114,'nonleap_rows':112,'cases':40,'input_sha256':hashlib.sha256(raw).hexdigest(),'results':out,'limits':['Only two positive labeled cases; alternatives are not independent observations.','Case 14 is not a true negative control.','No checked case explicitly reports a computed yellow/black branch.']}
 a.json.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
 with a.csv.open('w',encoding='utf-8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(out[0]));w.writeheader();w.writerows(out)
 print(json.dumps(result,ensure_ascii=False,indent=2))
if __name__=='__main__':main()
