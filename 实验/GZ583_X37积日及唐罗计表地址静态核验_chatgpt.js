// Static integer date and source-address audit; no ephemeris or production calendar.
function jdn(y,m,d,g){const a=Math.floor((14-m)/12),Y=y+4800-a,M=m+12*a-3;return d+Math.floor((153*M+2)/5)+365*Y+Math.floor(Y/4)+(g?-Math.floor(Y/100)+Math.floor(Y/400)-32045:-32083)}
const epoch=1962169,record=2120660,stated=158492;
const x37={epoch,record,stated,inclusive:record-epoch+1,exclusive:record-epoch,julian1094Jan19:jdn(1094,1,19,false),gregorian1094Jan19:jdn(1094,1,19,true)};
if(x37.inclusive!==stated||x37.julian1094Jan19!==record)throw Error("X37 source arithmetic");
const date930={julianOct3:jdn(930,10,3,false),gregorianOct3:jdn(930,10,3,true),gregorianOct8:jdn(930,10,8,true),julianSep28:jdn(930,9,28,false)};
if(date930.julianOct3!==date930.gregorianOct8||date930.gregorianOct3!==date930.julianSep28)throw Error("calendar conversion");
const row32=["女7","女5","女4","女2","女0","牛7","牛5","牛4","牛2","牛0","斗女三(原文待校)","斗20"];
const elapsed=930-806,r=(elapsed%93)+1;
const addresses=[8,9].map(m=>({month:m,rahu:row32[m-1]}));
const moon={printed:[22073,15873],difference:22073-15873,cycles:225,ratio:(22073-15873)/225,comparisonOnly:{songNominal:200873.099/7290,deltaDays:6200/225-200873.099/7290}};
const result={x37,date930,rahu:{elapsed,row:r,fullRow:row32,conditionalAddresses:addresses},moon,coverage:{start:1120,end:1207,inclusive:1207-1120+1,birth1170Index:1170-1120+1}};console.log(JSON.stringify(result,null,2));