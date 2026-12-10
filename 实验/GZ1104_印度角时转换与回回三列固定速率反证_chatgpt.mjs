function run(data){
 const rs=data.map(([sign,h,a,t])=>({sign,h,a,t,rate:.4*a/t,lo:.4*(a-.5)/(t+.5),hi:.4*(a+.5)/(t-.5),t12:a*.4/12,err12:a*.4/12-t}));
 const bounds=r=>({lo:Math.max(...r.map(x=>x.lo)),hi:Math.min(...r.map(x=>x.hi))});
 const groups={all:bounds(rs),cancerEarly:bounds(rs.filter(x=>x.sign==="Cancer"&&x.h<=6)),cancerLate:bounds(rs.filter(x=>x.sign==="Cancer"&&x.h>=7)),noon:bounds(rs.filter(x=>x.h===12)),capEarly:bounds(rs.filter(x=>x.sign==="Capricorn"&&x.h<=7)),capLate:bounds(rs.filter(x=>x.sign==="Capricorn"&&x.h>=8))};
 const points=rs.flatMap(x=>[x.lo,x.hi]);const best=points.map(v=>({rate:v,count:rs.filter(x=>x.lo<=v&&v<=x.hi).length})).sort((a,b)=>b.count-a.count)[0];
 const aq=rs.find(x=>x.sign==="Aquarius");
 const cap7=rs.find(x=>x.sign==="Capricorn"&&x.h===7);
 const checks=[rs.length===20,groups.all.lo>groups.all.hi,groups.cancerEarly.lo<=groups.cancerEarly.hi,groups.cancerLate.lo>groups.cancerLate.hi,groups.cancerEarly.hi<groups.cancerLate.lo,aq.t===75&&aq.a===2100,cap7.a-2480===61,best.count<rs.length,rs.filter(x=>Math.abs(x.err12)<=.5).length<rs.length];
 if(!checks.every(Boolean))throw Error(JSON.stringify({groups,checks,best,rs}));
 return {data,rs,groups,best,checks,rate12Matches:rs.filter(x=>Math.abs(x.err12)<=.5).length,sourceNote:"Cancer reused GZ1103 right values; all remaining 12 values transcribed from Lee2025 p468; Aquarius corrected angle 35′ (not raw zero); cap7 right 42′21″ vs reflected 41′20″; rounded intervals are diagnostic, not native quantization proof"};
}
const data=[["Cancer",4,2353,104],["Cancer",5,2420,107],["Cancer",6,2487,109],["Cancer",7,2549,91],["Cancer",8,2605,92],["Cancer",9,2369,85],["Cancer",10,1897,68],["Cancer",11,1118,40],["Capricorn",6,2400,107],["Capricorn",7,2541,109],["Capricorn",8,2537,91],["Capricorn",9,2370,85],["Capricorn",10,1918,69],["Capricorn",11,1026,36],["Leo",12,200,7],["Virgo",12,623,22],["Libra",12,932,33],["Scorpio",12,1275,46],["Sagittarius",12,790,28],["Aquarius",6,2100,75]];
console.log(JSON.stringify(run(data),null,2));
