// GZ64 exact decimal identities + phase/reindexing diagnostics, no absolute epoch fit.
const Y=365242500n,P=29530593n,C=365.2575,F=1e6,excess=Y-12n*P,ziNum=excess*6n;
const Yd=Number(Y)/F,Pd=Number(P)/F,Z=Number(ziNum)/5/F;
const wrap=x=>((x+180)%360+360)%360-180;
const rates={rahu:-1800/93,apogee:2520/62,zi:Z*360/C};
const table=Object.entries(rates).map(([k,v])=>({k,annual:v,month:v/12,day:v/Yd,delta60:v/Yd*60,deltaLunarMonth:v*Pd/Yd}));
const close=[28,80,84].map(n=>({years:n,ziDegrees:n*Z,cycles:n*Z/C,residual:wrap(n*rates.zi)}));
const phases=[93,62,28,80].map(n=>({n,meanLunations:n*Yd/Pd,extra:n*(Yd/Pd-12)}));
const pair=Object.entries(rates).map(([k,v])=>({k,repeatYearLabelShift:v/12,serialShift19:wrap(7*v/12),lunarMonthAdvance:v*Pd/Yd,oneMonthShiftDifference:v/12-v*Pd/Yd}));
console.log(JSON.stringify({excess:Number(excess)/F,Z,ratio:Z/11.875384,dayZi:Z/Yd,cycleZi:C/Z,close,table,phases,pair},null,2));if(excess!==10875384n)throw Error("year remainder");
if(excess*6n!==65252304n)throw Error("GZ64 regression");