// IR065: source lookup experiment, not an independent solar ephemeris.
const day=86400000,Y=365.242233952291; // Tenpo tropical year; shared duration for counterfactuals
// Parse clock readings as timezone-free wall-clock numbers; modern all JST, historical all Tokyo mean solar time.
const parse=s=>Date.parse(s.replace(' ','T')+':00Z');
const fmt=t=>new Date(Math.round(t/60000)*60000).toISOString().slice(0,16).replace('T',' ');
const delta=(a,b)=>(a-b)/day, d=t=>Math.floor(t/day), names=['冬','春','夏','秋'];
const data=[
 {year:2024,anchor:'2023-12-22 12:27',end:'2024-12-21 18:21',minor:['2024-01-06 05:49','2024-04-04 16:02','2024-07-06 23:20','2024-10-08 04:00'],major:['2024-02-04 17:27','2024-05-05 09:10','2024-08-07 09:09','2024-11-07 07:20'],trueSoil:['2024-01-18 00:24','2024-04-16 21:20','2024-07-19 13:17','2024-10-20 06:51']},
 {year:2025,anchor:'2024-12-21 18:21',end:'2025-12-22 00:03',minor:['2025-01-05 11:33','2025-04-04 21:49','2025-07-07 05:05','2025-10-08 09:41'],major:['2025-02-03 23:10','2025-05-05 14:57','2025-08-07 14:52','2025-11-07 13:04'],trueSoil:['2025-01-17 06:16','2025-04-17 03:16','2025-07-19 19:05','2025-10-20 12:29']}
];
const modern=data.map(x=>{
 const t0=parse(x.anchor),observedY=delta(parse(x.end),t0);
 const rows=names.map((season,k)=>{
  const t=parse(x.trueSoil[k]),q=parse(x.minor[k]),l=parse(x.major[k]);
  const mean=t0+(27+90*k)*Y/360*day,meanEnd=t0+(45+90*k)*Y/360*day;
  const hybrid=q+Y/30*day,meanObserved=t0+(27+90*k)*observedY/360*day;
  const fixed=l-18*day,localRatio=l-Y/20*day;
  return {season,longitude:[297,27,117,207][k],trueSoil:fmt(t),mean:fmt(mean),hybrid:fmt(hybrid),fixed18:fmt(fixed),localRatio:fmt(localRatio),actualSeasonStart:fmt(l),meanSeasonStart:fmt(meanEnd),meanMinusTrueDays:delta(mean,t),hybridMinusTrueHours:delta(hybrid,t)*24,meanObservedMinusMeanMinutes:delta(meanObserved,mean)*1440,meanCivilDiff:d(mean)-d(t),hybridCivilDiff:d(hybrid)-d(t),fixedCivilDiff:d(fixed)-d(t),localRatioCivilDiff:d(localRatio)-d(t),meanDurationDays:delta(meanEnd,mean),hybridDurationDays:delta(l,hybrid),trueDurationDays:delta(l,t),trueCivilLength:d(l)-d(t),hybridCivilLength:d(l)-d(hybrid),minorToTrueDays:delta(t,q)};
 });
 const span=rows.map(r=>r.meanMinusTrueDays);return {year:x.year,observedY,rows,totalTrueDuration:rows.reduce((a,r)=>a+r.trueDurationDays,0),totalHybridDuration:rows.reduce((a,r)=>a+r.hybridDurationDays,0),totalMeanDuration:Y/5,minimumMaxErrorAfterCommonMeanShiftDays:(Math.max(...span)-Math.min(...span))/2};
});
// 1873 NAOJ comparison table: Tenpo recomputation & published Meiji 6 are same for soil times.
// These are historical-clock transcriptions at Tokyo mean solar time, no conversion to JST.
const historicalInput=[
 ['1873-01-05 14:26','1873-01-17 09:09','1873-01-17 09:04'],
 ['1873-04-05 02:23','1873-04-17 08:17','1873-04-17 08:26'],
 ['1873-07-07 12:10','1873-07-20 02:11','1873-07-20 02:14'],
 ['1873-10-08 14:46','1873-10-20 17:04','1873-10-20 17:00']
];
const historic=historicalInput.map(([anchor,published,modern],k)=>{
 const a=parse(anchor),p=parse(published),m=parse(modern),h=a+Y/30*day;
 return {season:names[k],anchor,published,modern,earlyTenpoHybrid:fmt(h),hybridMinusPublishedMinutes:delta(h,p)*1440,modernMinusPublishedMinutes:delta(m,p)*1440,hybridCivilDiff:d(h)-d(p),modernCivilDiff:d(m)-d(p)};
});
const rows=modern.flatMap(x=>x.rows);
const count=k=>rows.filter(r=>r[k]!==0).length;
const summary={meanCivilMismatch:count('meanCivilDiff'),hybridCivilMismatch:count('hybridCivilDiff'),fixedCivilMismatch:count('fixedCivilDiff'),localRatioCivilMismatch:count('localRatioCivilDiff'),maxHybridErrorHours:Math.max(...rows.map(r=>Math.abs(r.hybridMinusTrueHours))),maxMeanErrorDays:Math.max(...rows.map(r=>Math.abs(r.meanMinusTrueDays))),historicalHybridCivilMismatch:historic.filter(r=>r.hybridCivilDiff!==0).length};
const checks={meanTimeShare:modern.every(x=>Math.abs(x.totalMeanDuration-Y/5)<1e-8),trueAngleShare:rows.every(r=>((r.longitude+18)%360)===[315,45,135,225][names.indexOf(r.season)]),trueDurationEqualMean:modern.every(x=>Math.abs(x.totalTrueDuration-Y/5)<1/1440),meanCivilAll:summary.meanCivilMismatch===0,hybridCivilAll:summary.hybridCivilMismatch===0,commonShiftCanClose:modern.every(x=>x.minimumMaxErrorAfterCommonMeanShiftDays<1/1440),yearLengthSensitivityUnderMinute:rows.every(r=>Math.abs(r.meanObservedMinusMeanMinutes)<10),historicalEarlyHybridWithin10min:historic.every(r=>Math.abs(r.hybridMinusPublishedMinutes)<=10),historicalModernWithin10min:historic.every(r=>Math.abs(r.modernMinusPublishedMinutes)<=10)};
console.log(JSON.stringify({scope:'2024–25 NAOJ tabulated apparent longitude crossings, same JST; fixed Tenpo Y; winter anchor fixed actual solstice; earlier hybrid and mean counterfactuals; 1873 Tokyo mean solar time separate historical comparison; no independent ephemeris calculation',Y,modern,historic,summary,checks},null,2));
