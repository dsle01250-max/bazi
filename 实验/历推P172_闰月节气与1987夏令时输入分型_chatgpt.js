"use strict";
// P172: historically typed calendar adapters; E1 local independent JS audit.
// Source-specific: 金镜月计 uses Jie; 紫微卷三安身命 leap6 -> seventh month.
// Do not transfer either convention to 太乙命法月卦 without original evidence.
const MIN=Date.parse("1987-07-26T00:00:00+08:00");
const MAX=Date.parse("1987-08-24T00:00:00+08:00");
const JIE=Date.parse("1987-08-08T09:29:00+08:00");
const S="甲乙丙丁戊己庚辛壬癸",B="子丑寅卯辰巳午未申酉戌亥";
function check(c,m){if(!c)throw Error("P172 "+m);}
function monthBranch(i){if(i<1||i>12)throw Error("month");return B[(i+1)%12];}
function inLeap6(t){if(!Number.isFinite(t)||t<MIN||t>=MAX)throw Error("Outside 1987 leap-six benchmark");}
function jinJingSolarMonth(t){inLeap6(t);return t<JIE?6:7;}
function citedZiweiMingShenMonth(t){inLeap6(t);return 7;}
function taiyiMingfaMonthGua(){throw Error("UNDETERMINED: not inherited from JinJing month count");}
function beijingSummerWallClock(iso){if(!/^1987-08-\d\dT\d\d:\d\d:\d\d$/.test(iso))throw Error("August 1987 only");return Date.parse(iso+"+09:00");}
function day1688(s){if(!/^1688-\d\d-\d\d$/.test(s))throw Error("1688 anchor only");let delta=(Date.parse(s+"T00:00:00Z")-Date.parse("1688-05-28T00:00:00Z"))/86400000;return ((7+delta)%60+60)%60;}
function stemBranchDay(j){return S[j%10]+B[j%12];}
function fiveRatHour(j,h){return S[(2*(j%5)+h)%10]+B[h];}
function test(){
 const a=beijingSummerWallClock("1987-08-02T12:00:00"),b=beijingSummerWallClock("1987-08-15T12:00:00");
 check((MAX-MIN)/86400000===29,"month 29 nominal days");
 check(JIE===Date.parse("1987-08-08T10:29:00+09:00"),"CST/JST/DST absolute time");
 check(jinJingSolarMonth(a)===6&&jinJingSolarMonth(b)===7,"solar phase switches within leap6");
 check(monthBranch(jinJingSolarMonth(a))==="未"&&monthBranch(jinJingSolarMonth(b))==="申","solar branch");
 check(citedZiweiMingShenMonth(a)===7&&citedZiweiMingShenMonth(b)===7,"Ziwei quoted leap-month convention");
 check(stemBranchDay(day1688("1688-05-20"))==="癸亥"&&stemBranchDay(day1688("1688-05-28"))==="辛未","historical negative control");
 check(fiveRatHour(day1688("1688-05-28"),2)==="庚寅","hypothetical five-rat hour");
 let stopped=false;try{taiyiMingfaMonthGua();}catch(e){stopped=true;}check(stopped,"no cross-system inference");
 return {status:"PASS",solar_before_days:(JIE-MIN)/86400000,solar_after_days:(MAX-JIE)/86400000,
  early:{date:"1987-08-02",solar:"未",lunar_label:"闰六月",ziwei_month:"七月"},
  late:{date:"1987-08-15",solar:"申",lunar_label:"闰六月",ziwei_month:"七月"},
  standard_time:"1987-08-08 09:29 UTC+8",summer_wall_time:"1987-08-08 10:29 UTC+9",
  historical_day_control:"1688-05-20癸亥 → 1688-05-28辛未; hypothetical hour庚寅"};
}
if(typeof console!=="undefined")console.log(JSON.stringify(test(),null,2));
