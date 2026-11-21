"use strict";
// P184 ChatGPT-Web 2026-11-22: corrigendum of five NaYin map errors in P180-P183.
// Candidate Ming 193/194 birth glyphs remain C2; not historical blind verification.
const ST="甲乙丙丁戊己庚辛壬癸",BR="子丑寅卯辰巳午未申酉戌亥";
const NA=["金","火","木","土","金","火","水","土","金","木","水","土","火","木","水","金","火","木","土","金","火","水","土","金","木","水","土","火","木","水"];
const LEGACY=["金","火","木","土","金","火","水","土","金","木","水","土","火","木","水","金","火","木","土","金","火","水","土","木","火","水","木","土","火","水"];
const START=["甲子","丙寅","戊辰","庚午","壬申","甲戌","丙子","戊寅","庚辰","壬午","甲申","丙戌","戊子","庚寅","壬辰","甲午","丙申","戊戌","庚子","壬寅","甲辰","丙午","戊申","庚戌","壬子","甲寅","丙辰","戊午","庚申","壬戌"];
const T=[2,4,6,8,0,2,4,6,8,0],JU={金:"金四局",木:"木三局",水:"水二局",火:"火六局",土:"土五局"};
const mod=(x,n)=>((x%n)+n)%n;
function sex(y){const i=ST.indexOf(y);if(i<0)throw Error("UNKNOWN_YEAR");return i%2===0?"陽男":"陰男"}
function idx(s,b){const i=ST.indexOf(s),j=BR.indexOf(b);for(let n=0;n<60;n++)if(n%10===i&&n%12===j)return n;throw Error("ILLEGAL_GANZHI")}
function plate(y,m,h,na=NA){const yi=ST.indexOf(y),hi=BR.indexOf(h);if(yi<0||hi<0||!Number.isInteger(m)||m<1||m>12)throw Error("INCOMPLETE_INPUT");const mi=mod(m+1-hi,12),si=mod(m+1+hi,12),s=ST[mod(T[yi]+mod(mi-2,12),10)],k=Math.floor(idx(s,BR[mi])/2);return {ming:BR[mi],shen:BR[si],palace:s+BR[mi],nayinIndex:k,element:na[k],ju:JU[na[k]],maleClass:sex(y)}}
function imagePage(n){if(!Number.isInteger(n)||n<1||n>266)throw Error("BAD_IMAGE_INDEX");return n<=129?{book:1,page:n}:{book:2,page:n-129}}
const CASES=[
 {id:"KONG193",y:"庚",m:11,h:"子",printed:"土五局",printedMale:"陽男",webMale:"陽男",sourceImage:193,birthCertainty:"C2"},
 {id:"ZILU194",y:"癸",m:9,h:"寅",printed:"木三局",printedMale:"陰男",webMale:"陽男",sourceImage:194,birthCertainty:"C2"},
 {id:"YAN194",y:"辛",m:4,h:"卯",printed:"木三局",printedMale:"陰男",webMale:"陽男",sourceImage:194,birthCertainty:"C2"}];
