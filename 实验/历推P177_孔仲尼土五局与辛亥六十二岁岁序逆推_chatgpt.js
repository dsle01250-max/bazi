"use strict";
// P177 [ChatGPT-Web] 2026-11-22. Conditional cross-text arithmetic, NOT real birth evidence.
// SOURCES: Nanyang Quanshu j6 figure193 & its published electronic commentary;
// Quanshu 安身命例/起五行寅例/纳音歌; Qing 至圣编年世纪 quoting 五行书.
// Same textual cluster cannot be counted as independent historical confirmations.
const STEM="甲乙丙丁戊己庚辛壬癸",BR="子丑寅卯辰巳午未申酉戌亥";
const NAYIN30=["金","火","木","土","金","火","水","土","金","木","水","土","火","木","水","金","火","木","土","金","火","水","土","木","火","水","木","土","火","水"];
const FIVE_TIGER=[2,4,6,8,0,2,4,6,8,0],mod=(x,n)=>((x%n)+n)%n;
function idx(stem,branch){
 const s=STEM.indexOf(stem),b=BR.indexOf(branch);
 if(s<0||b<0)throw Error("UNKNOWN_SEXAGENARY_GLYPH");
 for(let i=0;i<60;i++)if(i%10===s&&i%12===b)return i;
 throw Error("ILLEGAL_STEM_BRANCH_PARITY");
}
function token(i){return STEM[mod(i,60)%10]+BR[mod(i,60)%12];}
function ageToBirth(sexagenary,age,virtual){
 if(!Number.isInteger(age)||age<1)throw Error("INVALID_AGE");
 return token(idx(sexagenary[0],sexagenary[1])-age+(virtual?1:0));
}
function palace(yearStem,mingBranch){
 const s=STEM.indexOf(yearStem),b=BR.indexOf(mingBranch);
 if(s<0||b<0)throw Error("UNDETERMINED_YEAR_STEM_OR_MING");
 const offset=mod(b-2,12);
 const sb=STEM[(FIVE_TIGER[s]+offset)%10]+mingBranch;
 return {sexagenary:sb,element:NAYIN30[Math.floor(idx(sb[0],sb[1])/2)]};
}
function earthPalaces(yearStem){
 return Array.from(BR).map(ming=>({ming,...palace(yearStem,ming)})).filter(e=>e.element==="土");
}
function mingShen(month,hour){
 if(!Number.isInteger(month)||month<1||month>12)throw Error("SOURCE_SPECIFIC_LUNAR_MONTH_REQUIRED");
 const h=BR.indexOf(hour);if(h<0)throw Error("BIRTH_HOUR_REQUIRED");
 return {ming:BR[mod(month+1-h,12)],shen:BR[mod(month+1+h,12)]};
}
function fiveRat(dayStem,hour){
 const d=STEM.indexOf(dayStem),h=BR.indexOf(hour);
 if(d<0||h<0)throw Error("DAY_HOUR_ILLEGAL");
 return STEM[mod(2*d+h,10)]+hour;
}
function testP177(){
 let checks=0;
 function eq(got,want,desc){if(got!==want)throw Error("P177_FAIL "+desc+": "+String(got)+" vs "+String(want));checks++;}
 eq(idx("庚","戌"),46,"Gengxu index");
 eq(idx("辛","亥"),47,"Xinhai index");
 eq(ageToBirth("辛亥",62,true),"庚戌","virtual sui natal year");
 eq(ageToBirth("辛亥",62,false),"己酉","elapsed years countermodel");
 eq(STEM.indexOf("庚")%2,0,"Geng yang");
 eq(STEM.indexOf("己")%2,1,"Ji yin");
 eq(palace("甲","寅").sexagenary,"丙寅","Quanshu quoted reference");
 eq(palace("甲","寅").element,"火","Quanshu quoted fire six");
 const geng=["寅:戊寅","卯:己卯","戌:丙戌","亥:丁亥"];
 const ji=["午:庚午","未:辛未"];
 eq(earthPalaces("庚").map(x=>x.ming+":"+x.sexagenary).join(","),geng.join(","),"Geng Earth5");
 eq(earthPalaces("己").map(x=>x.ming+":"+x.sexagenary).join(","),ji.join(","),"Ji Earth5");
 eq(earthPalaces("庚").some(x=>earthPalaces("己").some(y=>y.ming===x.ming)),false,"disjoint year classes");
 let total=0,earth=0;
 for(const y of STEM)for(const b of BR){const x=palace(y,b);eq(idx(x.sexagenary[0],x.sexagenary[1])>=0,true,"valid pair");total++;if(x.element==="土")earth++;}
 eq(total,120,"full 10 by 12");
 eq(earth,24,"24 soil outcomes");
 const sourceFive=mingShen(2,"申");
 eq(sourceFive.ming,"未","fivebook case Ming");
 eq(sourceFive.shen,"亥","fivebook case Shen");
 eq(fiveRat("庚","申"),"甲申","five rat stem");
 eq(palace("庚",sourceFive.ming).sexagenary,"癸未","fivebook palace");
 eq(palace("庚",sourceFive.ming).element,"木","fivebook wood-3 not soil-5");
 const mixed=mingShen(10,"申");
 eq(mixed.ming,"卯","hypothetical October+Shen Ming");
 eq(mixed.shen,"未","hypothetical October+Shen Shen");
 eq(palace("庚",mixed.ming).sexagenary,"己卯","hypothetical palace");
 eq(palace("庚",mixed.ming).element,"土","hypothetical soil-five");
 const months=[];for(let m=1;m<=12;m++)if(palace("庚",mingShen(m,"申").ming).element==="土")months.push(m);
 eq(months.join(","),"5,6,9,10","candidate lunar months if Geng Shen");
 return {status:"PASS",checks,all_year_stem_and_ming_domain:total,earth_outcomes:earth,
  chronological_inference:{documented:"辛亥年六十二岁;戌生人",virtual_sui:"庚戌",elapsed_years:"己酉",
   yan_man_readout:"阳男",same_book_cluster_not_independent:true},
  earth_candidates:{Geng:earthPalaces("庚"),Ji:earthPalaces("己")},
  text_variant_A:{source:"清辑至圣编年世纪引五行书",birth_claim:"庚戌年二月二十三日庚子甲申时",
   IF_lunar_month_2_and_Shen_hour:{...sourceFive,ming_palace:"癸未",predicted:"木三局",published_printed_label:"土五局",same_inputs_scenario:"INCOMPATIBLE"}},
  mixed_counterfactual_B:{assumptions:"庚年+十月+申时（合并不同传统、非同一原证）",
   predicted:{...mixed,ming_palace:"己卯",element:"土五局"},historical_adoption:"NOT_PROVEN"},
  conditional_months_when_Geng_and_Shen:months,unread_original_chart_fields:["historic natal month","hour","Ming palace printed glyph","Shen palace printed glyph"],
  E3_real_biography_blind_count:0,E4_E5:"OPEN",node_cli:"NOT_RUN",remote_CI:"NOT_RUN"};
}
if(typeof module!=="undefined"&&module.exports)module.exports={testP177,palace,mingShen,ageToBirth};
if(typeof require!=="undefined"&&typeof module!=="undefined"&&require.main===module)console.log(JSON.stringify(testP177(),null,2));
