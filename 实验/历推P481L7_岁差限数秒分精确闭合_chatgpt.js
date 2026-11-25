// Exact audit of the L146 "歲差，以限數乘之...為秒分" at the P410 11/120 band.
const N=96961740n,S=1110343n,U=3040n,B=12160n,C=4441519n,year=4n*S,precession=C-year;
const winter=n=>(54n*B+4n*n*S)%C;
let checked=0;
for(let k=-3n;k<=123n;k++){
 const a=winter(N+k),b=winter(N+k+1n);
 if(!(a>=5n*B&&a<10n*B&&b>=5n*B&&b<10n*B))throw Error("band");
 if(a-b!==precession)throw Error("RA step");
 // Huangdao coordinate, denominator 120*B. J=(11*w+5)/120 for w in [5,10].
 const h=109n*a-5n*B,h2=109n*b-5n*B;
 const required=C*120n+h2-h;
 const literal=year*120n+11n*precession; // 24 terms each Y/24+precession*11/(120*24)
 if(required!==literal)throw Error("annual closure");
 checked++;
}
const report={checked,precessionNumerator:String(precession),annualCorrectionNumerator:String(11n*precession),annualCorrectionDenominator:String(120n*B),termCorrectionNumerator:String(11n*precession),termCorrectionDenominator:String(24n*120n*B),annualCorrection:Number(11n*precession)/Number(120n*B),termCorrection:Number(11n*precession)/Number(24n*120n*B),termCorrectionSeconds:Number(11n*precession)/480,first:String(winter(N)),last:String(winter(N+124n))};
console.log(JSON.stringify(report,null,2));
