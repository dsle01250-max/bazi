import {readFileSync} from 'node:fs';
const read=p=>JSON.parse(readFileSync(new URL('../'+p,import.meta.url),'utf8'));
function run(sex,prev){
 const map=new Map(sex.map(x=>[x.pillar,x])), ix=new Map(sex.map(x=>[x.i,x])),mod=(x,n)=>((x%n)+n)%n,cycle="木火土金水";
 const elem=p=>map.get(p).element,sub=p=>Math.floor(map.get(p).i/2),rel=(a,b)=>["同","我生","我克","克我","生我"][mod(cycle.indexOf(elem(b))-cycle.indexOf(elem(a)),5)];
 const birth=["庚寅","丙戌","甲午","戊辰"],host=prev.hosts.find(x=>x.p==="庚寅");
 const fixed=ix.get(mod(map.get(birth[1]).i-9,60)).pillar;
 const vector=p=>birth.map(x=>rel(x,p));
 const describe=p=>({pillar:p,element:elem(p),pair:sub(p),relationFromBirth:vector(p),fetusGeneratesYear:rel(birth[0],p)==="生我",explicitWoodTrigger:host.targets.includes(p)});
 // Reuse frozen GZ101 membership and GZ100 offsets; adjacent labels from Song month starts and five-tiger month sequence, no ephemeris recalculation.
 const offsets=Array.from({length:40},(_,i)=>243+i);
 const rows=offsets.map(k=>{const lunar=k>=253?"戊寅":"己卯",solar=k<=272?"戊寅":"丁丑";return {k,lunar:describe(lunar),solar:describe(solar),equalPillar:lunar===solar,equalPair:sub(lunar)===sub(solar),equalElement:elem(lunar)===elem(solar),equalVector:JSON.stringify(vector(lunar))===JSON.stringify(vector(solar)),fetusGeneratesYearChanged:(rel(birth[0],lunar)==="生我")!==(rel(birth[0],solar)==="生我")};});
 const offsetsCases=[{days:300,date:"1170-01-01 Julian",day:"甲午",longitude:287.542352,lunar:"丁丑",solar:"丁丑"},{days:275,date:"1170-01-26 Julian",day:"己未",longitude:312.910046,lunar:"戊寅",solar:"丁丑"},{days:270,date:"1170-01-31 Julian",day:"甲子",longitude:317.955731,lunar:"戊寅",solar:"戊寅"}].map(x=>({...x,lunarResult:describe(x.lunar),solarResult:describe(x.solar)}));
 const legacyCases=[["1408-02-12 Julian","戊子","甲寅","乙巳","甲辰"],["1468-01-28 Julian","戊子","甲寅","乙巳","甲辰"],["2026-02-04 12UT","丙午","庚寅","辛巳","庚辰"],["2026-03-04 12UT","丙午","庚寅","辛巳","辛巳"],["2026-08-20 12UT","丙午","丙申","丁亥","丙戌"]].map(([date,y,m,a,b])=>({date,y,m,fixed:a,day300:b,samePillar:a===b,samePair:sub(a)===sub(b),sameElement:elem(a)===elem(b),sameYearRelation:rel(y,a)===rel(y,b),fixedYearRelation:rel(y,a),day300YearRelation:rel(y,b)}));
 const count=k=>rows.filter(x=>x[k]).length;
 const summary={n:rows.length,pillar:count("equalPillar"),pair:count("equalPair"),element:count("equalElement"),relationVector:count("equalVector"),generatesYearChanged:count("fetusGeneratesYearChanged"),lunarWoodTrigger:rows.filter(x=>x.lunar.explicitWoodTrigger).length,solarWoodTrigger:rows.filter(x=>x.solar.explicitWoodTrigger).length,legacyPillarSame:legacyCases.filter(x=>x.samePillar).length,legacyPairSame:legacyCases.filter(x=>x.samePair).length,legacyElementSame:legacyCases.filter(x=>x.sameElement).length};
 const shift=sex.map(x=>{const a=ix.get(mod(x.i-9,60)).pillar,b=ix.get(mod(x.i-10,60)).pillar;return {month:x.pillar,fixed:a,day300Minus10:b,samePair:sub(a)===sub(b),sameElement:elem(a)===elem(b)}});
 const shiftSummary={n:shift.length,samePair:shift.filter(x=>x.samePair).length,sameElement:shift.filter(x=>x.sameElement).length};
 const sanity={year:"辛未",month:"壬辰",fetus:"癸未",yearElement:elem("辛未"),fetusElement:elem("癸未"),relation:rel("辛未","癸未"),sameBranch:true};
 const assertions={oldFixed:fixed==="丁丑",oldLunarRange:rows.filter(x=>x.lunar.pillar==="戊寅").length===30,oldSolarRange:rows.filter(x=>x.solar.pillar==="戊寅").length===30,oldOverlap:summary.pillar===20,coarse30:summary.pair===30&&summary.element===30&&summary.relationVector===30,relationFlip10:summary.generatesYearChanged===10,oldExamples:legacyCases.every(x=>x.samePair&&x.sameElement&&x.sameYearRelation),shiftPair30:shiftSummary.samePair===30,sourceSanity:sanity.relation==="克我"};
 return {scope:"Conditional 5722 transcription, Song proxy calendar, stored GZ100/101 dates and GZ557 cases; no fresh ephemeris or clinical conception data. Subtype indexed by adjacent pair in stored sexagenary table. Direction relative to birth pillar. Explicit GZ617 wood subtype trigger is not a general natal interpretation. GZ557 modern/year candidates not independent ancient charts.",birth,recordedFetus:describe("戊寅"),fixed:describe(fixed),offsetsCases,rows,summary,legacyCases,shift,shiftSummary,sanity,assertions};
}
const out=run(read('原始证据/GZ614_五方配筹与纳音实际输出_chatgpt.json').sex,read('原始证据/GZ617_五位置纳音触发与胎元实际输出_chatgpt.json'));if(!Object.values(out.assertions).every(Boolean))throw Error('assertion');console.log(JSON.stringify(out,null,2));
