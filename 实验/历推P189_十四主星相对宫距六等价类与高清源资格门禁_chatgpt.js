"use strict";
// P189 2026-11-22 [ChatGPT-Web] A NEW, standalone six-class cross-star distance audit.
// Historical data: original image193 real main-star positions = [] (none independently read).
const BR=[..."子丑寅卯辰巳午未申酉戌亥"];
const NORTH={紫微:0,天機:-1,太陽:-3,武曲:-4,天同:-5,廉貞:-8};
const SOUTH={天府:0,太陰:1,貪狼:2,巨門:3,天相:4,天梁:5,七殺:6,破軍:10};
const CROSS=Object.keys(NORTH).flatMap(a=>Object.keys(SOUTH).map(b=>[a,b]));
const mod=(x,n)=>((x%n)+n)%n;
function distance(a,b){let x=mod(a-b,12);return Math.min(x,12-x)}
function chart(z){if(!Number.isInteger(z)||z<0||z>11)throw Error("BAD_ZIWEI_SLOT");let out={};for(let [k,v] of Object.entries(NORTH))out[k]=mod(z+v,12);for(let [k,v] of Object.entries(SOUTH))out[k]=mod(4-z+v,12);return out}
function full(z){let s=chart(z);return CROSS.map(([a,b])=>distance(s[a],s[b])).join(",")}
function short(z){let s=chart(z);return distance(s.紫微,s.天府)+"|"+distance(s.紫微,s.貪狼)}
function provenanceGate(distances,source){if(source!=="TWO_INDEPENDENT_ORIGINAL_GLYPH_READS")throw Error("ORIGINAL_GLYPH_NOT_READ");if(!Array.isArray(distances)||distances.length!==2||!distances.every(x=>Number.isInteger(x)&&x>=0&&x<=6))throw Error("BAD_MEASUREMENT");return distances.join("|")}
const OLD193={source:"Japan National Archives Zi060-0001 / Nanyang seven volume scanned #193",actual_main_star_readings:[],birth_text:"C2 provisional",verified_label:"孔仲尼之命 陽男 土五局",original_2000_and_6300:"NOT_RETRIEVED"};
const HD={shuge:"https://www.shuge.org/view/zi_wei_dou_shu_quan_shu/",color_MB_catalogued:813,BW_MB_catalogued:34.5,gallery_preview_opened:"1000x868",HD_color_acquired:false,HD_bw_acquired:false,same_source_object_catalogue:"Zi060-0001; pixel identity not checked",sndmp_book2_page64_opened:false};
function testP189(){let n=0;function eq(a,b,tag){if(a!==b)throw Error("P189_FAIL "+tag+" "+JSON.stringify(a)+" !== "+JSON.stringify(b));n++}
eq(CROSS.length,48,"48 across families");const expected=[["子","午"],["丑","未"],["寅","申"],["卯","酉"],["辰","戌"],["巳","亥"]];
const sets=new Map();for(let k=0;k<12;k++){let p=full(k);if(!sets.has(p))sets.set(p,[]);sets.get(p).push(BR[k])}
eq(JSON.stringify([...sets.values()]),JSON.stringify(expected),"six antipodal equivalence classes");
for(let k=0;k<12;k++){eq(full(k),full(mod(k+6,12)),"all 48 distances same for z+6");eq(short(k),short(mod(k+6,12)),"2 chosen pairs same for z+6")}
let max=0;for(const [a,b] of CROSS){const count=new Set(BR.map((_,k)=>{let s=chart(k);return distance(s[a],s[b])})).size;max=Math.max(max,count);eq(count<=4,true,"one pair 4 values max")}eq(max,4,"max classes for one pair");
eq(new Set(BR.map((_,k)=>short(k))).size,6,"two chosen pairs exactly six classes");
eq(short(BR.indexOf("酉")),"2|0","fire six if day1");eq(short(BR.indexOf("卯")),"2|0","fire antipode");
eq(short(BR.indexOf("午")),"4|6","soil five if day1");eq(short(BR.indexOf("子")),"4|6","soil antipode");
eq(provenanceGate([2,0],"TWO_INDEPENDENT_ORIGINAL_GLYPH_READS"),"2|0","synthetic conditional fire");
eq(provenanceGate([4,6],"TWO_INDEPENDENT_ORIGINAL_GLYPH_READS"),"4|6","synthetic conditional soil");
for(const [v,src] of [[[2,0],"LFDSK"],[[4,6],"INFERRED"],[[2,"0"],"TWO_INDEPENDENT_ORIGINAL_GLYPH_READS"],[null,"TWO_INDEPENDENT_ORIGINAL_GLYPH_READS"]]){let blocked=false;try{provenanceGate(v,src)}catch(e){blocked=true}eq(blocked,true,"real source required")}
let sym=0;for(let k=0;k<12;k++){let s=chart(k);for(let flip of [-1,1])for(let rotation=0;rotation<12;rotation++)for(let [a,b] of CROSS){eq(distance(mod(flip*s[a]+rotation,12),mod(flip*s[b]+rotation,12)),distance(s[a],s[b]),"rotations/reflections x all pairs");sym++}}eq(sym,13824,"12x24x48");
eq(OLD193.actual_main_star_readings.length,0,"no fabricated original stars");
eq(HD.HD_color_acquired,false,"813MB file not acquired");eq(HD.HD_bw_acquired,false,"34.5MB file not acquired");eq(HD.sndmp_book2_page64_opened,false,"2000px target not acquired");
return {status:"PASS",assertions:n,classes:expected,math:{twelve_absolute_houses:12,distinct_relative_classes:6,max_single_pair_classes:4,two_chosen_pairs:["紫微-天府","紫微-貪狼"],two_pair_distinct_classes:6,fire_day1_pattern:"2|0 -> 卯/酉",soil_day1_pattern:"4|6 -> 子/午",identity:"north=z+a, south=4-z+b, cross gap=2z+a-b-4 (mod12)",halfcircle_ambiguity:"z and z+6 identical even with 48 cross-pair distances",needs_absolute_original_branch_anchor:true,dihedral_checks:sym},original:OLD193,highres_catalogue:HD,original_read_status:"UNREAD",historic_birth_E3:0,Node_CLI:"NOT_RUN",remote_CI:"NOT_RUN"};
}
if(typeof module!=="undefined"&&module.exports)module.exports={testP189,full,short,chart};
if(typeof require!=="undefined"&&typeof module!=="undefined"&&require.main===module)console.log(JSON.stringify(testP189(),null,2));
