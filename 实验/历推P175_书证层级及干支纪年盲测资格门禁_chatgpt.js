"use strict";
/* [ChatGPT-Web] P175: bounded sexagenary-year reconstruction + provenance gates.
 * No empirical real-person natal chart is claimed; online annotations disclosed.
 * The 1581 Wanli 9 print terminus ante quem is CONDITIONAL on a datum belonging to the original print.
 * Independent catalogue is textual extraction only; PDF original screenshot failed.
 */
const STEMS="甲乙丙丁戊己庚辛壬癸", BRANCHES="子丑寅卯辰巳午未申酉戌亥";
const mod=(x,n)=>((x%n)+n)%n;
function sexagenary(y){
 if(!Number.isInteger(y))throw Error("INTEGER_YEAR_REQUIRED");
 const n=mod(y-1984,60);
 return STEMS[n%10]+BRANCHES[n%12];
}
function candidates(label,minYear,maxYear){
 if(!/^[甲乙丙丁戊己庚辛壬癸][子丑寅卯辰巳午未申酉戌亥]$/.test(label))throw Error("CYCLIC_LABEL_REQUIRED");
 if(!Number.isInteger(minYear)||!Number.isInteger(maxYear)||maxYear<minYear)throw Error("BAD_YEAR_WINDOW");
 const arr=[];for(let y=minYear;y<=maxYear;y++)if(sexagenary(y)===label)arr.push(y);
 return arr;
}
const SOURCE_SCOPE = Object.freeze({
  MING_WANLI_1581:"ORIGINAL_1581_WANLI_9_BASEPRINT_NOT_SAMPLED",
  QING_OTHER_COLLATION:"OTHER_EDITION_COLLATION_NOT_MING_LEAF",
  FENG_DRAFT:"FENG_INITIAL_DRAFT_COMPUTER_REPLACED_SOME_CHARTS",
  RESTORED_2015:"2015_EDITORS_CLAIM_RESTORE_ORIGINAL_LAYOUT",
  COLOR_2016:"PUBLISHED_COLOR_FACSIMILE_OF_MING_PRINT_NOT_CHECKED_TARGET",
  WEB_2025:"2025_WEB_REVISED_TEXT_NOT_2016_PHOTOGRAPH",
  OTHER_BOOK:"NANYANGTANG_ZIWEI_QUANSHU_NOT_JIELAN"
});
const examples=[
 {id:"ZJ1",year_label:"癸丑",month:9,day:9,annotated_earlier_hour:"戌",annotated_alternative_hour:"寅"},
 {id:"ZJ2",year_label:"戊辰",month:10,day:18,annotated_earlier_hour:"卯",annotated_alternative_hour:"午"},
 {id:"ZJ3",year_label:"丙辰",month:10,day:28,annotated_earlier_hour:"丑",annotated_alternative_hour:"子"}
];
function requirementsForE3(e){
 const missing=[];
 if(!e.named_person)missing.push("NAMED_PERSON_MISSING");
 if(!e.independent_birth_source)missing.push("INDEPENDENT_BIRTH_SOURCE_MISSING");
 if(!Number.isInteger(e.absolute_birth_year))missing.push("ABSOLUTE_YEAR_MISSING");
 if(!e.calendar_resolved)missing.push("CALENDAR_CONVERSION_MISSING");
 if(!e.birth_location_time_convention)missing.push("HISTORICAL_TIME_CONVENTION_MISSING");
 if(!e.same_edition_original_print_leaf)missing.push("ORIGINAL_PRINT_LEAF_MISSING");
 if(!e.original_target_masked)missing.push("HIDDEN_ORIGINAL_OUTPUT_MISSING");
 if(!e.model_pre_registered)missing.push("MODEL_PREDICTION_NOT_PREREGISTERED");
 if(e.editorial_target_exposed)missing.push("PUBLISHED_OUTPUT_LEAKAGE");
 if(e.source_work_mismatch)missing.push("OTHER_WORK_SUBSTITUTION");
 return {eligible:missing.length===0,missing};
}
function asRecord(e){
 const yearOptions=candidates(e.year_label,1400,1581);
 const r={...e,absolute_birth_year:null,named_person:null,independent_birth_source:null,
  calendar_resolved:false,birth_location_time_convention:null,
  same_edition_original_print_leaf:null,original_target_masked:false,
  model_pre_registered:false,editorial_target_exposed:true,
  source_work_mismatch:false};
 return {id:r.id,year_candidates_illustrative_1400_1581:yearOptions,
   upper_bound_only_if_original_ming_print:Math.max(...yearOptions),
   historical_person_E3:requirementsForE3(r)};
}
function testP175(){
 let n=0, assert=(c,m)=>{if(!c)throw Error("P175_FAIL "+m);n++};
 assert(sexagenary(1984)==="甲子","anchor 1984 Jiazi");
 assert(sexagenary(1581)==="辛巳","Wanli nine cyclic-date consistency");
 assert(sexagenary(1553)==="癸丑","ZJ1 upper candidate");
 assert(sexagenary(1568)==="戊辰","ZJ2 upper candidate");
 assert(sexagenary(1556)==="丙辰","ZJ3 upper candidate");
 const expectations={"ZJ1":"1433,1493,1553","ZJ2":"1448,1508,1568","ZJ3":"1436,1496,1556"};
 const reviewed=examples.map(e=>asRecord(e));
 for(const r of reviewed){
   assert(r.year_candidates_illustrative_1400_1581.join(",")===expectations[r.id],r.id+" year options");
   assert(r.historical_person_E3.eligible===false,r.id+" no blind admission");
   assert(r.historical_person_E3.missing.includes("ABSOLUTE_YEAR_MISSING"),r.id+" absolute year");
   assert(r.historical_person_E3.missing.includes("ORIGINAL_PRINT_LEAF_MISSING"),r.id+" original print leaf");
   assert(r.historical_person_E3.missing.includes("PUBLISHED_OUTPUT_LEAKAGE"),r.id+" disclosed editorial target");
 }
 for(let y=1400;y<=1581;y++){
    const c=sexagenary(y);
    assert(STEMS.includes(c[0])&&BRANCHES.includes(c[1]),"full window cycle validity");
    assert(sexagenary(y+60)===c,"sexagenary 60-year periodicity");
 }
 const completeSynthetic={
  named_person:"SYNTHETIC_NOT_REAL", independent_birth_source:"SYNTHETIC_SOURCE",
  absolute_birth_year:1500,calendar_resolved:true,birth_location_time_convention:"SYNTHETIC",
  same_edition_original_print_leaf:"SYNTHETIC_LEAF",
  original_target_masked:true,model_pre_registered:true,
  editorial_target_exposed:false,source_work_mismatch:false
 };
 assert(requirementsForE3(completeSynthetic).eligible,"synthetic pass exercises gate only");
 assert(!requirementsForE3({...completeSynthetic,original_target_masked:false}).eligible,"unmasked forbidden");
 assert(!requirementsForE3({...completeSynthetic,editorial_target_exposed:true}).eligible,"known target forbidden");
 assert(!requirementsForE3({...completeSynthetic,source_work_mismatch:true}).eligible,"other book forbidden");
 const volumeMismatch={catalogue_four:true,modern_web_heading_five:true,
  status:"UNRESOLVED_WITHOUT_MING_FACSIMILE_LEAF_COMPARISON"};
 assert(volumeMismatch.catalogue_four!==volumeMismatch.modern_web_heading_five || volumeMismatch.status.startsWith("UNRESOLVED"),"volume mismatch explicitly frozen");
 assert(candidates("癸丑",1554,1581).length===0,"do not choose recent birth by convenience");
 let rejected=false;try{candidates("癸",1400,1581)}catch(e){rejected=true}assert(rejected,"invalid stem branch rejected");
 return {status:"PASS",assertions:n,source_1581:"Ming Wanli nine, four-juan bibliographical entry",
   modern_2025_five_headings:volumeMismatch,
   sources:SOURCE_SCOPE,
   print_bound_is_conditional:true,illustrative_birth_year_window:[1400,1581],
   records:reviewed,original_print_image_of_jielan_three_examples:"NOT_READ",
   original_print_1581_target_s1_verified:0,historical_named_real_person_blind_E3:0,
   synthetic_fully_specified_fixture_is_historical_evidence:false,
   remote_CI:"NOT_RUN"};
}
if(typeof module!=="undefined"&&module.exports)module.exports={sexagenary,candidates,requirementsForE3,testP175};
if(typeof require!=="undefined"&&typeof module!=="undefined"&&require.main===module)console.log(JSON.stringify(testP175(),null,2));