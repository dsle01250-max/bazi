"use strict";
// [ChatGPT-Web] P181 2026-11-22. Conditional hypothesis H is NOT verified from original 193 ink.
// E1 computations only; original birth date/time and palace labels remain UNREAD.
const STEM="甲乙丙丁戊己庚辛壬癸",BR="子丑寅卯辰巳午未申酉戌亥";
const NAYIN=["金","火","木","土","金","火","水","土","金","木","水","土","火","木","水","金","火","木","土","金","火","水","土","木","火","水","木","土","火","水"];
const TIGER=[2,4,6,8,0,2,4,6,8,0],JUS={金:"金四局",木:"木三局",水:"水二局",火:"火六局",土:"土五局"};
const mod=(x,n)=>((x%n)+n)%n;
function pairIndex(s,b){const a=STEM.indexOf(s),c=BR.indexOf(b);for(let k=0;k<60;k++)if(k%10===a&&k%12===c)return k;throw Error("ILLEGAL_PAIR")}
function plate(y,m,h){const yi=STEM.indexOf(y),hi=BR.indexOf(h);if(yi<0||hi<0||m<1||m>12)throw Error("BAD_INPUT");const mi=mod(m+1-hi,12),si=mod(m+1+hi,12),st=STEM[mod(TIGER[yi]+mod(mi-2,12),10)],el=NAYIN[Math.floor(pairIndex(st,BR[mi])/2)];return {month:m,hour:h,ming:BR[mi],shen:BR[si],palace:st+BR[mi],ju:JUS[el]}}
function testP181(){
 let n=0;const eq=(a,b)=>{if(a!==b)throw Error("P181_FAIL "+a+" != "+b);n++};
 const cs=[["庚",11,"子","子","子","戊子","火六局"],["庚",10,"子","亥","亥","丁亥","土五局"],["庚",11,"丑","亥","丑","丁亥","土五局"],["庚",12,"子","丑","丑","己丑","火六局"],["庚",11,"亥","丑","亥","己丑","火六局"],["庚",9,"申","寅","午","戊寅","土五局"],["庚",10,"申","卯","未","己卯","土五局"]];
 for(const [y,m,h,mi,sh,p,j] of cs){let r=plate(y,m,h);eq(r.ming,mi);eq(r.shen,sh);eq(r.palace,p);eq(r.ju,j)}
 const hours=[...BR].filter(h=>plate("庚",11,h).ju==="土五局");
 const months=Array.from({length:12},(_,i)=>i+1).filter(m=>plate("庚",m,"子").ju==="土五局");
 const stems=[...STEM].filter(s=>plate(s,11,"子").ju==="土五局");
 eq(hours.join(","),"丑,寅,酉,戌");eq(months.join(","),"1,2,9,10");eq(stems.join(","),"丙,辛");eq(stems.filter(s=>STEM.indexOf(s)%2===0).join(","),"丙");
 let earth=0;const keys=new Map();for(let m=1;m<=12;m++)for(const h of BR){let p=plate("庚",m,h),k=p.ming+"|"+p.shen;earth+=p.ju==="土五局";keys.set(k,(keys.get(k)||0)+1);let alt=plate("庚",mod(m+5,12)+1,BR[mod(BR.indexOf(h)+6,12)]);eq(p.ming,alt.ming);eq(p.shen,alt.shen);eq(p.ju,alt.ju)}
 eq(earth,48);eq(keys.size,72);eq([...keys.values()].every(v=>v===2),true);eq(plate("庚",11,"丑").shen===plate("庚",10,"子").shen,false);
 let rejects=0;for(const v of [{birth:false,sameEdition:true,rule:true},{birth:true,sameEdition:false,rule:true},{birth:true,sameEdition:true,rule:false}]){try{if(!v.birth||!v.sameEdition||!v.rule)throw Error("UNVERIFIED_ORIGINAL");}catch(e){eq(e.message,"UNVERIFIED_ORIGINAL");rejects++}}eq(rejects,3);
 return {status:"PASS",assertions:n,hypothesis:{source_ink:"UNVERIFIED",year:"庚",month:11,hour:"子",computed:plate("庚",11,"子")},nearest_single_parameter_earth5:[plate("庚",10,"子"),plate("庚",11,"丑")],month11_soil_hours:hours,zi_hour_soil_months:months,conditional_soil_stems:stems,earth_inputs:earth,palace_pairs:keys.size,original_193_ink_month_hour:"UNKNOWN",E3_historical_real_birth:0,Node_CLI:"NOT_RUN",remote_CI:"NOT_RUN"};
}
if(typeof module!=="undefined"&&module.exports)module.exports={testP181,plate};
if(typeof require!=="undefined"&&typeof module!=="undefined"&&require.main===module)console.log(JSON.stringify(testP181(),null,2));
