"use strict";
// P174 [ChatGPT-Web]. E1 arithmetic and E2 disclosed editorial records; not an E3 blind test.
// Rule: source-specific Ziwei lunar month m 1..12; zi-hour h=0, chou=1, ...
const B="子丑寅卯辰巳午未申酉戌亥", mod=x=>((x%12)+12)%12;
function pair(m,h){if(!Number.isInteger(m)||m<1||m>12)throw Error("MONTH_REQUIRED");if(!Number.isInteger(h)||h<0||h>11)throw Error("HOUR_REQUIRED");return [mod(m+1-h),mod(m+1+h)];}
function inverse(m,M){return mod(m+1-M);}
const edits=[
 {id:"ZJ1",year:"癸丑",m:9,day:9,old:"戌",revised:"寅"},
 {id:"ZJ2",year:"戊辰",m:10,day:18,old:"卯",revised:"午"},
 {id:"ZJ3",year:"丙辰",m:10,day:28,old:"丑",revised:"子"}
];
function testP174(){
 let checks=0;const ok=(x,msg)=>{if(!x)throw Error("FAIL "+msg);checks++};
 const classes=new Map();
 for(let m=1;m<=12;m++)for(let h=0;h<12;h++){
   let [M,S]=pair(m,h),k=M+","+S;if(!classes.has(k))classes.set(k,[]);classes.get(k).push([m,h]);
   let mm=((m+5)%12)+1,hh=mod(h+6),[M2,S2]=pair(mm,hh);
   ok(M===M2&&S===S2,"six shift");
   ok(inverse(m,M)===h,"inverse fixed month");
   ok(mod(M+S)===mod(2*(m+1)),"sum invariant");
 }
 ok(classes.size===72,"72 distinct outputs");
 for(const entries of classes.values()){ok(entries.length===2,"two preimages each");}
 let cases=edits.map(e=>{
   let a=pair(e.m,B.indexOf(e.old)),b=pair(e.m,B.indexOf(e.revised));
   ok(a[0]!==b[0]||a[1]!==b[1],e.id);
   return {id:e.id,source_year:e.year,month:e.m,day:e.day,original_hour_annotated:e.old,revised_chart_hour_annotated:e.revised,original_conditional_prediction:a.map(x=>B[x]).join("/"),revised_conditional_prediction:b.map(x=>B[x]).join("/"),printed_ink_output:"NOT_READ",named_person:"NOT_IDENTIFIED"};
 });
 ok(cases[0].original_conditional_prediction==="子/申"&&cases[0].revised_conditional_prediction==="申/子","ZJ1 expected");
 ok(cases[1].original_conditional_prediction==="申/寅"&&cases[1].revised_conditional_prediction==="巳/巳","ZJ2 expected");
 ok(cases[2].original_conditional_prediction==="戌/子"&&cases[2].revised_conditional_prediction==="亥/亥","ZJ3 expected");
 let rejected=false;try{pair(undefined,1)}catch(e){rejected=e.message==="MONTH_REQUIRED"}ok(rejected,"null month rejected");
 return {status:"PASS",checks,inputs:144,distinct_double_palace_outputs:72,preimages_each:2,cases,ancient_named_blinded_E3:0,source_caveat:"disclosed, modern collation; not printed image or blind proof"};
}
if(typeof module!=="undefined"&&module.exports)module.exports={pair,testP174};
if(typeof require!=="undefined"&&typeof module!=="undefined"&&require.main===module)console.log(JSON.stringify(testP174(),null,2));