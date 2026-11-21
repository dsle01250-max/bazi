"use strict";
// [ChatGPT-Web] P185 2026-11-22. Bureau is MANY-TO-ONE. Historical birth glyphs C2, NOT E3.
const STEM="甲乙丙丁戊己庚辛壬癸",BR="子丑寅卯辰巳午未申酉戌亥";
const PAIRS="甲子 丙寅 戊辰 庚午 壬申 甲戌 丙子 戊寅 庚辰 壬午 甲申 丙戌 戊子 庚寅 壬辰 甲午 丙申 戊戌 庚子 壬寅 甲辰 丙午 戊申 庚戌 壬子 甲寅 丙辰 戊午 庚申 壬戌".split(" ");
const NAMES="海中金 炉中火 大林木 路旁土 剑锋金 山头火 涧下水 城头土 白蜡金 杨柳木 泉中水 屋上土 霹雳火 松柏木 长流水 沙中金 山下火 平地木 壁上土 金箔金 覆灯火 天河水 大驿土 钗钏金 桑柘木 大溪水 沙中土 天上火 石榴木 大海水".split(" ");
const LEGACY=["金","火","木","土","金","火","水","土","金","木","水","土","火","木","水","金","火","木","土","金","火","水","土","木","火","水","木","土","火","水"];
const TIGER=[2,4,6,8,0,2,4,6,8,0],JU={金:"金四局",木:"木三局",水:"水二局",火:"火六局",土:"土五局"};
const mod=(x,n)=>((x%n)+n)%n;
function cyc(g,b){let i=STEM.indexOf(g),j=BR.indexOf(b);if(i<0||j<0)throw Error("ILLEGAL_GLYPH");for(let k=0;k<60;k++)if(k%10===i&&k%12===j)return k;throw Error("INVALID_PAIR_PARITY")}
function parseNayin(p,n){if(p.length!==30||n.length!==30)throw Error("WRONG_PAIR_COUNT");return p.map((start,i)=>{if(start.length!==2||cyc(start[0],start[1])!==2*i)throw Error("BAD_PAIR_SEQUENCE");let element=n[i].slice(-1);if(!(element in JU))throw Error("INVALID_NAYIN_ELEMENT");return {i,start,name:n[i],element,ju:JU[element]}})}
const TABLE=parseNayin(PAIRS,NAMES);
function plate(y,m,h){let yi=STEM.indexOf(y),hi=BR.indexOf(h);if(yi<0||hi<0||!Number.isInteger(m)||m<1||m>12)throw Error("INVALID_INPUT");let mi=mod(m+1-hi,12),si=mod(m+1+hi,12),st=STEM[mod(TIGER[yi]+mod(mi-2,12),10)],idx=Math.floor(cyc(st,BR[mi])/2);return {hour:h,ming:BR[mi],shen:BR[si],palace:st+BR[mi],idx,ju:TABLE[idx].ju}}
function options(y,m,ju){return [...BR].map(h=>plate(y,m,h)).filter(c=>c.ju===ju)}
function strictRaw(s){let x=s.match(/^([甲乙丙丁戊己庚辛壬癸])([子丑寅卯辰巳午未申酉戌亥])(.+)([金木水火土])$/);if(!x)throw Error("UNVERIFIED_E2_GLYPH");cyc(x[1],x[2]);return x[4]}
const FIXTURES=[{id:"KONG193",year:"庚",month:11,hour:"子",printed:"土五局",birth_status:"C2"},{id:"ZILU194",year:"癸",month:9,hour:"寅",printed:"木三局",birth_status:"C2"},{id:"YAN194",year:"辛",month:4,hour:"卯",printed:"木三局",birth_status:"C2"}];
function runP185(){let n=0;const eq=(a,b,where)=>{if(a!==b)throw Error("P185_FAIL "+where+" "+JSON.stringify(a)+" != "+JSON.stringify(b));n++};
 eq(TABLE.length,30,"30 independently named canonical pairs");
 for(let k=0;k<30;k++){eq(cyc(PAIRS[k][0],PAIRS[k][1]),2*k,"30 beginnings");eq(TABLE[k].name,NAMES[k],"30 names");eq(TABLE[k].ju,JU[TABLE[k].element],"name-element-bureau");}
 for(const bad of ["丙戍丁亥屋上土","丙戌丁亥屋上王","庚申石榴朩"]){let rejected=false;try{strictRaw(bad)}catch(e){rejected=true;eq(e.message,"UNVERIFIED_E2_GLYPH","invalid electronic glyph rejected")}eq(rejected,true,"no automatic correction")}
 eq(strictRaw("戊子霹靂火"),"火","valid verse token");
 for(const [p,v] of [[PAIRS.slice(0,29),NAMES],[PAIRS.map((x,i)=>i===11?"丙戍":x),NAMES],[PAIRS,NAMES.map((x,i)=>i===11?"屋上王":x)]]){let rejected=false;try{parseNayin(p,v)}catch(e){rejected=true;eq(["WRONG_PAIR_COUNT","ILLEGAL_GLYPH","INVALID_NAYIN_ELEMENT"].includes(e.message),true,"reject malformed pair")}eq(rejected,true,"reject bad source")}
 const oldErrors=TABLE.filter(x=>x.element!==LEGACY[x.i]).map(x=>({index:x.i,start:x.start,legacy:LEGACY[x.i],correct:x.element}));eq(oldErrors.map(x=>x.index).join(","),"23,24,26,27,28","five earlier old errors");
 let count=0,diff=0,same=0,panels=0;for(const y of STEM)for(let m=1;m<=12;m++){let arr=[...BR].map(h=>plate(y,m,h));eq(arr.length,12,"full 12 hours");for(const p of arr){eq(typeof p.ju,"string","all 1440 classified");diff+=p.ju!==JU[LEGACY[p.idx]];count++}for(let i=0;i<11;i++)same+=arr[i].ju===arr[i+1].ju;panels++}
 eq(panels,120,"120 year/month panels");eq(count,1440,"1440 all inputs");eq(diff,240,"legacy old 240 incorrect");eq(same,660,"660 equal adjacent bureaux");
 const cases=FIXTURES.map(o=>{const candidate=plate(o.year,o.month,o.hour),good=options(o.year,o.month,o.printed);return {...o,candidate,candidate_matches:candidate.ju===o.printed,hours_compatible:good.map(p=>({hour:p.hour,ming:p.ming,shen:p.shen,palace:p.palace})),compatible_count:good.length}});
 eq(cases[0].hours_compatible.map(x=>x.hour).join(","),"丑,寅,酉,戌","193 allowed hours");
 eq(cases[1].hours_compatible.map(x=>x.hour).join(","),"丑,寅","194 Zilu allowed hours");
 eq(cases[2].hours_compatible.map(x=>x.hour).join(","),"寅,卯,午,未","194 Yan allowed hours");
 eq(cases[0].candidate.palace,"戊子","Kong conditional palace");eq(cases[0].candidate.ju,"火六局","Kong conditional bureau");
 eq(cases[1].candidate.palace,"庚申","Zilu corrected palace");eq(cases[2].candidate.palace,"庚寅","Yan corrected palace");
 eq(cases.filter(x=>x.candidate_matches).length,2,"2 candidate matches");eq(cases.filter(x=>!x.candidate_matches).length,1,"1 candidate mismatch");eq(cases.every(x=>x.compatible_count>1),true,"bureau non-injective in all cases");
 const gate={original_73_anming:true,original_five_tiger_full:false,original_30_nayin_full:false,highres_193_hour:false,highres_193_ming_shen:false,month_build_register:false,real_birth_E3:false};eq(Object.values(gate).every(Boolean),false,"not historical original-discrepancy closure");
 return {status:"PASS",assertions:n,source_pairs:TABLE,case_enumerations:cases,identifiability:{panels,adjacent_time_pairs:panels*11,equal_bureau_pairs:same,fraction:same/(panels*11)},audit:{five_previous_errors:oldErrors,changed_of_1440:diff},e2_rejected_examples:["丙戍丁亥屋上土","丙戌丁亥屋上王","庚申石榴朩"],source_gate:gate,limitations:{image193_highres:"NOT_RETRIEVED",source_hours:"C2_PROVISIONAL",independent_historic_births_E3:0,Node_CLI:"NOT_RUN",remote_CI:"NOT_RUN"}};
}
if(typeof module!=="undefined"&&module.exports)module.exports={runP185,plate,options,parseNayin};
if(typeof require!=="undefined"&&typeof module!=="undefined"&&require.main===module)console.log(JSON.stringify(runP185(),null,2));
