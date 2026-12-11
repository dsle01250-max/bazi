function run(){
const t=(d,h=0,m=0,s=0)=>60*(86400*d+3600*h+60*m+s), arc=(d,m=0,s=0)=>3600*d+60*m+s;
const M=t(29,12,44,3)+9,root=t(37,16,25,21),rootB=t(55,3,44,8)+t(42,12,41,13),P10=t(295,7,20,31),W=t(14,18,22,2);
const A=root+P10+W,B=rootB+P10+W,march=root+4.5*M,year=t(354,8,48,38);
const mod=(x,n)=>(x%n+n)%n;
const moon=mod(arc(2480,59,53)+arc(197,46,23),1296000),moon2=arc(162,29,17)-arc(3,43,11);
const checks={rootCongruence:rootB-root===t(60),septemberA:A===t(347,18,7,54),septemberB:B===t(407,18,7,54),printedBConflict:B-t(403,18,7,54)===t(4),sameSexagenary:mod(A,t(60))===mod(B,t(60)),tenMonthRounding:Math.abs(P10-10*M)<=60,halfMonthRounding:Math.abs(W-M/2)<=60,marchWithinOneSecond:Math.abs(march-t(170,13,43,36))<60,annualClosure:Math.abs(year-12*M)<=60,moonAnomaly:moon===arc(158,46,16),moonStageConflict:moon-moon2===10};
if(!Object.values(checks).every(Boolean))throw Error(JSON.stringify(checks));
return {scope:"Time unit 1/60 second (half-unit retained for half month); angles arcseconds; conditional shared native first-mean-conjunction root, not an independent absolute historical ephemeris. Sexagenary index uses source numbering.",M,root,rootB,A,B,septemberModulo:mod(A,t(60)),printedBResidualDays:(B-t(403,18,7,54))/t(1),march,marchResidualSeconds:(march-t(170,13,43,36))/60,tenMonthResidualSeconds:(P10-10*M)/60,halfMonthResidualSeconds:(W-M/2)/60,annualResidualSeconds:(year-12*M)/60,moonAnomalyArcsec:moon,moonBackFromSecondArcsec:moon2,moonStageResidualArcsec:moon-moon2,moonInterpolationResidualArcsec:arc(1,55,7)-298*(46+16/60)/60-arc(1,51,20),checks};}
console.log(JSON.stringify(run(),null,2));
