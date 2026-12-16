# ACTIVE_XVAL_STATE_chatgpt

Updated: 2026-12-16
Repository: dsle01250-max/bazi
Branch: chatgpt/astrology-lineage
Current node: XVAL-011-A9
Current status: EXECUTED_SOURCE_METHOD_AUDIT_PASS; C002 paper's Ptolemy citation does not match its simplified ascendant calculation.

## Current conclusions
- “孤月独明于黄道” formula is in 《张果星宗》卷六《八格赋·贵格》, not 卷七. The path ch007.txt is a seventh source-file index, not the original book's volume number.
- “孤月独明” is polysemous within the corpus. Zheng case 5 and case 25 do not explicitly report a computed yellow/black branch; they are not valid positive labels for the specific natal yellow-path algorithm.
- A4's priority for hour-pillar NaYin N_H is withdrawn. N_Y gains internal textual support but N_Y/N_H remain open competitors.
- Three semantic contexts remain separated: volume-6 natal yellow/black formula; volume-10 lunar nine paths; calendrical twelve-god yellow/black.
- The calendrical 12-god start map is S(x)=(2x+8) mod 12 = 2(x+4). It is 2-to-1, maps onto six even branch indices, and x and x+6 share a start.
- “考原曰” gives the six-pair Qinglong start table. The later compiler's “今按” in 《协纪辨方书》 separately explains it through 天罡加建 and the 北斗 handle; do not attribute this explanation to 考原 itself.
- The same “今按” explicitly says this calendrical yellow/black is a 吉凶 distinction, not the astronomical ecliptic. This caveat applies to the calendrical system and must not automatically determine the meaning of the volume-6 natal formula.
- The calendar rule and natal formula share a precise Z12 doubling-map kernel: ker(μ2)={0,6}, image={0,2,4,6,8,10}. Calendar start is μ2(x+4); natal pair sum is YEL+BLK=μ2(B). This is an antipodal quotient parallel, not proof of historical transmission.
- Natal yellow/black difference is 2σ(N-1), always even; the two positions have the same parity. For each polarity, the five NaYin codes occupy five of six even offsets.
- Exact numerical alignment S(x)=YEL+BLK requires B=x+4 (mod 6). Under provisional x=M+1, A7 records the Yang/Yin congruence conditions; they are not source-stated rules and have not been fitted to cases.
- NIJL Kokusho Database record 100238879 is a Wanli 22 (1594) image sequence with 439 images. A secondary 2024 PDF reproduces scan page 403/439, but this is not the target volume-6 formula leaf. Volume-6 page localization and direct collation remain open.
- CiNii catalogues a Wanli 22 周氏文光 edition and notes volume-6 inner title plus headnotes. Exact physical-copy identity between catalogues remains to be verified.
- Tohoku record 10020000001143 is a later parallel witness: volumes 5-6, Japanese era 正徳5 (1715), 88 images. It is not the 1594 original.
- 1706 C002 case: 宝永2年11月17日, 1706-01-01, 戌时. Historical calendar plus JDN and Five Tiger/Five Rat rules give 乙酉年、戊子月、丁丑日、庚戌时. All four pillars are internally valid.
- C002 records 命度柳宿5度、命宫午、太阴柳宿3度 and seven planetary positions. Swiss Ephemeris Moshier reproduces the paper's JPL DE431 seven-planet longitudes within 0.1°. Moon latitude is about +4.9343° under the 20:00 JST reproduction convention; Kyoto LMT sensitivity gives +4.9337°. The source chart records only one-dimensional mansion longitude, not lunar latitude.
- C002 is a valid historical horoscope control chart, but no explicit natal 黄道/黑道 branch is recorded; it is not a positive or negative labeled case.
- C002 paper's proposed ascendant reconstruction uses 06:00 sunrise +14h and 365.25°/24h. This does not implement the Ptolemaic rising-time-table procedure cited by the paper.
- Toomer's Almagest II.9 requires latitude-specific rising-time tables, seasonal-hour conversion, day/night-specific starting point (Sun by day, anti-Sun by night), and hours counted from sunrise or sunset. C002 is a night birth; the cited method would start from sunset and the solar antipode, not sunrise plus 14 hours.
- 365.25°/24h=15.21875°/h; standard sidereal angular rate is about 360.9856°/24h=15.04107°/h. Difference over 14h is about 2.48757°. The paper's rate implies a 360° rotation period of 23h39m18s, about 16m46s shorter than the sidereal day.
- The C002 chart's recorded 命度柳5 remains evidence of an ascendant-like coordinate, but the paper's derivation is METHOD_CITATION_MISMATCH; the true astronomical ascendant is NOT_VERIFIED because birthplace, latitude, exact time basis, and the historical 28-mansion conversion are unresolved.
- In the frozen natal yellow/black formula, C002 output depends on NaYin source and whether 子 is zero-based or counted as the first hour. Neither output can be judged against a missing yellow/black label. Hour-count origin remains OPEN.
- Shandong resource 151613020240003 remains a separate catalog lead; its target page image has not been directly retrieved.

## Open questions
1. Locate the volume-6 start/end within NIJL's 439-image sequence and retrieve the leaf containing “孤月独明于黄道”.
2. Collate the 1594 volume-6 leaf and its headnote against the Tohoku 1715 volume-5/6 witness.
3. Verify 巳/己, punctuation, “时上起纳音之数”, and whether 子时 counts as the first step from actual images/examples.
4. Locate C002's original microfilm or scan, confirm the birth-time transcription, and identify the subject's birthplace/time basis if possible.
5. Reconstruct C002's Ascendant only with latitude-specific rising-time tables or a full local sidereal time/horizon calculation; do not reuse the paper's fixed linear rate.
6. Find a primary chart explicitly stating the computed natal 黄道/黑道 branch; do not use “孤月独明” alone or C002 as a positive label.
7. For any new candidate chart, verify year/month/day/hour pillars with 五虎遁、五鼠遁、六十甲子 and independently check the date in a reliable historical calendar.
8. Keep XVAL-015 separate.

## Next action
Prioritize locating the C002 source and its birthplace/time basis, while continuing the NIJL volume-6 page-range localization. Keep C002 as a validated four-pillar and planetary-position control, not a yellow/black labeled sample. Do not claim the paper's 柳5 reconstruction is a verified physical Ascendant.

## Reserved independent work
XVAL-015 remains reserved and untouched: 北斗七星往返配六甲、中央土及跨文明界主.

## Durable records
Google Drive A5 report:
https://docs.google.com/document/d/1Oyt4LehuaOqb-bZ97qsa7jMzd4XPTaEWydKv-tGvKJg/edit
Google Drive A6 report:
https://docs.google.com/document/d/1iqewFoCf_cNUp0KH8xEmMNsbuoQGNeDSPaB1F0x6Q08/edit
Google Drive A7 report:
https://docs.google.com/document/d/19FAChl53ECMuk4psvHxhVuNJHf42NEA1Hz0DoLzpqwo/edit
Google Drive A8 report:
https://docs.google.com/document/d/1MR0Zxp3G6T3dcQdRJqFVPebbWe9jJuy8gqQMrdtojsE/edit
Google Drive A9 report:
https://docs.google.com/document/d/1q44HTx0LJbWJ9cV5QLisaBYG6B6ncfpQV-juuReoO04/edit
