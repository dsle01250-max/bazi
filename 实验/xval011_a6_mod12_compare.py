#!/usr/bin/env python3
"""XVAL-011-A6: compare natal yellow/black with calendrical twelve gods in Z/12Z."""
import argparse,csv,json
from pathlib import Path
B="子丑寅卯辰巳午未申酉戌亥"
G=("青龙","明堂","天刑","朱雀","金匮","天德","白虎","玉堂","天牢","元武","司命","勾陈")
Y={0,1,4,5,7,10}; K=set(range(12))-Y
def start(x): return (2*x+8)%12
def god(x,t): return (t-start(x))%12
def natal(y,s,m,d,h,n):
 b=(y+s*(m-d+h))%12
 return b,(b+s*(n-1))%12,(b-s*(n-1))%12
def write(path,rows):
 with path.open("w",encoding="utf-8-sig",newline="") as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def main():
 p=argparse.ArgumentParser();p.add_argument("--outdir",type=Path,default=Path("."));a=p.parse_args();a.outdir.mkdir(parents=True,exist_ok=True)
 starts=[start(x) for x in range(12)]
 assert starts==[8,10,0,2,4,6,8,10,0,2,4,6]
 assert all(starts[(x+6)%12]==starts[x] for x in range(12))
 assert len(set(starts))==6 and set(starts)=={0,2,4,6,8,10}
 sm=[{"anchor_branch":B[x],"start_branch":B[starts[x]],"anchor_role":"month→day and day→hour","start_index":starts[x]} for x in range(12)]
 md=[];dh=[]
 for m in range(12):
  row={"month_branch":B[m]};ix=[]
  for d in range(12): ix.append(god(m,d));row[B[d]]=G[ix[-1]]
  assert sorted(ix)==list(range(12)) and sum(i in Y for i in ix)==6 and sum(i in K for i in ix)==6
  md.append(row)
 for d in range(12):
  row={"day_branch":B[d]};ix=[]
  for h in range(12): ix.append(god(d,h));row[B[h]]=G[ix[-1]]
  assert sorted(ix)==list(range(12)) and sum(i in Y for i in ix)==6 and sum(i in K for i in ix)==6
  dh.append(row)
 states=0
 for s in (-1,1):
  for y in range(12):
   for m in range(1,13):
    for d in range(1,31):
     for h in range(12):
      for n in range(1,6):
       states+=1;b,yy,bb=natal(y,s,m,d,h,n)
       assert natal((y+1)%12,s,m,d,h,n)[1:]==((yy+1)%12,(bb+1)%12)
       assert natal(y,s,m+1,d,h,n)[1:]==((yy+s)%12,(bb+s)%12)
       assert natal(y,s,m,d+1,h,n)[1:]==((yy-s)%12,(bb-s)%12)
       assert natal(y,s,m,d,(h+1)%12,n)[1:]==((yy+s)%12,(bb+s)%12)
       if n<5: assert natal(y,s,m,d,h,n+1)[1:]==((yy+s)%12,(bb-s)%12)
       assert (yy+bb-2*b)%12==0
       assert (yy-bb-2*s*(n-1))%12==0
 assert states==518400
 metrics={"status":"PASS","modulus":12,"calendar_start_map":"S(x)=(2*x+8) mod 12","start_map_image":"子寅辰午申戌","start_map_image_size":6,"opposite_pairs_same_start":True,"god_order":list(G),"yellow_indices":sorted(Y),"black_indices":sorted(K),"calendar_rows_checked":24,"calendar_outputs_checked":288,"six_yellow_six_black_each_row":True,"natal_formal_states_checked":states,"natal_base":"B=(Y+sigma*(M-D+H)) mod 12","natal_yellow":"YEL=(B+sigma*(N-1)) mod 12","natal_black":"BLK=(B-sigma*(N-1)) mod 12","source_attribution":"考原曰 supplies start table; 协纪编者今按 supplies 天罡/北斗 explanation and 吉凶 semantic caution.","historical_transmission":"OPEN"}
 write(a.outdir/"xval011_a6_calendar_start_map.csv",sm);write(a.outdir/"xval011_a6_month_day_god_table.csv",md);write(a.outdir/"xval011_a6_day_hour_god_table.csv",dh)
 (a.outdir/"xval011_a6_mod12_metrics.json").write_text(json.dumps(metrics,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
 print(json.dumps({"status":"PASS","formal_natal_states":states,"calendar_rows":24,"calendar_outputs":288,"start_map_image_size":6},ensure_ascii=False))
if __name__=="__main__":main()
