#!/usr/bin/env python3
# coding: utf-8
"""P227 audit: DO NOT REFIT P226's prospective seven predictions.
Published web PDF machine text is incomplete for all seven;
the verdict must be INCONCLUSIVE (seven fully verified required).
This script separately checks ancient 51'' arithmetic and an historical named
person bridge, WITHOUT claiming astronomical observations or original glyphs.
"""
import csv,io,json
FROZEN_P226={3:(1,24,28),4:(1,29,38),9:(2,14,38),
             10:(2,19,48),11:(2,27,38),15:(3,21,28),21:(6,21,28)}
# Local P227 parsing of the SAME Korea PDF web machine extraction (not ancient pixel).
OBS={
 3:("一宫：度分缺失",None),4:("一宫：度分缺失",None),
 9:("二宫14度：分钟不完整",None),
 10:("二宫19度30…：跨栏不完整",None),
 11:("疑三宫29度10…：星号列不确定",None),
 15:("三宫21度：分钟不完整",None),
 21:("六宫21度：分钟不完整",None)
}
assert tuple(sorted(FROZEN_P226))==tuple(sorted(OBS))
complete={i:val for i,(_,val) in OBS.items() if val is not None}
assert not complete
result="INCONCLUSIVE" if len(complete)<7 else "NEEDS_TOLERANCE_COUNT"
historical_newlaw_rate=51
years_counted=51
seconds_text=43*60+20
assert years_counted*historical_newlaw_rate==2601
assert seconds_text==2600
assert 1678-1628==50
assert 50*52==2600
print(json.dumps({
 "status":"PASS_PROCEDURE_NOT_PASS_HISTORICAL_FORECAST",
 "frozen_predictions_kept_unchanged":FROZEN_P226,
 "fully_verified_7_of_7":len(complete),
 "decision":result,
 "pdf_machine_partial_only":{i:v[0] for i,v in OBS.items()},
 "mei_claim_51_counted_years_43min20sec":seconds_text,
 "contemporaneous_Xinfa_book57_historical_rate_arcsec_per_year":51,
 "51_count_times_51_rate_arcsec":2601,
 "mei_minus_51x51_arcsec":-1,
 "mei_elapsed_50_year_rate_equivalent":52,
 "historical_Mei_rate_fixed":"NOT_IDENTIFIED",
 "historical_named_technology_bridge":"Ma Decheng and Mei Wending latitude-specific solstitial solar shadow tables",
 "original_Mei_image_visible_1280px":True,
 "image_bytes_sha256":"NOT_OBTAINED",
 "raw_Qing_44_to_49_target_pixels":"NOT_OBTAINED",
 "S1_ancient_raw_target_verified":False,
 "E3_historical_birth":0,"E4_actual_historical_natal_chart":0,
 "E5_Xing_1599_specific_ascendant_algorithm":"OPEN",
 "remote_CI":"NOT_RUN"},ensure_ascii=False,indent=2))
