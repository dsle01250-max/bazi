// IR110: calendar conversion of printed pedagogical examples, not biographical data.
// Source: Yuan, 新校命理探原 printed pp.22-24, text layer only;
// date mappings from HKO calendar PDF screenshots (1912,13,14,15,19,23).
const D=86400000;
const day=s=>Date.parse(s+"T00:00:00Z")/D;
const date=x=>new Date(Math.floor(x+1e-9)*D).toISOString().slice(0,10);
const lunarAnniversary={
 "1912-02-26":{0:"1912-02-26",3:"1915-02-22",7:"1919-02-09"},
 "1913-02-04":{0:"1913-02-04",1:"1914-01-24",10:"1923-02-14"}
};
const inputs=[
 {id:"阳男",birth:"1912-02-26",bh:8,term:"1912-03-06",th:6,observed:"1915-02-12",literalYear:3,literalDeficit:10,termSource:"source 惊蛰 卯时"},
 {id:"阴女",birth:"1913-02-04",bh:20,term:"1913-03-06",th:12,observed:"1923-01-05",literalYear:10,literalDeficit:40,termSource:"source 惊蛰 午时"},
 {id:"阴男",birth:"1913-02-04",bh:20,term:"1913-02-04",th:18,observed:"1913-02-14",literalYear:1,literalDeficit:350,termSource:"source 立春 酉时"},
 {id:"阳女",birth:"1912-02-26",bh:8,term:"1912-02-05",th:12,observed:"1919-01-20",literalYear:7,literalDeficit:20,termSource:"source 立春 午时"}
];
const rows=inputs.map(r=>{
 const b=day(r.birth),gapHours=Math.abs((day(r.term)-b)*24+r.th-r.bh),q=gapHours*5,n=Math.round(q/360),delta=q-360*n;
 const a=day(lunarAnniversary[r.birth][n]),l=day(lunarAnniversary[r.birth][r.literalYear])-r.literalDeficit;
 const g=new Date(r.birth+"T00:00:00Z");g.setUTCFullYear(g.getUTCFullYear()+n);
 const predictions={fixed360:b+q,meanSolar:b+r.bh/24+q/360*365.2422,GregorianAnniversary:g.getTime()/D+delta,lunarNearestAnniversary:a+delta,lunarLiteralDeficit:l};
 return {...r,gapHours,normalizedDays:q,nearestYear:n,residualDays:delta,lunarAnniversary:date(a),actualElapsed:day(r.observed)-b,predictions:Object.fromEntries(Object.entries(predictions).map(([k,v])=>[k,{date:date(v),residual:Math.floor(v+1e-9)-day(r.observed)}]))};
});
const counts=Object.fromEntries(Object.keys(rows[0].predictions).map(k=>[k,rows.filter(r=>r.predictions[k].residual===0).length]));
// Synthetic text case: 13 months, six short in the first 12, last month length unspecified.
// Count all 2^13 possible length patterns; compare alternative meaning of "six short".
let first12={n:0,exact:0},all13={n:0,exact:0,offsets:{}};
for(let mask=0;mask<8192;mask++){
 const lengths=Array.from({length:13},(_,i)=>30-((mask>>i)&1));
 const m=lengths.slice(0,12).reduce((a,b)=>a+b,0),total=lengths.reduce((a,b)=>a+b,0);
 if(m===354){first12.n++;first12.exact+=+(m+6===360)}
 if(total===384){all13.n++;all13.exact+=+(m+6===360);const d=m+6-360;all13.offsets[d]=(all13.offsets[d]||0)+1;}
}
const leap={year:1914,first:"1914-01-26",twelfthMonthStart:"1915-01-15",nextYear:"1915-02-14",first12Months:day("1915-01-15")-day("1914-01-26"),fullYear:day("1915-02-14")-day("1914-01-26"),plusSix:date(day("1915-01-15")+6),elapsedWithCorrection:day("1915-01-15")+6-day("1914-01-26")};
const result={scope:"Yuan four dated instructional cases, not ancient historical observations; HKO dates; source hours, not independently verified ancient/modern solar term times; nearest-year rule conditional",rows,counts,synthetic:{first12,all13},leap};
if(rows.some(r=>r.normalizedDays!==360*r.literalYear-r.literalDeficit)||counts.lunarNearestAnniversary!==4||counts.lunarLiteralDeficit!==3||leap.elapsedWithCorrection!==360)throw Error("regression");
console.log(JSON.stringify(result,null,2));
