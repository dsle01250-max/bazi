"use strict";
// P176, 2026-11-22. Evidence-source ID gate, NOT a historical natal blind test.
const books={
 JIELAN_1581:{title:"新刻纂集紫微斗數捷覽",juan:4,archive:"安徽省博物館"},
 QUANSHU_NANYANG:{title:"新鋟希夷陳先生紫微斗數全書",juan:7,archive:"日本國立公文書館內閣文庫",frames:266,juan6:[193,250]}
};
function admitFigure(book,juan,frame){
 const b=books[book];if(!b)return {ok:false,reason:"UNKNOWN_WORK"};
 if(!Number.isInteger(juan)||juan<1||juan>b.juan)return {ok:false,reason:"VOLUME_EXCEEDS_BOOK"};
 if(frame!==null){
  if(book!=="QUANSHU_NANYANG")return {ok:false,reason:"FRAME_OF_DIFFERENT_BOOK"};
  if(!Number.isInteger(frame)||frame<1||frame>b.frames)return {ok:false,reason:"FRAME_NOT_PRESENT"};
  if(juan===6&&(frame<193||frame>250))return {ok:false,reason:"FRAME_NOT_IN_VOLUME6"};
 }
 return {ok:true,reason:"SOURCE_SCOPE_ONLY"};
}
function independentBirthGate(c){
 const misses=[];
 for(const field of ["named_person","independent_birth_date","independent_birth_hour","original_print_page","preregistered_model","hidden_target","same_book_source"]){
  if(!c[field])misses.push(field);
 }
 if(c.disputed_birth_year)misses.push("disputed_birth_year");
 if(c.preexposed_chart)misses.push("preexposed_chart");
 return {eligible:misses.length===0,misses};
}
const mod=(x,n)=>((x%n)+n)%n;
function prolepticCycle(bce){
 if(!Number.isInteger(bce)||bce<1)throw Error("BCE_REQUIRED");
 const astro=1-bce,n=mod(astro-1984,60);
 return "甲乙丙丁戊己庚辛壬癸"[n%10]+"子丑寅卯辰巳午未申酉戌亥"[n%12];
}
function testP176(){
 let checked=0;const e=(a,b,name)=>{if(a!==b)throw Error("P176 "+name+" "+a+" != "+b);checked++};
 e(admitFigure("JIELAN_1581",4,null).ok,true,"Jielan 4 books");
 e(admitFigure("JIELAN_1581",5,null).reason,"VOLUME_EXCEEDS_BOOK","web j5 not original");
 e(admitFigure("JIELAN_1581",6,null).reason,"VOLUME_EXCEEDS_BOOK","web j6 forbidden");
 e(admitFigure("JIELAN_1581",3,193).reason,"FRAME_OF_DIFFERENT_BOOK","no Nanyang import");
 e(admitFigure("QUANSHU_NANYANG",6,193).ok,true,"first frame");
 e(admitFigure("QUANSHU_NANYANG",6,250).ok,true,"last frame");
 e(admitFigure("QUANSHU_NANYANG",6,192).reason,"FRAME_NOT_IN_VOLUME6","early");
 e(admitFigure("QUANSHU_NANYANG",6,251).reason,"FRAME_NOT_IN_VOLUME6","late");
 e(admitFigure("QUANSHU_NANYANG",8,null).reason,"VOLUME_EXCEEDS_BOOK","eight");
 e(admitFigure("QUANSHU_NANYANG",6,267).reason,"FRAME_NOT_PRESENT","overflow");
 e(250-193+1,58,"volume6 frame count");
 e(prolepticCycle(551),"庚戌","BCE 551 arithmetic only");
 e(prolepticCycle(552),"己酉","BCE 552 arithmetic only");
 const kong={named_person:true,independent_birth_date:false,independent_birth_hour:false,
  original_print_page:true,preregistered_model:false,hidden_target:false,same_book_source:true,
  disputed_birth_year:true,preexposed_chart:true};
 const g=independentBirthGate(kong);
 e(g.eligible,false,"historic person chart not E3");
 for(const miss of ["independent_birth_date","independent_birth_hour","disputed_birth_year","preexposed_chart"]){
  e(g.misses.includes(miss),true,"missing "+miss);
 }
 e(independentBirthGate({...kong,same_book_source:false}).misses.includes("same_book_source"),true,"crosswork");
 const synthetic={named_person:true,independent_birth_date:true,independent_birth_hour:true,original_print_page:true,
  preregistered_model:true,hidden_target:true,same_book_source:true,disputed_birth_year:false,preexposed_chart:false};
 e(independentBirthGate(synthetic).eligible,true,"synthetic schema only");
 e(independentBirthGate({...synthetic,hidden_target:false}).eligible,false,"unmasked");
 e(independentBirthGate({...synthetic,independent_birth_hour:false}).eligible,false,"hourless");
 return {status:"PASS",assertions:checked,books,web_attribution:"MISMATCH_4_VOLUMES_WITH_WEB_VOLUME_6",
  seen_original_chart:{work:"QUANSHU_NANYANG",juan:6,frame:193,side:"left",title:"孔仲尼之命",label:"陽男 土五局",
    witness:"THIRD_PARTY_ARCHIVE_DERIVED_IMAGE_VIEWED",official_page:"403_NOT_DIRECTLY_FETCHED"},
  Quanshu_page_group:[193,250],named_birth_E3:0,Jielan_three_original_chart_S1:0,
  BCE_551_552_cycle_demonstration:"MODERN_PROLEPTIC_ONLY_NOT_ZHOU_CALENDAR",
  remote_CI:"NOT_RUN"};
}
if(typeof module!=="undefined"&&module.exports)module.exports={admitFigure,independentBirthGate,testP176};
if(typeof require!=="undefined"&&typeof module!=="undefined"&&require.main===module)console.log(JSON.stringify(testP176(),null,2));
