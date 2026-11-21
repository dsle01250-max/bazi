"use strict";
// [ChatGPT-Web] P182 2026-11-22. Source types/year/calendars MUST NOT be silently collapsed.
// E1 exact modular arithmetic; historic Kongzi birth and ancient Ming 193 fine ink remain OPEN.
const ST="甲乙丙丁戊己庚辛壬癸",BR="子丑寅卯辰巳午未申酉戌亥";
const NA=["金","火","木","土","金","火","水","土","金","木","水","土","火","木","水","金","火","木","土","金","火","水","土","木","火","水","木","土","火","水"];
const TIGER=[2,4,6,8,0,2,4,6,8,0],JUS={金:"金四局",木:"木三局",水:"水二局",火:"火六局",土:"土五局"};
const mod=(x,n)=>((x%n)+n)%n;
function gzIndex(s,b){const i=ST.indexOf(s),j=BR.indexOf(b);if(i<0||j<0)throw Error("INVALID_PAIR");for(let k=0;k<60;k++)if(k%10===i&&k%12===j)return k;throw Error("ILLEGAL_GANZHI")}
function gz(n){return ST[mod(n,10)]+BR[mod(n,12)]}
function fromBuild(b){const i=BR.indexOf(b);if(i<0)throw Error("INVALID_BUILD");return mod(i-2,12)+1}
function buildFromM(m){if(!Number.isInteger(m)||m<1||m>12)throw Error("INVALID_MONTH_ORDINAL");return BR[mod(m+1,12)]}
function plate(y,m,h){const yi=ST.indexOf(y),hi=BR.indexOf(h);if(yi<0||hi<0||!Number.isInteger(m)||m<1||m>12)throw Error("INCOMPLETE_ZIWEI_INPUT");const mi=mod(m+1-hi,12),si=mod(m+1+hi,12),st=ST[mod(TIGER[yi]+mod(mi-2,12),10)],elem=NA[Math.floor(gzIndex(st,BR[mi])/2)];return {m,h,ming:BR[mi],shen:BR[si],ming_ganzhi:st+BR[mi],ju:JUS[elem]}}
function assertComparable(a,b){if(!a||!b||!a.year_frame||!b.year_frame||!a.calendar||!b.calendar||!a.month_build||!b.month_build||!a.era_version||!b.era_version)throw Error("MISSING_CALENDAR_PROVENANCE");if(a.year_frame!==b.year_frame||a.calendar!==b.calendar||a.month_build!==b.month_build||a.era_version!==b.era_version)throw Error("NOT_SAME_CHRONOLOGY");return true}
function runP182(){let n=0;function eq(a,b,msg){if(a!==b)throw Error("P182_FAIL "+msg+": "+a+" != "+b);n++}
 const records={
  ziwei_yizhai:{text:"庚戌十一月初一日子時",year_frame:"GENGXU_CHART",calendar:"XIA_ORDER_YIN_FIRST",month_build:"子",era_version:"POPULAR_TANG_ATTRIBUTED_ZIWEI_REPORTED_BY_HUANG",m:11,h:"子",historical_birth:"UNPROVEN"},
  santong_yizhai:{text:"庚戌十一月建戌壬申朔，二十九日庚子",year_frame:"GENGXU_SANTONG_RECONSTRUCTION",calendar:"SANTONG_RECONSTRUCTED",month_build:"戌",era_version:"HUANG_YINXI_SANTONG",named_month:11,gz_first:"壬申"},
  gongyang_commentary:{text:"襄二十一年十月庚辰朔，二十一日庚子",year_frame:"JYOU_YEAR21_JIYOU",calendar:"GONGYANG_TRADITION",month_build:"UNDETERMINED",era_version:"SIKU_COMMENTARY",named_month:10,gz_first:"庚辰"}
 };
 eq(fromBuild("子"),11,"chart month eleventh build zi");eq(fromBuild("戌"),9,"santong eleventh build xu");
 eq(buildFromM(9),"戌","m9 xu");eq(buildFromM(11),"子","m11 zi");
 for(let m=1;m<=12;m++)eq(fromBuild(buildFromM(m)),m,"12 month inverse");
 eq(gzIndex("癸","卯"),39,"santong October GuiMao");eq(gzIndex("壬","申"),8,"santong November RenShen");eq(gzIndex("庚","子"),36,"GengZi");eq(gzIndex("庚","辰"),16,"GengChen");
 eq(gz(gzIndex("癸","卯")+29),"壬申","October small 29 -> November first");
 eq(gz(gzIndex("壬","申")+28),"庚子","November 29 GengZi");
 eq(gz(gzIndex("壬","申")),"壬申","November first RenShen");
 eq(gz(gzIndex("庚","辰")+20),"庚子","Gongyang October 21 GengZi");
 for(let lenOct of [29,30])for(let lenNov of [29,30])eq(Array.from({length:lenNov},(_,d)=>gz(gzIndex("庚","辰")+lenOct+d)).includes("庚子"),false,"Gongyang November excludes GengZi");
 for(let i=0;i<60;i++){eq(gz(i+60),gz(i),"sexagenary period");eq(gzIndex(gz(i)[0],gz(i)[1]),i,"sexagenary inverse")}
 const H=plate("庚",11,"子"),X=plate("庚",9,"子"),ten=plate("庚",10,"子"),alter=plate("庚",11,"丑");
 eq(H.ming,"子","chart m11 zi ming");eq(H.shen,"子","chart m11 zi shen");eq(H.ming_ganzhi,"戊子","chart m11zi pal");eq(H.ju,"火六局","chart m11zi fire");
 eq(X.ming,"戌","build xu m9 ming");eq(X.shen,"戌","build xu m9 shen");eq(X.ming_ganzhi,"丙戌","build xu m9 pal");eq(X.ju,"土五局","build xu m9 earth");
 eq(ten.ming_ganzhi,"丁亥","m10zi pal");eq(ten.ju,"土五局","m10zi earth");
 eq(alter.ming_ganzhi,"丁亥","m11chou pal");eq(alter.ju,"土五局","m11chou earth");
 eq(H.ju===X.ju,false,"two-register different outcome");
 eq(records.ziwei_yizhai.m===fromBuild(records.ziwei_yizhai.month_build),true,"chart textual month branch");
 eq(records.santong_yizhai.named_month===fromBuild(records.santong_yizhai.month_build),false,"santong label not xia ordinal");
 const ex={year_frame:"A",calendar:"Q",month_build:"子",era_version:"ONE"};
 eq(assertComparable(ex,{...ex}),true,"identical provenance");
 let reject=0;for(const o of [{...ex,month_build:"戌"},{...ex,year_frame:"B"},{...ex,calendar:"R"},{...ex,era_version:"T"},{...ex,era_version:null}]){try{assertComparable(ex,o)}catch(e){eq(["NOT_SAME_CHRONOLOGY","MISSING_CALENDAR_PROVENANCE"].includes(e.message),true,"reject false join");reject++}}eq(reject,5,"all false joins rejected");
 let earth=0;const pairs=new Map();for(let m=1;m<=12;m++)for(const h of BR){const p=plate("庚",m,h),key=p.ming+"/"+p.shen;earth+=p.ju==="土五局";pairs.set(key,(pairs.get(key)||0)+1);const p2=plate("庚",mod(m+5,12)+1,BR[mod(BR.indexOf(h)+6,12)]);eq(p.ming,p2.ming,"dual ming");eq(p.shen,p2.shen,"dual shen");eq(p.ju,p2.ju,"dual ju")}
 eq(earth,48,"48 earth cells");eq(pairs.size,72,"72 paired outputs");eq([...pairs.values()].every(v=>v===2),true,"each two preimages");
 return {status:"PASS",assertions:n,records,calculations:{
   santong_october_first:"癸卯",santong_october_days:29,santong_november_first:"壬申",santong_november_29th:"庚子",
   gongyang_october_first:"庚辰",gongyang_october_21st:"庚子",gongyang_november_has_gengzi:false,
   chart_xia_11_zi:H,conditional_santong_build_xu_to_xia_m9:X,counterfactual_month10_zi:ten,counterfactual_month11_chou:alter,
   register_displacement:2,earth_inputs:earth,pair_outputs:pairs.size},
  interpretation:"Two-month relabel is a conditional RECODING, NOT documented historical plate method",
  limitations:{ancient_ming_193_birth_small_glyph:"NOT_HIGHRES_CONFIRMED",same_plate_as_huang_yinxi_note:"UNKNOWN",korea_1563_original_page:"NOT_READ",E3_independent_real_birth:0,Node_CLI:"NOT_RUN",remote_CI:"NOT_RUN"}};
}
if(typeof module!=="undefined"&&module.exports)module.exports={runP182,plate,fromBuild,buildFromM,gz};
if(typeof require!=="undefined"&&typeof module!=="undefined"&&require.main===module)console.log(JSON.stringify(runP182(),null,2));
