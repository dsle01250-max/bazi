// IR111: frozen electronic-text transcriptions; no historical day-time inference.
const B='寅卯辰巳午未申酉戌亥子丑';
const stem='甲乙丙丁戊己庚辛壬癸';
const staticRaw=['甲丙戊','乙','乙癸戊','丙戊庚','丁巳','乙丁巳','庚壬','辛','辛丁戊','壬甲','癸','巳癸辛'];
const staticSet=staticRaw.map(s=>s.replaceAll('巳','己')); // conditional transcription normalization, not emendation
const first=[['艮5','丙5','甲20'],['甲7','乙23'],['乙7','壬5','戊18'],['戊7','庚5','丙18'],['丙7','丁23'],['丁7','甲5','己18'],['坤5','壬5','庚20'],['庚7','辛23'],['辛7','丙5','戊18'],['戊5','甲5','壬20'],['壬7','癸23'],['癸7','庚5','己18']];
const yujing=[['己7','丙5','甲18'],['乙18','甲9','癸3'],['戊18','乙9','癸3'],['丙18','戊7','庚5'],['丁18','丙9','乙3'],['己18','乙5','丁7'],['庚17','己7','戊3','壬3'],['辛20','庚7','丁5'],['戊18','辛7','丁5'],['壬18','甲5','戊7'],['癸18','壬5','辛3'],['己18','癸7','辛5']];
const E={甲:'木',乙:'木',丙:'火',丁:'火',戊:'土',己:'土',艮:'土',坤:'土',庚:'金',辛:'金',壬:'水',癸:'水'};
function pairs(a){return a.map(x=>[x[0],Number(x.slice(1))]);}
function unique(a){return [...new Set(a)].sort().join('')}
function compare(a){return a.map((v,i)=>{
 const p=pairs(v),s=staticSet[i], elements=unique([...s].map(k=>E[k])),pElements=unique(p.map(([k])=>E[k]));
 return {branch:B[i],staticRaw:staticRaw[i],staticConditional:s,roles:v,days:p.reduce((t,[,n])=>t+n,0),rawRoleSet:unique(p.map(([k])=>k)),rawExact:unique(p.map(([k])=>k))===unique(s),elementExact:elements===pElements,elementOutside:p.filter(([k])=>!elements.includes(E[k])).reduce((t,[,n])=>t+n,0),elementMissing:[...elements].filter(k=>!pElements.includes(k)).join(''),stemOutside:p.filter(([k])=>!s.includes(k)).reduce((t,[,n])=>t+n,0)}
})}
const a=compare(first),b=compare(yujing);
function sum(r){return {totalDays:r.reduce((t,x)=>t+x.days,0),exactRawRoles:r.filter(x=>x.rawExact).length,exactElements:r.filter(x=>x.elementExact).length,outsideElementDays:r.reduce((t,x)=>t+x.elementOutside,0),outsideRoleDays:r.reduce((t,x)=>t+x.stemOutside,0),non30:r.filter(x=>x.days!==30).map(x=>[x.branch,x.days])}}
function at(r,d){let t=0;for(const [k,n] of pairs(r)){if(d>=t&&d<t+n)return k;t+=n;}return null;}
const candidates={first: first[0], yujing:yujing[0], ditian:['戊7','丙7','甲16'], host:['甲36']};
const probes=[{id:'甲戌丙寅戊辰庚申',observed:'戊',offsets:[5,5.5,6,6.5],scope:'sixth day / after six days sensitivity'}, {id:'甲戌丙寅戊寅丙辰',observed:'甲',offsets:[15,16,17,20,29],scope:'after fifteenth day; not exact offset'}];
const examples=probes.map(p=>({...p,models:Object.fromEntries(Object.entries(candidates).map(([name,v])=>{const predictions=p.offsets.map(d=>at(v,d));return [name,{predictions,exactAll:predictions.every(k=>k===p.observed),elementAll:predictions.every(k=>E[k]===E[p.observed]),scope:name==='host'?'main seasonal role, not guest selector':'monthly selector'}]}))}));
const out={scope:'electronic text only; day offsets not independently dated; no corrected yujing normalization',staticNormalization:'巳→己 in three contexts only, conditional',first:{rows:a,summary:sum(a)},yujing:{rows:b,summary:sum(b),declaredStemTotal:8*35+2*50,declaredYear:360},examples};
if(out.first.summary.totalDays!==360||out.yujing.summary.totalDays!==358||out.yujing.declaredStemTotal!==380)throw Error('unexpected sums');
console.log(JSON.stringify(out,null,2));
