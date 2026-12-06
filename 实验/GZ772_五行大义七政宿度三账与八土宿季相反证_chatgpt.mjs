import {readFileSync} from 'node:fs';
function run(old,comb){
const checks=[],ok=(n,v)=>{if(!v)throw Error(n);checks.push(n)},sum=xs=>xs.reduce((a,b)=>a+b,0),bs=[..."子丑寅卯辰巳午未申酉戌亥"],groups=["東","北","西","南"],es=["木","水","金","火"];
const src=[
["角",2,12,"辰","木","木"],["亢",4,9,"辰","火","水"],["氐",4,15,"卯","金","水"],["房",6,5,"卯","土","土"],["心",3,5,"卯","木","火"],["尾",9,18,"寅","水","水"],["箕",4,11,"寅","金","土","木"],
["斗",6,26,"丑","木","木"],["牛",6,8,"丑","木","木"],["女",4,12,"子","水","火"],["虚",2,11,"子","水","金"],["危",3,17,"子","水","火"],["室",2,16,"亥","木","土"],["壁",2,9,"亥","金","水"],
["奎",16,16,"戌","金","火"],["婁",3,12,"戌","水","火"],["胃",3,14,"酉","木","水"],["昴",7,11,"酉","火","金"],["畢",8,10,"酉","金","水"],["觜",3,2,"申","火","土"],["參",10,9,"申","火","土"],
["井",8,33,"未","火","水"],["鬼",5,4,"未","水","火"],["柳",8,15,"午","水",null,null,"火"],["星",7,7,"午","火","水"],["張",6,18,"午","水","水"],["翼",22,18,"巳","木","金"],["軫",4,17,"巳","木","土"]];
let cum=0;const rows=src.map(([name,stars,degree,branch,warm,cold,extra,autumn],i)=>{const start=cum;cum+=degree;return{i,name,stars,degree,branch,group:groups[Math.floor(i/7)],overall:es[Math.floor(i/7)],soil:i%7<2,warm,autumn:autumn??cold,winter:cold,extra:extra??null,start,end:cum}});
const totals=groups.map((g,i)=>{let rr=rows.filter(x=>x.group===g);return{group:g,sourceStars:[32,35,51,65][i],starSum:sum(rr.map(x=>x.stars)),printDegrees:[75,98,80,105][i],kyotoDegrees:[75,98,80,112][i],degreeSum:sum(rr.map(x=>x.degree)),soilDegrees:sum(rr.filter(x=>x.soil).map(x=>x.degree))}});
ok("native totals and detailed counts kept distinct",sum(totals.map(x=>x.printDegrees))===358&&sum(totals.map(x=>x.kyotoDegrees))===365&&cum===360);
ok("individual star counts differ from headline counts",totals.map(x=>x.starSum).join()==="32,25,50,60"&&sum(totals.map(x=>x.sourceStars))===183);
const fibers=bs.map(branch=>({branch,rows:rows.filter(x=>x.branch===branch).map(x=>x.name),soil:rows.filter(x=>x.branch===branch&&x.soil).map(x=>x.name),degree:sum(rows.filter(x=>x.branch===branch).map(x=>x.degree))}));
ok("twelve branch partition four triples and eight pairs",fibers.filter(x=>x.rows.length===3).map(x=>x.branch).join("")==="子卯午酉"&&fibers.filter(x=>x.rows.length===2).length===8);
ok("all eight aggregate soil mansions are exactly four seasonal branches",fibers.filter(x=>x.soil.length).map(x=>x.branch).join("")==="丑辰未戌"&&fibers.filter(x=>x.soil.length).every(x=>x.soil.length===x.rows.length));
ok("aggregate soil arc totals 120, not 72, unequal quadrant allocations",sum(totals.map(x=>x.soilDegrees))===120&&new Set(totals.map(x=>x.soilDegrees)).size===4);
const labels=["木","火","土","金","水"],seasonTables=["warm","autumn","winter"].map(field=>({field,weights:Object.fromEntries([...labels,"未指定"].map(e=>[e,sum(rows.filter(x=>(x[field]??"未指定")===e).map(x=>x.degree))])),soil:rows.filter(x=>x[field]==="土").map(x=>x.name)}));
ok("detailed seasonal soil labels distinct from aggregate eight",seasonTables[0].weights.土===5&&seasonTables[1].weights.土===60&&seasonTables[2].weights.未指定===15&&seasonTables.every(t=>t.soil.every(n=>!rows.find(x=>x.name===n).soil)));
const fold=bs.map((z,i)=>({branch:z,star:Math.min(i,12-i)+1,element:old.elements[Math.min(i,12-i)],mansionSoil:fibers[i].soil.length>0}));
ok("frozen seven-star scheme maps all 60 day branches and contains four seasonal earth branches",old.rows.every(x=>x.n===fold[x.b].star)&&fold.filter(x=>x.mansionSoil).every(x=>x.element.includes("土")));
ok("seven-star earth includes extra four branches beyond mansion earth",fold.filter(x=>x.element.includes("土")).length===8);
const Y=365.25,L=13.25,S=1,syn=Y/(L-S),four=29+499/940,moon={year:Y,moonRate:L,sunRate:S,synodic:syn,comparison:four,deltaDays:syn-four,cycles19:19*(L-S),chapterMonths:235,requiredMoonRate:S+235/19};
ok("literal constant speed incompatible with four-division 19 years 235 months",Math.abs(moon.cycles19-232.75)<1e-10&&moon.deltaDays>0.28&&moon.deltaDays<0.29);
const eps=23.7,rad=Math.PI/180,az=(lat,d)=>Math.acos(Math.sin(d*rad)/Math.cos(lat*rad))/rad,latitudes=[0,20,40,55].map(lat=>({lat,spring:az(lat,0),summer:az(lat,eps),winter:az(lat,-eps),summerDeviation:az(lat,eps)-60,winterDeviation:az(lat,-eps)-120}));
const exactLat=Math.acos(2*Math.sin(eps*rad))/rad;
ok("fixed sunrise centers are latitude-specific under ideal geometric horizon",latitudes.every(x=>Math.abs(x.spring-90)<1e-10&&Math.abs(x.summer+x.winter-180)<1e-10)&&Math.abs(az(exactLat,eps)-60)<1e-10);
const anchors=[{season:"春",rise:"卯",set:"酉",dusk:"昴1",dawn:"斗12",other:"鳥"},{season:"夏",rise:"寅",set:"戌",dusk:"心5",dawn:"室10",other:"心"},{season:"秋",rise:"卯",set:"酉",dusk:"女4",dawn:"井11",other:"虚"},{season:"冬",rise:"辰",set:"申",dusk:"奎1",dawn:"氐9",other:"昴"}];
ok("only summer exact named dusk label across two quotations",anchors.filter(x=>x.dusk.startsWith(x.other)).length===1);
return{scope:"Kyoto Wuxing Dayi v4 L41–70, NLC pp71–77 and p70 previous read. Source numerals transcribed, not silently corrected. Group totals order east north west south; raw 360 ancient degree sum not modern longitude or actual equatorial circle. Detailed labels are separate roles, 箕 extra wood retained, 柳 winter unassigned, autumn fire; no forced interpolation. Geometric horizon ideal no refraction, solar declinations ±23.7° illustrative, assumes 寅辰 centers and midseason representative solstice, not historical observational latitude. Four-division comparison external historical parameter, not claim Dayi constant rates meant as exact calendar. No actual ephemeris or predictive validity.",checks,rows,totals,fibers,seasonTables,fold,moon,latitudes,eps,exactLat,anchors,starTotal:sum(rows.map(x=>x.stars)),sumDegrees:cum};
}
const paths=["../原始证据/GZ703_北斗七星十二支折返与六旬中央边序反证实际输出_chatgpt.json","../原始证据/GZ767_五行大义六合逆行与五合五离德门控实际输出_chatgpt.json"];
console.log(JSON.stringify(run(...paths.map(x=>JSON.parse(readFileSync(new URL(x,import.meta.url),'utf8')))),null,2));