const SOURCE_GATES=["ink73_ankin","ink_five_tiger","ink_nayin","plate193_highres_birth","plate193_highres_palaces","calendar_month_register"];
function sourceEligible(x){for(const k of SOURCE_GATES)if(x[k]!==true)throw Error("BLOCK:"+k);return true}
function runP184(){let n=0;const eq=(a,b,k)=>{if(a!==b)throw Error("P184_TEST_FAILED "+k+": "+JSON.stringify(a)+" != "+JSON.stringify(b));n++};
 const changes=[];for(let i=0;i<30;i++){eq(idx(START[i][0],START[i][1])/2,i,"30 independent sexagenary starts");if(NA[i]!==LEGACY[i])changes.push({index:i,pair:START[i],legacy:LEGACY[i],corrected:NA[i]})}
 eq(changes.map(x=>x.index).join(","),"23,24,26,27,28","five legacy shifted pairs");
 let affected=0,all=0;for(const y of ST)for(let m=1;m<=12;m++)for(const h of BR){const p=plate(y,m,h),old=plate(y,m,h,LEGACY);affected+=p.ju!==old.ju;eq(typeof p.ju,"string","full grid valid");all++}
 eq(all,1440,"10x12x12");eq(affected,240,"240 bad previous outputs");
 const cases=CASES.map(c=>({...c,computed:plate(c.y,c.m,c.h),agreement:plate(c.y,c.m,c.h).ju===c.printed}));
 for(const c of cases){eq(c.computed.maleClass,c.printedMale,"original male-class matches stem");eq(c.birthCertainty,"C2","not certified birth")}
 eq(cases[0].computed.palace,"戊子","Kong conditional");eq(cases[0].computed.ju,"火六局","Kong fire");eq(cases[0].agreement,false,"Kong discrepancy");
 eq(cases[1].computed.palace,"庚申","Zilu palace");eq(cases[1].computed.ju,"木三局","Zilu wood");eq(cases[1].agreement,true,"Zilu matches");
 eq(cases[2].computed.palace,"庚寅","Yan palace");eq(cases[2].computed.ju,"木三局","Yan wood");eq(cases[2].agreement,true,"Yan matches");
 for(const k of [1,2])eq(cases[k].webMale===cases[k].printedMale,false,"194 website 阳男 wrong");
 for(const params of [["癸",9,"丑"],["癸",9,"寅"],["辛",4,"寅"],["辛",4,"卯"]])eq(plate(...params).ju,"木三局","adjacent-hour non-identifiability");
 eq(plate("癸",9,"卯").ju,"火六局","Zilu plus hour differs");eq(plate("辛",4,"辰").ju,"土五局","Yan plus hour differs");
 for(let i=1;i<=266;i++){const p=imagePage(i);eq(p.page+(p.book===2?129:0),i,"image index roundtrip")}
 eq(imagePage(193).page,64,"193 book 2 page64");eq(imagePage(194).page,65,"194 book 2 page65");
 const synthetic=Object.fromEntries(SOURCE_GATES.map(k=>[k,true]));eq(sourceEligible(synthetic),true,"synthetic eligible");
 for(const k of SOURCE_GATES){let blocked=false;try{sourceEligible({...synthetic,[k]:false})}catch(e){blocked=true;eq(e.message,"BLOCK:"+k,"source gate false")};eq(blocked,true,"source gate rejection")}
 const observed={ink73_ankin:true,ink_five_tiger:false,ink_nayin:false,plate193_highres_birth:false,plate193_highres_palaces:false,calendar_month_register:false};
 let blockedBy="";try{sourceEligible(observed)}catch(e){blockedBy=e.message};eq(blockedBy.startsWith("BLOCK:"),true,"current source not eligible");
 const branches={A:"葉氏書林/南陽堂較梓，潘希尹補輯，七卷，紅葉山文庫子060-0001",B:"金陵益軒唐謙梓，陳道校，全集，獨立傳本",C:"1607年續道藏三卷紫微斗數",D:"黃胤錫俗傳唐本；實物未核",E:"現代LFDSK計算軟件圖"};
 eq(branches.A===branches.B,false,"publisher-negative-control");
 return {status:"PASS",assertions:n,correction:{affected_of_1440:affected,five_groups:changes,prior_files_impacted:["P180","P181","P182","P183"],prior_unchanged_key_cases:["庚年m11子=戊子火六","庚年m9子=丙戌土五","庚年m10子=丁亥土五"],interpretation:"Preserve previous code as provenance; do not claim full-map accuracy of old checks"},cases,source_images:{73:"original Ming AnMing start/clock rule visibly readable",85:"original 木三水二 bureau",86:"original 火六土五 bureau",193:"Ming 孔仲尼 C2 birth and known 土五",194:"Ming 子路 顏亞聖 two yin wood3 examples; web wrongly transcribes 阳男",target193:imagePage(193),target194:imagePage(194),highres2000_193:"NOT_RETRIEVED"},edition_branches:branches,actual_source_gate:observed,limitations:{historical_intraprint_contradiction:"UNPROVEN_REQUIRES_MORE_ORIGINAL_INK",controls:"NONBLIND_C2",old_code_30_pair_reference:"FIVE_ELEMENT_MISMATCHES_FOUND",E3_real_independent_births:0,remote_CI:"NOT_RUN",Node_CLI:"NOT_RUN"}};
}
if(typeof module!=="undefined"&&module.exports)module.exports={runP184,plate,imagePage};
if(typeof require!=="undefined"&&typeof module!=="undefined"&&require.main===module)console.log(JSON.stringify(runP184(),null,2));
