// GZ1261: cross-horoscope test of the Futian-li accumulated-day register.
const cycle = ["甲子","乙丑","丙寅","丁卯","戊辰","己巳","庚午","辛未","壬申","癸酉","甲戌","乙亥","丙子","丁丑","戊寅","己卯","庚辰","辛巳","壬午","癸未","甲申","乙酉","丙戌","丁亥","戊子","己丑","庚寅","辛卯","壬辰","癸巳","甲午","乙未","丙申","丁酉","戊戌","己亥","庚子","辛丑","壬寅","癸卯","甲辰","乙巳","丙午","丁未","戊申","己酉","庚戌","辛亥","壬子","癸丑","甲寅","乙卯","丙辰","丁巳","戊午","己未","庚申","辛酉","壬戌","癸亥"];
const jdn = (y,m,d) => { const a=Math.floor((14-m)/12), y2=y+4800-a, m2=m+12*a-3; return d+Math.floor((153*m2+2)/5)+365*y2+Math.floor(y2/4)-32083; };
const julianFromJdn = n => { const c=n+32082,d=Math.floor((4*c+3)/1461),e=c-Math.floor(1461*d/4),m=Math.floor((5*e+2)/153); return {year:d-4800+Math.floor(m/10),month:m+3-12*Math.floor(m/10),day:e-Math.floor((153*m+2)/5)+1}; };
const gregorianFromJdn = n => { const a=n+32044,b=Math.floor((4*a+3)/146097),c=a-Math.floor(146097*b/4),d=Math.floor((4*c+3)/1461),e=c-Math.floor(1461*d/4),m=Math.floor((5*e+2)/153); return {year:100*b+d-4800+Math.floor(m/10),month:m+3-12*Math.floor(m/10),day:e-Math.floor((153*m+2)/5)+1}; };
const weekdayNames=["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"];
const weekday=n=>weekdayNames[((n%7)+7)%7];
const sexagenaryDay=n=>cycle[((n-2451551)%60+60)%60]; // 2000-01-07 Gregorian = 甲子
const epoch=jdn(660,2,16), raw1113=jdn(1113,1,14), technical1113=jdn(1113,1,15), raw1268=jdn(1268,8,6);
const countToJdn=n=>epoch+n-1, countToJulian=n=>julianFromJdn(countToJdn(n));
const output={
 epoch:{preferred_julian_date:"660-02-16",jdn:epoch,weekday:weekday(epoch),source:"Yiengpruksawan 2018 citing Nakayama; Julian day 1962169",literature_conflict:{alternative_date:"660-02-18",source:"Isahaya & Lin 2017 footnote 41",status:"unresolved; 16 Feb fits both Japanese horoscope accumulated-day controls"}},
 horoscope_1113:{original_record_date:"Ten'ei 3/12/25, 戊申 day, 丑時",record_calendar_date:"1113-01-14 Julian",record_proleptic_gregorian:gregorianFromJdn(raw1113),record_weekday:weekday(raw1113),record_sexagenary_day:sexagenaryDay(raw1113),accumulated_days:165428,count_implied_julian_date:countToJulian(165428),count_implied_jdn:countToJdn(165428),count_implied_weekday:weekday(countToJdn(165428)),count_implied_sexagenary_day:sexagenaryDay(countToJdn(165428)),count_for_literal_record_date_inclusive:raw1113-epoch+1,offset_days:countToJdn(165428)-raw1113,source:"Kotyk 2018 p.64; Yano 1986 Table 3a gives Jan 15, Wednesday, Julian Day 2127596"},
 horoscope_1268_control:{original_record_date:"Bunei 5/6/26",record_calendar_date:"1268-08-06 Julian",record_proleptic_gregorian:gregorianFromJdn(raw1268),record_weekday:weekday(raw1268),record_sexagenary_day:sexagenaryDay(raw1268),accumulated_days:222245,count_implied_julian_date:countToJulian(222245),count_implied_jdn:countToJdn(222245),count_implied_weekday:weekday(countToJdn(222245)),count_for_literal_record_date_inclusive:raw1268-epoch+1,offset_days:countToJdn(222245)-raw1268,source:"Kotyk 2018 p.64; Yano 1986 Table 3b gives Aug 6, Monday, Julian Day 2184413; Bunei 5/6/26 is Aug 13 proleptic Gregorian"},
 frozen_p27_moon_check:{julian_1113_01_14_0200_lmt_longitude:228.0880,sign_on_record_date:"Scorpio",julian_1113_01_15_0200_lmt_longitude:240.7532,sign_on_count_implied_date:"Sagittarius",historical_chart_moon_sign:"Sagittarius",interpretation:"Frozen P27 values; no new ephemeris run."},
 assertions:{
 epoch_jdn_matches_published_value:epoch===1962169,
 count_165428_maps_to_1113_jan15:JSON.stringify(countToJulian(165428))===JSON.stringify({year:1113,month:1,day:15}),
 count_222245_maps_to_1268_aug6:JSON.stringify(countToJulian(222245))===JSON.stringify({year:1268,month:8,day:6}),
 "1113_record_date_is_wushen":sexagenaryDay(raw1113)==="戊申",
 "1113_technical_date_is_jiyou":sexagenaryDay(technical1113)==="己酉",
 "1113_offset_one_day":countToJdn(165428)-raw1113===1,
 "1268_count_matches_record_date":countToJdn(222245)===raw1268,
 yano_1113_wednesday:weekday(technical1113)==="Wednesday",
 yano_1268_monday:weekday(raw1268)==="Monday"
 },
 verdict:"The inclusive epoch-day convention is cross-validated by the 1268 control: 222245 maps exactly to Aug 6, 1268 Julian. The 1113 count 165428 maps to Jan 15, 1113 Julian, one day after the literal Ten'ei 3/12/25 date Jan 14. Thus the 1113 discrepancy is case-specific, not a universal inclusive-count artifact. The existence of two date registers is supported; the mechanism of the one-day offset remains OPEN."
};
if(!Object.values(output.assertions).every(Boolean)) throw new Error("GZ1261 cross-horoscope date-register regression failed");
console.log(JSON.stringify(output,null,2));
