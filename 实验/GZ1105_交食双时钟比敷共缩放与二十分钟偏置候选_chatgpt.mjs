function run(prior,fresh){
 const v=11.2, predict=a=>.4*a/v;
 const early=prior.filter(([s,h])=>s==="Cancer"&&h<=6||s==="Capricorn"&&h<=7);
 const train=early.filter(r=>r[0]==="Cancer");
 const offset=train.reduce((s,r)=>s+r[3]-predict(r[2]),0)/train.length;
 const evaluate=([s,h,a,t,flag])=>({s,h,a,t,flag,ordinary:t-predict(a),add20:t-(predict(a)+20),addFit:t-(predict(a)+offset),multiply125:t-1.25*predict(a)});
 const earlyResults=early.map(r=>evaluate([...r,true])), freshResults=fresh.map(evaluate);
 const altCap=evaluate(["Capricorn reflected",7,2480,109,true]);
 const rms=(r,key)=>Math.sqrt(r.reduce((s,x)=>s+x[key]**2,0)/r.length);
 const stats={early:rms(earlyResults,"ordinary"),add20:rms(earlyResults,"add20"),multiply125:rms(earlyResults,"multiply125"),heldOrdinary:rms(freshResults.filter(r=>!r.flag),"ordinary"),heldAll20:rms(freshResults,"add20"),heldGated:rms(freshResults.map(r=>({...r,gated:r.flag?r.add20:r.ordinary})),"gated")};
 const rates={node:-191,epicycle:13*3600+4*60,solarAnomaly:3548};
 const retime=[7,40,75,109,118].map(t=>({t,...Object.fromEntries(Object.entries(rates).map(([k,r])=>[k,r*t/1440]))}));
 // Under same nonzero scaler c, cross-product is zero, ratio preserved; time is unscaled in original use-table recipe.
 const scales=[0,.05,.1,.2].map(b=>({b,L:2353*(1+b),B:1600*(1+b),T:104,cross:2353*(1600*(1+b))-1600*(2353*(1+b))}));
 const checks=[early.length===5,freshResults.length===14,stats.add20<stats.early,stats.add20<stats.multiply125,Math.abs(freshResults[0].add20)<1, freshResults.filter(x=>!x.flag&&x.t>=100).length>=4,stats.heldGated<stats.heldAll20,Math.abs(retime[4].node+191*118/1440)<1e-12,scales.every(x=>Math.abs(x.cross)<1e-8),scales.every(x=>x.T===104)];
 if(!checks.every(Boolean))throw Error(JSON.stringify({checks,stats,freshResults}));
 return {v,offset,earlyResults,freshResults,altCap,stats,rates,retime,scales,checks,scope:"Descriptive magnitude diagnostic; v inherited from GZ1104 Aquarius corrected ratio, offset20 rounded exploratory, holdout rows independently transcribed in this turn but same printed table; gate on selected anomalous rows post hoc, not historical operator; synthetic scaling and retiming only"};
}
const prior=[["Cancer",4,2353,104],["Cancer",5,2420,107],["Cancer",6,2487,109],["Cancer",7,2549,91],["Cancer",8,2605,92],["Cancer",9,2369,85],["Cancer",10,1897,68],["Cancer",11,1118,40],["Capricorn",6,2400,107],["Capricorn",7,2541,109],["Capricorn",8,2537,91],["Capricorn",9,2370,85],["Capricorn",10,1918,69],["Capricorn",11,1026,36],["Leo",12,200,7],["Virgo",12,623,22],["Libra",12,932,33],["Scorpio",12,1275,46],["Sagittarius",12,790,28],["Aquarius",6,2100,75]];
const fresh=[["Sagittarius",6,2760,118,true],["Sagittarius",7,2797,100,false],["Sagittarius",8,2802,101,false],["Leo",4,2700,96,false],["Leo",5,2734,98,false],["Leo",6,2794,100,false],["Scorpio",6,2927,104,false],["Scorpio",7,2985,106,false],["Scorpio",8,2984,106,false],["Libra",6,2927,105,false],["Gemini",4,1660,59,false],["Gemini",5,1733,62,false],["Gemini",6,1792,64,false],["Gemini",7,1914,68,false]];
console.log(JSON.stringify(run(prior,fresh),null,2));
