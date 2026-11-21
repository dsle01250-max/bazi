"use strict";
// P188 [ChatGPT-Web] 2026-11-22. Phase-free twelve-palace relative-star distance test.
// Actual original image193 star observations remain empty; no historical closure.
const BR=[..."子丑寅卯辰巳午未申酉戌亥"];
const NORTH={紫微:0,天機:-1,太陽:-3,武曲:-4,天同:-5,廉貞:-8},SOUTH={天府:0,太陰:1,貪狼:2,巨門:3,天相:4,天梁:5,七殺:6,破軍:10},STARS=[...Object.keys(NORTH),...Object.keys(SOUTH)];
const perimeter=[[0,0],[0,1],[0,2],[0,3],[1,3],[2,3],[3,3],[3,2],[3,1],[3,0],[2,0],[1,0]];
const mod=(a,n)=>((a%n)+n)%n;
function circ(a,b){if(!Number.isInteger(a)||!Number.isInteger(b)||a<0||a>11||b<0||b>11)throw Error("BAD_SLOT");let d=mod(a-b,12);return Math.min(d,12-d)}
function stars(zi){let k=BR.indexOf(zi),fu=mod(4-k,12),o={};if(k<0)throw Error("BAD_ZIWEI");for(const [s,d]of Object.entries(NORTH))o[s]=mod(k+d,12);for(const [s,d]of Object.entries(SOUTH))o[s]=mod(fu+d,12);return o}
const fire=stars("酉"),soil=stars("午");
function pair(a,b){if(a===b||!STARS.includes(a)||!STARS.includes(b))throw Error("BAD_STAR_PAIR");let f=circ(fire[a],fire[b]),s=circ(soil[a],soil[b]);return {a,b,cross:(a in NORTH)!==(b in NORTH),fire:f,soil:s,informative:f!==s}}
const actual=[];
function interpret(x){if(!Array.isArray(x))throw Error("NOT_ARRAY");if(!x.length)return "UNREAD";let m=new Map();for(let o of x){if(!o||!STARS.includes(o.star)||!Number.isInteger(o.slot)||o.slot<0||o.slot>11||o.source!=="MING_NANYANG_193"||o.proof!=="DOUBLE_READ_ORIGINAL")throw Error("UNVERIFIED_GLYPH");if(m.has(o.star))throw Error("DUPLICATE");m.set(o.star,o.slot)}if(m.size<2)return "ONLY_ONE_STAR";let entries=[...m],f=0,s=0,o=0,used=0;for(let i=0;i<entries.length;i++)for(let j=i+1;j<entries.length;j++){let [a,sa]=entries[i],[b,sb]=entries[j],p=pair(a,b);if(!p.informative)continue;used++;let d=circ(sa,sb);f+=d===p.fire;s+=d===p.soil;o+=d!==p.fire&&d!==p.soil}return !used?"NO_INFORMATIVE_PAIR":o?"OTHER_RECHECK":f&&s?"MIXED_RECHECK":f?"FIRE_HINT":"SOIL_HINT"}
function runP188(){let c=0;const eq=(a,b,k)=>{if(a!==b)throw Error("P188:"+k+":"+JSON.stringify(a)+" != "+JSON.stringify(b));c++};
let cross=[],intra=[];for(let i=0;i<STARS.length;i++)for(let j=i+1;j<STARS.length;j++){let x=pair(STARS[i],STARS[j]);(x.cross?cross:intra).push(x)}
eq(cross.length,48,"cross");eq(intra.length,43,"within");eq(cross.filter(x=>x.informative).length,40,"cross informative");eq(cross.filter(x=>!x.informative).length,8,"cross nondiagnostic");eq(intra.every(x=>!x.informative),true,"all intra nondiagnostic");
eq(pair("紫微","天府").fire,2,"fire purple fu");eq(pair("紫微","天府").soil,4,"soil purple fu");eq(pair("紫微","貪狼").fire,0,"fire purple wolf");eq(pair("紫微","貪狼").soil,6,"soil purple wolf");eq(pair("太陽","天梁").fire,6,"fire sun liang");eq(pair("太陽","天梁").soil,0,"soil sun liang");
eq(perimeter.length,12,"twelve cells");for(let i=0;i<12;i++){let a=perimeter[i],b=perimeter[(i+1)%12];eq(Math.abs(a[0]-b[0])+Math.abs(a[1]-b[1]),1,"perimeter adjacency")}
for(const p of cross)for(const sign of [-1,1])for(let rotate=0;rotate<12;rotate++){eq(circ(mod(sign*fire[p.a]+rotate,12),mod(sign*fire[p.b]+rotate,12)),p.fire,"fire all D12");eq(circ(mod(sign*soil[p.a]+rotate,12),mod(sign*soil[p.b]+rotate,12)),p.soil,"soil all D12")}
const R=(star,slot)=>({star,slot,source:"MING_NANYANG_193",proof:"DOUBLE_READ_ORIGINAL"});
for(const [input,expect]of [[[],"UNREAD"],[[R("紫微",9)],"ONLY_ONE_STAR"],[[R("紫微",9),R("天府",7)],"FIRE_HINT"],[[R("紫微",6),R("天府",10)],"SOIL_HINT"],[[R("紫微",9),R("貪狼",9)],"FIRE_HINT"],[[R("紫微",6),R("貪狼",0)],"SOIL_HINT"],[[R("紫微",9),R("天機",8)],"NO_INFORMATIVE_PAIR"],[[R("紫微",9),R("天府",9)],"OTHER_RECHECK"],[[R("紫微",9),R("天府",7),R("貪狼",3)],"MIXED_RECHECK"]])eq(interpret(input),expect,"synthetic");
for(const input of [null,[R("紫微",9),R("紫微",7)],[{...R("紫微",9),source:"LFDSK"}],[{...R("紫微",9),proof:"INFERRED"}],[R("紫微",15)]]){let denied=false;try{interpret(input)}catch(e){denied=true}eq(denied,true,"gate rejects invalid original")}
eq(actual.length,0,"no original pair read");eq(interpret(actual),"UNREAD","historical outcome unread");
const strong=cross.filter(x=>x.fire===0&&x.soil===6||x.fire===6&&x.soil===0);eq(strong.length,8,"strongest 8");
return {status:"PASS",assertions:c,provenance:{image:"https://changxianyi.com/wp-content/uploads/cxy-guji-images/ziwei-nanyang-ming-20261112/nanyang-193.jpg",known_ink:"孔仲尼之命,陽男,土五局",birth:"C2 candidate, not highres verified",star_positions:actual,actual_classification:interpret(actual),zodiac_axis:"UNVERIFIED",IIIF_2000:"NOT_RETRIEVED",IIIF_6300:"NOT_RETRIEVED",other_PDF:"search text only; screenshot HTTP404",historical_E3:0},geometry:{cross:48,cross_informative:40,cross_uninformative:8,within:43,within_informative:0,rotations:12,reflections:2,ring:perimeter,ziwei_tianfu:{fire:2,soil:4},ziwei_tanlang:{fire:0,soil:6},taiyang_tianliang:{fire:6,soil:0},strong_pairs:strong,unhelpful_pairs:cross.filter(x=>!x.informative)},caveat:"This is E1 identifiability, NOT source observation; 14 stars are correlated outputs, not independent witnesses.",Node_CLI:"NOT_RUN",remote_CI:"NOT_RUN"};
}
if(typeof module!=="undefined"&&module.exports)module.exports={runP188,interpret,pair};
if(typeof require!=="undefined"&&typeof module!=="undefined"&&require.main===module)console.log(JSON.stringify(runP188(),null,2));
