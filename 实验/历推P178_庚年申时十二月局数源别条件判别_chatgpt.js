"use strict";
// P178 [ChatGPT-Web] 2026-11-22; study historical algorithm, NOT real person's fate.
// Source wording is sourced separately. No Ming-chart birth-date text is claimed read.
// Korean PDF text is web extraction only; screenshot unavailable due size limits.
const T="甲乙丙丁戊己庚辛壬癸",B="子丑寅卯辰巳午未申酉戌亥";
const L=["金","火","木","土","金","火","水","土","金","木","水","土","火","木","水","金","火","木","土","金","火","水","土","木","火","水","木","土","火","水"];
const TIGER=[2,4,6,8,0,2,4,6,8,0],LABEL={金:"金四局",木:"木三局",水:"水二局",火:"火六局",土:"土五局"},mod=(n,k)=>((n%k)+k)%k;
function sexidx(s,b){
 const si=T.indexOf(s),bi=B.indexOf(b);if(si<0||bi<0)throw Error("UNKNOWN");
 for(let j=0;j<60;j++)if(j%10===si&&j%12===bi)return j;
 throw Error("ILLEGAL_SEXAGENARY_PAIR");
}
function plate(yearStem,month,hourBranch){
 if(!Number.isInteger(month)||month<1||month>12)throw Error("MONTH_REGISTER_UNRESOLVED");
 const y=T.indexOf(yearStem),h=B.indexOf(hourBranch);
 if(y<0||h<0)throw Error("YEAR_STEM_OR_HOUR_UNRESOLVED");
 const mi=mod(month+1-h,12),sh=mod(month+1+h,12),ms=T[mod(TIGER[y]+mod(mi-2,12),10)],mb=B[mi];
 const palace=ms+mb,element=L[Math.floor(sexidx(ms,mb)/2)];
 return {month,yearStem,hour:hourBranch,ming:mb,shen:B[sh],palace,element,ju:LABEL[element]};
}
function hourStem(dayStem,hourBranch){
 const d=T.indexOf(dayStem),h=B.indexOf(hourBranch);
 if(d<0||h<0)throw Error("INVALID_DAY_HOUR");
 return T[mod(d*2+h,10)]+hourBranch;
}
function exploratoryShift(month,shift,evidence){
 if(evidence!=="SYNTHETIC_ONLY")throw Error("MISSING_INDEPENDENT_CALENDAR_PROOF");
 return {month:mod(month-1+shift,12)+1,kind:"SYNTHETIC_NONHISTORICAL"};
}
function e3Gate(e){
 const failures=[];
 if(!e.direct_printed_birth_glyphs)failures.push("FULL_ORIGINAL_BIRTH_GLYPHS_UNREAD");
 if(!e.direct_printed_ming_shen)failures.push("ORIGINAL_MING_SHEN_UNREAD");
 if(!e.independent_historical_birth_hour)failures.push("INDEPENDENT_BIRTH_HOUR_MISSING");
 if(!e.independent_calendar_mapping)failures.push("CALENDAR_REGISTER_UNRESOLVED");
 if(e.target_already_seen)failures.push("TARGET_ALREADY_PUBLIC");
 return {eligible:failures.length===0,failures};
}
function testP178(){
 let n=0;const eq=(got,want,tag)=>{if(got!==want)throw Error("P178 "+tag+": "+got+" != "+want);n++};
 const frozen=[
  ["午","戌","壬午","木三局"],["未","亥","癸未","木三局"],
  ["申","子","甲申","水二局"],["酉","丑","乙酉","水二局"],
  ["戌","寅","丙戌","土五局"],["亥","卯","丁亥","土五局"],
  ["子","辰","戊子","火六局"],["丑","巳","己丑","火六局"],
  ["寅","午","戊寅","土五局"],["卯","未","己卯","土五局"],
  ["辰","申","庚辰","金四局"],["巳","酉","辛巳","金四局"]
 ];
 eq(hourStem("庚","申"),"甲申","FiveRat");
 const full=[];
 for(let m=1;m<=12;m++){
  const out=plate("庚",m,"申"),ex=frozen[m-1];full.push(out);
  eq(out.ming,ex[0],"m"+m+" Ming");eq(out.shen,ex[1],"m"+m+" Shen");
  eq(out.palace,ex[2],"m"+m+" Palace");eq(out.ju,ex[3],"m"+m+" Ju");
 }
 eq(full.filter(x=>x.ju==="土五局").map(x=>x.month).join(","),"5,6,9,10","soil month membership");
 const sources=[
  {id:"LUOSHI_SONG_QING_REPRINT",month:2,text:"庚戌年二月二十三日庚子甲申时",source_role:"SONG_WORK_QING_SIKU_DIGITIZATION"},
  {id:"SHANDONG_TONGZHI_REVISED_E_TEXT",month:3,text:"庚戌年三月二十三日庚子甲申时",source_role:"SUSPECT_VARIANT_SAME_PARAGRAPH_LATER_SAYS_FEBRUARY"},
  {id:"YEONGGWANG_ELECTRONIC_PDF_A",month:10,text:"庚戌十月（或十一月），庚子日甲申时",source_role:"SINGLE_POSTERIOR_WITNESS_ALTERNATIVE_A"},
  {id:"YEONGGWANG_ELECTRONIC_PDF_B",month:11,text:"庚戌十月（或十一月），庚子日甲申时",source_role:"SAME_WITNESS_ALTERNATIVE_B"}
 ].map(x=>({...x,calculations:plate("庚",x.month,"申"),calendar:"UNKNOWN"}));
 eq(sources.map(x=>x.calculations.ju).join("/"),"木三局/水二局/土五局/金四局","4-source outcome categories");
 eq(sources[0].calculations.ming,"未","Song");
 eq(sources[1].calculations.ming,"申","Shandong suspect");
 eq(sources[2].calculations.ming,"卯","Korean 10");
 eq(sources[3].calculations.ming,"辰","Korean 11");
 const phase2=exploratoryShift(2,2,"SYNTHETIC_ONLY"),phase3=exploratoryShift(3,2,"SYNTHETIC_ONLY");
 eq(phase2.month,4,"month2+2");
 eq(plate("庚",phase2.month,"申").ju,"水二局","month2+2 result");
 eq(phase3.month,5,"month3+2");
 eq(plate("庚",phase3.month,"申").ju,"土五局","month3+2 result");
 let refused=false;try{exploratoryShift(2,2,null)}catch(e){refused=true}eq(refused,true,"refuse undocumented shift");
 refused=false;try{plate("庚",undefined,"申")}catch(e){refused=true}eq(refused,true,"refuse unknown original month");
 const e3=e3Gate({direct_printed_birth_glyphs:false,direct_printed_ming_shen:false,
  independent_historical_birth_hour:false,independent_calendar_mapping:false,target_already_seen:true});
 eq(e3.eligible,false,"no false E3");
 eq(e3.failures.length,5,"five blocking gates");
 return {status:"PASS",assertions:n,full_year_Geng_hour_Shen:full,variants:sources,
  print_193:"VISIBLE_TITLE_AND_EARTH_FIVE; SMALL_BIRTH_GLYPHS_NOT_DECODED",
  pdf_screenshots:"FAILED_34_TO_43_MEGABYTE_HTTP_400",
  paper_original_target_ming_and_birth:"UNKNOWN",
  Korean_PDF_actual_date_of_compilation:"UNKNOWN",Shandong_march_ink:"UNVERIFIED",
  phase_experiments:{phase2,phase3,not_historical_calendar_conversion:true},
  full_e3_gate:e3,E3_real_person:0,E4_E5:"OPEN",Node_CLI:"NOT_RUN",remote_CI:"NOT_RUN"};
}
if(typeof module!=="undefined"&&module.exports)module.exports={plate,testP178,e3Gate};
if(typeof require!=="undefined"&&typeof module!=="undefined"&&require.main===module)console.log(JSON.stringify(testP178(),null,2));
