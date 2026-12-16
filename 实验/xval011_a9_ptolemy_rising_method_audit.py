#!/usr/bin/env python3
"""Audit the C002 paper's linear ascendant rate against sidereal rotation and Ptolemy II.9."""
import argparse,json
from pathlib import Path

def main():
 p=argparse.ArgumentParser()
 p.add_argument("--out",type=Path,default=Path("xval011_a9_ptolemy_rising_method_metrics.json"))
 a=p.parse_args()
 paper_rate=365.25/24
 sidereal_rate=360.9856/24
 paper_period=360/paper_rate
 sidereal_period=360/sidereal_rate
 diff14=14*(paper_rate-sidereal_rate)
 assert abs(paper_rate-15.21875)<1e-12
 assert abs(sidereal_rate-15.041066666666666)<1e-10
 assert abs(diff14-2.48756666666668)<1e-10
 assert paper_period < sidereal_period
 requirements=[
  "terrestrial latitude",
  "date-specific seasonal-hour length",
  "hours counted from sunrise by day or sunset by night",
  "solar degree as daytime starting point or antipodal solar degree at night",
  "latitude-specific rising-time tables and inverse lookup"
 ]
 metrics={
  "status":"PASS",
  "paper_rate_deg_per_hour":paper_rate,
  "standard_sidereal_rate_deg_per_hour":sidereal_rate,
  "rate_difference_deg_per_hour":paper_rate-sidereal_rate,
  "difference_after_14h_deg":diff14,
  "paper_implied_360deg_rotation_period_hours":paper_period,
  "sidereal_day_hours":sidereal_period,
  "period_difference_minutes":(sidereal_period-paper_period)*60,
  "ptolemy_rising_method_requirements":requirements,
  "method_mismatch":"C002 paper's 06:00 sunrise + 14h + fixed 365.25/24 degree/hour linear sweep does not implement the cited Ptolemaic rising-time-table procedure.",
  "historical_ascendant_status":"NOT_VERIFIED; C002 birthplace and exact time basis unknown."
 }
 a.out.write_text(json.dumps(metrics,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
 print(json.dumps(metrics,ensure_ascii=False,indent=2))
if __name__=="__main__":main()
