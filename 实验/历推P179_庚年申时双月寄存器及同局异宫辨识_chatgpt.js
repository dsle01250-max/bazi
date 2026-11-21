"use strict";
// [ChatGPT-Web] P179 2026-11-22. Two month registers in Huang Zuo textual witness.
// This is conditional Ming-edition mathematical structure, NOT historical real birth-time proof.
// The published label Earth-5 is already seen; cannot call matches blind.
const STEM="甲乙丙丁戊己庚辛壬癸",BR="子丑寅卯辰巳午未申酉戌亥";
const NAYIN=["金","火","木","土","金","火","水","土","金","木","水","土","火","木","水","金","火","木","土","金","火","水","土","木","火","水","木","土","火","水"];
const TIGER=[2,4,6,8,0,2,4,6,8,0],JUS={金:"金四局",木:"木三局",水:"水二局",火:"火六局",土:"土五局"},mod=(n,m)=>((n%m)+m)%m;
function si(s,b){const a=STEM.indexOf(s),c=BR.indexOf(b);if(a<0||c<0)throw Error("UNKNOWN_PAIR");for(let i=0;i<60;i++)if(i%10===a&&i%12===c)return i;throw Error("ILLEGAL_STEM_BRANCH");}
function lunarOrdinal(source,authority){
 if(authority!=="HYPOTHESIS_ONLY")throw Error("UNANCHORED_CALENDAR_CONVERSION");
 if(!source||!source.register)throw Error("SOURCE_REGISTER_REQUIRED");
 if(source.register==="NAMED_MONTH"){if(!Number.isInteger(source.value)||source.value<1||source.value>12)throw Error("INVALID_NAMED_MONTH");return source.value;}
 if(source.register==="SOLAR_BUILDING"){const b=BR.indexOf(source.value);if(b<0)throw Error("INVALID_SOLAR_BRANCH");return mod(b-2,12)+1;}
 throw Error("UNSUPPORTED_CALENDAR_REGISTER");
}
function plate(yearStem,month,hour){
 const y=STEM.indexOf(yearStem),h=BR.indexOf(hour);if(y<0||h<0)throw Error("YEAR_OR_HOUR_MISSING");
 if(!Number.isInteger(month)||month<1||month>12)throw Error("SOURCE_MONTH_UNRESOLVED");
 const im=mod(month+1-h,12),is=mod(month+1+h,12),b=BR[im],s=STEM[mod(TIGER[y]+mod(im-2,12),10)];
 const element=NAYIN[Math.floor(si(s,b)/2)];
 return {month,ming:b,shen:BR[is],palace:s+b,element,ju:JUS[element]};
}
function yearBuildingPair(yearStem,b){const y=STEM.indexOf(yearStem),i=BR.indexOf(b);if(y<0||i<0)throw Error("BAD_BUILDING");return STEM[mod(TIGER[y]+mod(i-2,12),10)]+b;}
function testP179(){
 let checks=0;function eq(a,b,msg){if(a!==b)throw Error("P179_FAIL "+msg+" "+String(a)+" != "+String(b));checks++;}
 const entries=[
  {id:"HUANG_ZUO_NAMED_NOVEMBER",register:"NAMED_MONTH",value:11,origin:"MING_HUANG_ZUO_MINGWENHAI_J219"},
  {id:"HUANG_ZUO_SOLAR_BUILDING_XU",register:"SOLAR_BUILDING",value:"戌",origin:"SAME_MING_WITNESS_DIFFERENT_REGISTER"},
  {id:"HUANG_ZUO_RECAST_EIGHT",register:"NAMED_MONTH",value:8,origin:"RECAST_NOW_AUGUST_NOT_AN_AUTOMATIC_ZIWEI_INPUT"},
  {id:"YEONGGWANG_OCTOBER",register:"NAMED_MONTH",value:10,origin:"KOREAN_PDF_ELECTRONIC_TEXT_UNSIGHTED_PRINT"},
  {id:"YEONGGWANG_NOVEMBER",register:"NAMED_MONTH",value:11,origin:"SAME_KOREAN_WITNESS_ALTERNATIVE"},
  {id:"LUOSHI_FEBRUARY",register:"NAMED_MONTH",value:2,origin:"SONG_WORK_ELECTRONIC_QUOTATION"},
  {id:"SHANDONG_MARCH_SUSPECT",register:"NAMED_MONTH",value:3,origin:"NA04561_ANOMALOUS_ELECTRONIC_WORDING"}
 ];
 const results=entries.map(e=>({...e,month:lunarOrdinal({register:e.register,value:e.value},"HYPOTHESIS_ONLY"),
  result:plate("庚",lunarOrdinal({register:e.register,value:e.value},"HYPOTHESIS_ONLY"),"申")}));
 const expected=[
  [11,"辰","申","庚辰","金四局"],[9,"寅","午","戊寅","土五局"],
  [8,"丑","巳","己丑","火六局"],[10,"卯","未","己卯","土五局"],
  [11,"辰","申","庚辰","金四局"],[2,"未","亥","癸未","木三局"],
  [3,"申","子","甲申","水二局"]
 ];
 for(let k=0;k<results.length;k++){let r=results[k],e=expected[k];
  eq(r.month,e[0],r.id+" month");eq(r.result.ming,e[1],r.id+" ming");
  eq(r.result.shen,e[2],r.id+" shen");eq(r.result.palace,e[3],r.id+" palace");
  eq(r.result.ju,e[4],r.id+" ju");
 }
 eq(yearBuildingPair("庚","戌"),"丙戌","Huang source 丙戌 internal consistency");
 eq(lunarOrdinal({register:"SOLAR_BUILDING",value:"寅"},"HYPOTHESIS_ONLY"),1,"spring Yin month");
 eq(lunarOrdinal({register:"SOLAR_BUILDING",value:"戌"},"HYPOTHESIS_ONLY"),9,"Xu solar month");
 eq(results[0].result.ju,"金四局","named month 11 differs");
 eq(results[1].result.ju,"土五局","solar building soil");
 eq(results[3].result.ju,"土五局","Korean October soil");
 eq(results[1].result.ming===results[3].result.ming,false,"soil-five cannot identify Ming branch");
 let soil=[];for(let m=1;m<=12;m++){let p=plate("庚",m,"申");eq(p.ju.length>0,true,"valid 12-month output");if(p.ju==="土五局")soil.push(m);}
 eq(soil.join(","),"5,6,9,10","soil-five four-month nonuniqueness");
 const sameFamily=[
  {id:"NA04561_15_PROVINCES",month:3,source_family:"LUOSHI_REQUOTED"},
  {id:"SK1011_YONGZHENG",month:2,source_family:"LUOSHI_REQUOTED"},
  {id:"SIKU_SHANDONG",month:2,source_family:"LUOSHI_REQUOTED"},
  {id:"LUOSHI_QUOTED",month:2,source_family:"LUOSHI_REQUOTED"}
 ];
 eq(new Set(sameFamily.map(x=>x.source_family)).size,1,"one quotation family not 4 independent persons");
 eq(sameFamily.filter(x=>x.month===2).length,3,"February three electronic copies");
 eq(sameFamily.filter(x=>x.month===3).length,1,"March one copy");
 let rejected=false;try{lunarOrdinal({register:"SOLAR_BUILDING",value:"戌"},null)}catch(e){rejected=e.message==="UNANCHORED_CALENDAR_CONVERSION";}eq(rejected,true,"require hypothesis label");
 rejected=false;try{lunarOrdinal({register:"UNKNOWN",value:8},"HYPOTHESIS_ONLY")}catch(e){rejected=true}eq(rejected,true,"reject unknown register");
 eq("CNTS-00047976011"==="CNTS-00047996322",false,"PDF and dated catalogue files differ");
 return {status:"PASS",assertions:checks,scenarios:results,earth_months:soil,months_same_earth_different_palaces:["戌月建→寅命","十月名月→卯命"],quotation_lineage:sameFamily,
  source_identifiers:{Ming_text:"黄佐书孔子通纪后 明文海四库卷219",Ming_Kongzi_Tongji_1501:"1501 dated prefaces in 1803 edition; not a 1501 printing",Korea_U_Kongzi_Tongji:"1563 wooden block catalogue only",Korean_PDF:"CNTS-00047976011",other_1940_catalogue:"CNTS-00047996322"},
  verified_print_fields_193:["孔仲尼之命","阳男","土五局"],unread_print_fields_193:["出生月","时支","命宫原格","身宫原格"],
  limitations:{historical_birth_blind_E3:0,E4_E5:"OPEN",Anhui_Jielan_original_ink_S1:0,Node_CLI:"NOT_RUN",remote_CI:"NOT_RUN"}};
}
if(typeof module!=="undefined"&&module.exports)module.exports={testP179,plate,lunarOrdinal};
if(typeof require!=="undefined"&&typeof module!=="undefined"&&require.main===module)console.log(JSON.stringify(testP179(),null,2));
