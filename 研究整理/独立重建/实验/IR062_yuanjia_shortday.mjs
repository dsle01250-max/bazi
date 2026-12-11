// IR062 frozen IR059 prefix; actual V8 twice, Node wrapper not CLI tested.
const result=(()=>{
// IR059: Yuanjia native calendar, Song shu 13 lines 114–250; institutional contrast vol12 599–602.
// Ordinary lunar anomaly rows only; no recovered final short-day correction.
const D=752,T=22207,P=20721,H=939,days=222070,months=7520;
const R=[25,23,20,16,11,6,0,-5,-9,-12,-15,-18,-20,-22,24,22,20,17,12,6,0,-5,-9,-13,-17,-20,-23];
const A=[0,18800,36096,51136,63168,71440,75952,75952,72192,65424,56400,45120,31584,16544,0,18048,34592,49632,62416,71440,75952,75952,72192,65424,55648,42864,27824];
const K=[2,3,4,5,5,6,5,4,3,3,3,2,2,2,2,2,3,5,6,6,5,4,4,4,3,3,2];
const V=[260,258,255,251,246,241,235,230,226,223,220,217,215,213,211,213,215,218,223,229,235,240,244,248,252,255,258];
const anomaly=[17663,3043,9144,15245,625,6726],node=[877,279,620,22,363,704],mod=(a,n)=>(a%n+n)%n;
const label=i=>'甲乙丙丁戊己庚辛壬癸'[mod(i,10)]+'子丑寅卯辰巳午未申酉戌亥'[mod(i,12)];
function phase(e,j){
 const raw=j*T,day=Math.floor(raw/D),small=raw%D,ph=mod(raw+anomaly[e],P),i=Math.floor(ph/D),u=ph%D,g=mod(j*160+node[e],H);
 const sign=i<14?-1:1,den=i===27?null:V[i]+sign*Math.floor(K[i]*u/D),denContinuous=i===27?null:V[i]+sign*K[i]*u/D;
 const correction=den===null?null:sign*(A[i]+R[i]*u)/den;
 const correctionContinuous=den===null?null:sign*(A[i]+R[i]*u)/denContinuous;
 const fixed=correction===null?null:Math.floor((small+correction)/D),fixedContinuous=correction===null?null:Math.floor((small+correctionContinuous)/D);
 return {e,j,day,small,anomalyDay:i+1,anomalyRemainder:u,node:g,gate:g<=80||g>=859,den,correction,correctionContinuous,shift:fixed,shiftContinuous:fixedContinuous,meanLabel:label(day+10*e),correctedLabel:fixed===null?null:label(day+10*e+fixed),correctedTimeFromMeanDay:correction===null?null:(small+correction)/D};
}
function index(y){const n=5703+y-443,local=n%608,e=Math.floor(n/608)%6;return {n,local,e,first:Math.floor(local*235/19),count:Math.floor((local+1)*235/19)-Math.floor(local*235/19),leapRemainder:local*235%19};}
function get(y,o){let a=index(y);return {year:y,ordinal:o+1,...a,...phase(a.e,a.first+o)}}

const W=P-27*D, B=93408, C=224, F=2309;
function special(u){return (B-C*u)/F}
function linear(u){return (10528-25*u)/260}
function scaled(u){return (10528*(W-u)/W)/260}
const half=Array.from({length:2*W},(_,k)=>k/2);
const cases=[];
for(let y=443;y<=461;y++){let a=index(y);for(let o=0;o<a.count;o++)for(let h of [0,.5]){
 const j=a.first+o+h,raw=j*T,ph=mod(raw+anomaly[a.e],P),small=mod(raw,D);if(ph<27*D)continue;const u=ph-27*D,gate=mod(j*160+node[a.e],H);const vals=[special(u),linear(u),scaled(u)];cases.push({y,ordinal:o+1,phase:h===0?'new':'full',u,small,gate,eligible:gate<=80||gate>=859,corrections:vals,shifts:vals.map(v=>Math.floor((small+v)/D)),label:label(Math.floor(raw/D)+10*a.e),correctedLabel:label(Math.floor((raw+vals[0])/D)+10*a.e)});
}}
const extrema={specialVsNaiveMaxSeconds:Math.max(...half.map(u=>Math.abs(special(u)-linear(u))))*86400/D,specialVsScaledMaxSeconds:Math.max(...half.map(u=>Math.abs(special(u)-scaled(u))))*86400/D,leftJumpSeconds:(special(0)-10528/260)*86400/D,naiveEndSeconds:linear(W)*86400/D};
// External modern arithmetic example, Ochiai et al 2012 pp24–26; no use of the special row.
const a=index(643),j=a.first+4+.5,raw=j*T,ph=mod(raw+anomaly[a.e],P),i=Math.floor(ph/D),u=ph%D,small=mod(raw,D),den=V[i]+K[i]*u/D,denFloor=V[i]+Math.floor(K[i]*u/D),num=A[i]+R[i]*u,gate=mod(j*160+node[a.e],H);
const paper={y:643,month:5,phase:'full',e:a.e,first:a.first,j,anomalyDay:i+1,u,small,gate,num,den,denFloor,correction:num/den,correctionFloor:num/denFloor,correctedSmall:small+num/den,correctedSmallFloor:small+num/denFloor,meanLabel:label(Math.floor(raw/D)+10*a.e),correctedLabel:label(Math.floor((raw+num/den)/D)+10*a.e)};
const checks={shortLength:W===417,baseRecurrence:A[26]+R[26]*D===10528,scaleNumerator:10528*417===B*47,scaleDenominator:260*417+103===F*47,exactSlope:B===C*W,endpoint:special(W)===0,naiveEndpoint:linear(W)===0,positive:half.every(u=>special(u)>0),allHistoricalShortDayShiftsAgree:cases.every(r=>new Set(r.shifts).size===1),allHalfTicksIdentical:half.every(u=>special(u)===scaled(u)),paperInput:paper.first===5330&&paper.anomalyDay===22&&paper.u===737.5&&paper.small===681&&paper.gate===930,paperRoundedCorrection:Math.round(paper.correction*100)===29626,paperRoundedOutput:Math.round(paper.correctedSmall*100)===97726,paperFloorSameRounded:Math.round(paper.correctedSmallFloor*100)===97726};
return {scope:'short-day candidate using transmitted fixed constants; 443–461 all short-day mean conjunctions/oppositions; same ordinary producer; no historical short-day time attestation; rational vs naive/normalized controls; independent published modern ordinary-day example',W,extrema,cases,paper,checks};

})();
console.log(JSON.stringify(result,null,2));
