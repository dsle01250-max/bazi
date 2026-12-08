import fs from 'node:fs';
// Usage: node <script> <GZ918 output> <GZ635 output> <GZ614 output>
function run(old,soil,ny){
 const B="子丑寅卯辰巳午未申酉戌亥", G="甲乙丙丁戊己庚辛壬癸", E="木火土金水", core="水土木木土火火土金金土水", stage=["生","沐浴","冠带","临官","旺","衰","病","死","墓","绝","胎","养"];
 const mod=(x,n)=>(x%n+n)%n, P=(b,a,d=1)=>stage[mod(d*(B.indexOf(b)-B.indexOf(a)),12)], nm=new Map(ny.sex.map(x=>[x.pillar,x.element]));
 const roleRows=old.months.map(x=>{let p=x.actual,s=p[0],b=p[1],e=E[Math.floor(G.indexOf(x.roleStem)/2)],stem=E[Math.floor(G.indexOf(s)/2)],nayin=nm.get(p),branch=core[B.indexOf(b)];return {year:x.p,month:x.m,p,role:x.role,e,stem,nayin,branch}});
 const counts=Object.fromEntries(["stem","nayin","branch"].map(k=>[k,roleRows.filter(x=>x[k]===x.e).length]));
 const fireStem=soil.stemVariants.find(x=>x.name==="火同生逆顺");
 const exact=[["戊辰","土","墓"],["己巳","土","绝"],["丙申","火","病"],["丁酉","火","死"]].map(([p,e,want])=>{let i="丙丁戊己".indexOf(p[0])%2, b=p[1], a=e==="土"?"申":"寅", own=nm.get(p);return {p,e,want,roleElement:P(b,a),roleStem:P(b,fireStem.start[i],fireStem.dir[i]),monthNayin:own,monthNayinPhase:P(b,{木:"亥",火:"寅",土:"申",金:"巳",水:"申"}[own])}});
 const holdout={year:"壬申",role:"母",e:"土",branch:"丑",want:"衰",anchor:old.soilModels.find(x=>x.matches===3).anchor};holdout.pred=P(holdout.branch,holdout.anchor);
 const seasonal=(e,dominant)=>["旺","相","死","囚","休"][mod(E.indexOf(e)-E.indexOf(dominant),5)];
 const season=[["子","水"],["丑","水"],["辰","木"],["巳","火"],["午","火"],["未","土"]].map(([b,dom])=>({b,dominant:dom,life:P(b,holdout.anchor),season:seasonal("土",dom),seasonalSoilAlternative:b==="辰"?"旺（季末土旺时）":null}));
 const broad=[["土","午","火"],["土","未","土"],["火","午","火"],["火","未","土"]].map(([e,b,dom])=>({e,b,life:P(b,e==="土"?"申":"寅"),nominalJuneSplit:seasonal(e,dom),wholeSummerProxy:seasonal(e,"火")}));
 const broadGood=k=>broad.filter(x=>["旺","相"].includes(x[k])).length;
 const exactScores=Object.fromEntries(["roleElement","roleStem","monthNayinPhase"].map(k=>[k,exact.filter(x=>x[k]===x.want).length]));
 const asserts=[];function check(name,v){if(!v)throw Error(name);asserts.push(name)}
 check("frozen60",nm.size===60);
 check("carrier8",counts.stem===8);
 check("nayin2",counts.nayin===2);
 check("branch3",counts.branch===3);
 check("exactRole4",exactScores.roleElement===4);
 check("exactStem1",exactScores.roleStem===1);
 check("exactNayin2",exactScores.monthNayinPhase===2);
 check("soilHeldOut",holdout.pred===holdout.want);
 check("winterCounterexample",season[0].life==="旺"&&season[0].season==="囚");
 check("summerSoilSplit",season[4].life==="胎"&&season[4].season==="相"&&season[5].life==="养"&&season[5].season==="旺");
 check("broadJune3",broadGood("nominalJuneSplit")===3);
 check("broadWholeSummer4",broadGood("wholeSummerProxy")===4);
 return {scope:"Conditional nominal-month comparison of already frozen role cases; not independent historical natal charts. Five-state seasonal alternatives diagnostic; no civil-day boundaries, no universal override or historical transmission claim.",roleRows,counts,exact,exactScores,holdout,season,broad,broadScores:{nominalJuneSplit:broadGood("nominalJuneSplit"),wholeSummerProxy:broadGood("wholeSummerProxy")},assertions:asserts};
}
const inputs=process.argv.slice(2).map(p=>JSON.parse(fs.readFileSync(p,'utf8')));
if(inputs.length!==3)throw Error('Need 3 frozen JSON inputs');
console.log(JSON.stringify(run(...inputs),null,2));
