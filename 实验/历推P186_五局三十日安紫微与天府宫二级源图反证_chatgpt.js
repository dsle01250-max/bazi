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
// P186 independently adds (Bureau + lunar day -> ZiWei) and (ZiWei -> TianFu).
// The 30x5 crosscheck below comes from a MODERN table, NOT a second historic Ming witness.
// S1 Ming scan 073 Fire6 day1 You; scan085 wood3 Chen/water2 Chou;
// scan086 Earth5 day1 Wu/day2 Hai; scan087 TianFu pairing.
const BUREAU_TO_NUMBER={水二局:2,木三局:3,金四局:4,土五局:5,火六局:6};
const MODERN_DAY_TABLE="丑 辰 亥 午 酉\n寅 丑 辰 亥 午\n寅 寅 丑 辰 亥\n卯 巳 寅 丑 辰\n卯 寅 子 寅 丑\n辰 卯 巳 未 寅\n辰 午 寅 子 戌\n巳 卯 卯 巳 未\n巳 辰 丑 寅 子\n午 未 午 卯 巳\n午 辰 卯 申 寅\n未 巳 辰 丑 卯\n未 申 寅 午 亥\n申 巳 未 卯 申\n申 午 辰 辰 丑\n酉 酉 巳 酉 午\n酉 午 卯 寅 卯\n戌 未 申 未 辰\n戌 戌 巳 辰 子\n亥 未 午 巳 酉\n亥 申 辰 戌 寅\n子 亥 酉 卯 未\n子 申 午 申 辰\n丑 酉 未 巳 巳\n丑 子 巳 午 丑\n寅 酉 戌 亥 戌\n寅 戌 未 辰 卯\n卯 丑 申 酉 申\n卯 戌 午 午 巳\n辰 亥 亥 未 午".split("\n").map(s=>s.split(" "));
const FU_12="辰 卯 寅 丑 子 亥 戌 酉 申 未 午 巳".split(" ");
function ziweiStar(day,ju){if(!Number.isInteger(day)||day<1||day>30||![2,3,4,5,6].includes(ju))throw Error("INVALID_DAY_OR_BUREAU");const q=Math.ceil(day/ju),delta=q*ju-day,base=mod(2+q-1,12);return BR[mod(base+(delta%2===0?delta:-delta),12)]}
function tianfuStar(ziweibranch){const i=BR.indexOf(ziweibranch);if(i<0)throw Error("INVALID_ZIWEI_BRANCH");return BR[mod(4-i,12)]}
function extendPlate(y,m,h,day){const p=plate(y,m,h),j=BUREAU_TO_NUMBER[p.ju];if(!j)throw Error("INVALID_SOURCE_BUREAU");return {...p,day,ziwei:ziweiStar(day,j),tianfu:tianfuStar(ziweiStar(day,j))}}
function runP186(){let n=0;const eq=(a,b,what)=>{if(a!==b)throw Error("P186_FAIL "+what+" "+JSON.stringify(a)+" != "+JSON.stringify(b));n++};
 const prev=runP185();eq(prev.status,"PASS","inherited 1680 P185");eq(prev.assertions,1680,"P185 exact inherited checks");
 eq(MODERN_DAY_TABLE.length,30,"30 modern lookup rows");
 for(let day=1;day<=30;day++){eq(MODERN_DAY_TABLE[day-1].length,5,"5 bureau cols");for(let i=0;i<5;i++)eq(ziweiStar(day,i+2),MODERN_DAY_TABLE[day-1][i],"modern 150 day/bureau crosscheck");}
 for(let i=0;i<12;i++)eq(tianfuStar(BR[i]),FU_12[i],"TianFu full twelve involution");
 for(const [j,star] of [[2,"丑"],[3,"辰"],[4,"亥"],[5,"午"],[6,"酉"]])eq(ziweiStar(1,j),star,"first day anchors");
 eq(ziweiStar(2,5),"亥","Ming086 Earth5 day2 original");eq(ziweiStar(2,6),"午","Ming086 Fire6 day2 original");
 eq(ziweiStar(4,6),"辰","Ming086 Fire6 day4 original");
 eq(tianfuStar("丑"),"卯","Ming087 Chou ZiWei Mao TianFu");eq(tianfuStar("寅"),"寅","Ming087 Yin same palace");eq(tianfuStar("申"),"申","Ming087 Shen same palace");
 const M193=extendPlate("庚",11,"子",1),M193_printed5={bureau:"土五局",day:1,ziwei:ziweiStar(1,5),tianfu:tianfuStar(ziweiStar(1,5))};
 for(const [prop,val] of [["palace","戊子"],["ju","火六局"],["ziwei","酉"],["tianfu","未"],["ming","子"],["shen","子"]])eq(M193[prop],val,"Kong conditional birth "+prop);
 eq(M193_printed5.ziwei,"午","Ming193 printed soil day1 ZiWei");eq(M193_printed5.tianfu,"戌","Ming193 printed soil day1 TianFu");
 const Zilu=extendPlate("癸",9,"寅",9),Yan=extendPlate("辛",4,"卯",20);
 eq(Zilu.ju,"木三局","Zilu bureau");eq(Zilu.ziwei,"辰","Zilu conditional day9 ZiWei");eq(Zilu.tianfu,"子","Zilu day9 TianFu");
 eq(Yan.ju,"木三局","Yan bureau");eq(Yan.ziwei,"未","Yan conditional day20 ZiWei");eq(Yan.tianfu,"酉","Yan day20 TianFu");
 let differing=0,sameDay=[];for(let d=1;d<=30;d++){const a=ziweiStar(d,5),b=ziweiStar(d,6);if(a!==b)differing++;else sameDay.push({day:d,ziwei:a})}
 eq(differing,29,"29/30 fire-v-earth distinguishing");eq(JSON.stringify(sameDay),JSON.stringify([{day:24,ziwei:"巳"}]),"day24 exception");
 let count=0;for(const y of STEM)for(let m=1;m<=12;m++)for(const h of BR){const p=extendPlate(y,m,h,1);eq(BR.includes(p.ziwei),true,"complete 1440 ZiWei");eq(BR.includes(p.tianfu),true,"complete 1440 TianFu");count++}eq(count,1440,"10*12*12 coverage");
 for(const x of [[0,5],[31,5],[1,7],[1,1],[2.5,6]]){let rejected=false;try{ziweiStar(...x)}catch(e){rejected=true;eq(e.message,"INVALID_DAY_OR_BUREAU","invalid day/bureau rejected")}eq(rejected,true,"strict negatives")}
 const proof={plate193_birth_highres:false,plate193_ziwei_position_original_ink:false,plate193_tianfu_position_original_ink:false,juan3_five_tiger_and_NaYin_original_ink:false,month_calendar_register_verified:false};eq(Object.values(proof).every(Boolean),false,"no historical source closure");
 return {status:"PASS",assertions:n,prior_P185_assertions:prev.assertions,total_consecutive_logic_assertions:n+prev.assertions,
  all_150_bureau_day_lookup_agree:true,source_layer:{S1_073:"same Seven-volume Ming facsimile, life-body rule and fire6 day1 You example",S1_085:"water2 day1 Chou; wood3 day1 Chen",S1_086:"earth5 day1 Wu, day2 Hai; fire6 day2 Wu day4 Chen",S1_087:"TianFu Yin/Shen same; Chou ZiWei -> Mao TianFu",E2_juan3:"Five Tiger+entire 30-pair verse still needs high-resolution original-ink comparison",E2_modern_table:"2026-11-12 30x5 lookup, computational crosscheck not independent Ming S1",M193_birth:"C2 candidate",M193_ziwei_and_tianfu:"UNKNOWN"},
  five_bureaus_first_day:[2,3,4,5,6].map(j=>({ju:j,ziwei:ziweiStar(1,j),tianfu:tianfuStar(ziweiStar(1,j))})),
  Ming_193:{if_birth_yearGeng_month11_hourZi_day1:M193,if_printed_soil5_lunar_day1:M193_printed5,original_ziwei:"NOT_READ",original_tianfu:"NOT_READ",no_promotion_without_ink:true},
  Ming_194:{Zilu_candidate_day9:Zilu,Yan_candidate_day20:Yan,birth_certainty:"C2",main_star_original_ink:"UNREAD"},
  discrimination:{compared_days:30,fire6_vs_earth5_ziwei_diff_days:differing,common_star_days:sameDay,ratio:differing/30},
  proof_gate:proof,unresolved:{image193_highres:"NOT_RETRIEVED",historical_birth_E3:0,CI:"NOT_RUN",NodeCLI:"NOT_RUN"}};
}
if(typeof module!=="undefined"&&module.exports)module.exports={runP186,runP185,ziweiStar,tianfuStar,extendPlate};
if(typeof require!=="undefined"&&typeof module!=="undefined"&&require.main===module)console.log(JSON.stringify(runP186(),null,2));
