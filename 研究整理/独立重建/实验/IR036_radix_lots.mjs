const mod=(x,n)=>(x%n+n)%n;
const lot=(a,s,l,k)=>mod(a+k*(l-s),21600),A=290*60,target=38*60;
const lots=[["text",30*60+25,122*60],["Mumtahan",30*60+35,138*60+47],["Battani",30*60+26,138*60+50],["direction lunar value + text solar",30*60+25,152*60]].map(([source,s,l])=>({source,s,l,plus:lot(A,s,l,1),minus:lot(A,s,l,-1),plusResidual:mod(lot(A,s,l,1)-target+10800,21600)-10800,minusResidual:mod(lot(A,s,l,-1)-target+10800,21600)-10800}));
const zodiac=["Aries","Taurus","Gemini","Cancer","Leo","Virgo","Libra","Scorpio","Sagittarius","Capricorn","Aquarius","Pisces"];
const radix={A:9,M:7},rows=[
{id:"6 A",year:622,preEquinox:true,anchor:"A",observed:11},
{id:"6 M",year:622,preEquinox:true,anchor:"M",observed:9},
{id:"10 A",year:630,preEquinox:false,anchor:"A",observed:8},
{id:"10 M",year:630,preEquinox:false,anchor:"M",observed:6},
{id:"12 A",year:632,preEquinox:false,anchor:"A",observed:10}
].map(x=>{const n=x.year-(x.preEquinox?1:0)-571,base=radix[x.anchor];return {...x,n,base,predicted:mod(base+n,12),civilYear:mod(base+x.year-571,12),wrongAnchor:mod(radix[x.anchor==="A"?"M":"A"]+n,12),reverse:mod(base-n,12),predictedName:zodiac[mod(base+n,12)]}});
const global=[
{id:4,year:609,observed:10},
{id:6,year:621,observed:9},
{id:8,year:630,observed:6}
].map(x=>({...x,from571:mod(8+x.year-571,12),from6:mod(9+x.year-621,12),implied571:mod(x.observed-(x.year-571),12)}));
const china={s:0,h:9,M:mod(0+3-9,12),operator:"s+3-h mod12",comparison:"fixed anchor plus signed displacement; distinct input clock and address convention"};
// Frozen explicit endpoint/gate comparison, conditional common direction/anchor; no historical numeric Chinese lot.
const gateRows=[
["brothers","Saturn","Jupiter",false,false],
["wife/Hermes male marriage","Saturn","Venus",false,false],
["husband/Hermes female marriage","Venus","Saturn",false,false],
["children","Jupiter","Saturn",false,true],
["property","lord2","cusp2",false,true],
["father/parents Saturn branch","Sun","Saturn",true,true],
["mother","Venus","Moon",true,true],
["Spirit","Moon","Sun",true,true]
].map(([role,from,to,chinaReverse,arabReverse])=>({role,from,to,chinaReverse,arabReverse,dayPairMatch:true,nightPairMatch:chinaReverse===arabReverse}));
const checks={textFails:Math.abs(lots[0].plusResidual)>900&&Math.abs(lots[0].minusResidual)>900,recomputedFitsWithinDegree:lots.slice(1,3).every(x=>Math.abs(x.plusResidual)<60&&Math.abs(x.minusResidual)>60),directionValueFails:Math.abs(lots[3].plusResidual)>800,reflection:lots.every(x=>mod(x.plus+x.minus-2*A,21600)===0),radixAll:rows.every(x=>x.predicted===x.observed),civilYearFails:rows.filter(x=>x.civilYear===x.observed).length===3,anchorFails:rows.every(x=>x.wrongAnchor!==x.observed),reverseFails:rows.every(x=>x.reverse!==x.observed),globalConflict:global[0].from571===global[0].observed&&global[1].from571!==global[1].observed&&global[2].from6===global[2].observed,china:china.M===6,gateNotUniversal:gateRows.filter(x=>x.nightPairMatch).length===6};
if(!Object.values(checks).every(Boolean))throw Error(JSON.stringify(checks));
const result={scope:"published textual chart values and editor reconstructions, not independent ephemerides or predictive validation; selected endpoint-pair comparison not historical transmission proof",lots,radix,rows,global,china,gateRows,checks};
console.log(JSON.stringify(result,null,2));
