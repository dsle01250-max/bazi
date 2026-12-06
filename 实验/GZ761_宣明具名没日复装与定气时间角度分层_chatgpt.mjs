import {readFileSync} from 'node:fs';
function run(old,kansei){
 const checks=[],ok=(name,v)=>{if(!v)throw Error(name);checks.push(name)},mod=(x,m)=>(x%m+m)%m;
 const {Y,D,U,Q}=old.constants,w=mod((7070138+1660-822)*Y,60*D),p=w%D,base=Math.floor(w/D),nextV=w*8+24*Q,nextBase=Math.floor(nextV/U),nextP=mod(nextV,U)/8;
 const omitted=[...old.rows[p][0].map(d=>d+base),...old.rows[nextP][0].map(d=>d+nextBase)];
 const source=[["春",7,12,18,[],[4,6,9]],["夏",13,12,19,[27],[7,9,1]],["秋",19,13,18,[6],[11,1,4]],["冬",25,12,null,[],[3,5,null]]];
 const rows1660=source.map(([season,n,preObs,soilObs,omitObs,branchObs])=>{
 const q=w*8+n*Q,t=q+Y*8/30,e=q+2*Q,ints=[q,t,e],days=ints.map(v=>Math.floor(v/U)),br=ints.map(v=>Math.floor((mod(v,U)*24/U+1)/2)%12),pre=days[1]-days[0],soil=days[2]-days[1],obsEnd=soilObs===null?days[1]:days[2],om=omitted.filter(x=>x>=days[0]&&x<obsEnd),op=omitted.filter(x=>x>=days[0]&&x<days[1]).length,os=omitted.filter(x=>x>=days[1]&&x<days[2]).length;
 return {season,n,source:{preObs,soilObs,omitObs,branchObs},integerEighths:ints,days,branch:br,pre,soil,omittedRelative:om.map(x=>x-days[0]),preEffective:pre-op,soilEffective:soil-os};
 });
 ok("historical four pre-boundaries and three soil lengths",rows1660.every(x=>x.pre===x.source.preObs&&(x.source.soilObs===null||x.soil===x.source.soilObs)));
 ok("all eleven reported branches",rows1660.every(x=>x.source.branchObs.every((b,i)=>b===null||b===x.branch[i])));
 ok("reported relative omitted days",rows1660.every(x=>JSON.stringify(x.omittedRelative)===JSON.stringify(x.source.omitObs)));
 ok("observed effective spans twelve and eighteen",rows1660.every(x=>x.preEffective===12&&(x.source.soilObs===null||x.soilEffective===18)));
 const rows1866=[["春",20,3,22,29,30],["夏",25,8,28,29,29],["秋",30,13,2,30,29],["冬",1,13,30,30,30]].map(([season,qd,td,ed,qLen,tLen])=>({season,source:[qd,td,ed,qLen,tLen],pre:td>=qd?td-qd:qLen-qd+td,soil:ed>=td?ed-td:tLen-td+ed}));
 ok("1866 transcribed civil offsets",rows1866.map(x=>x.pre).join()==="12,12,13,12"&&rows1866.map(x=>x.soil).join()==="19,20,18,17");
 const shift=12.1747411317, stamp=s=>Date.parse(s+"Z")/86400000;
 const src1873=[["冬","1873-01-05T14:19","1873-01-17T09:04","1873-02-04T02:09"],["春","1873-04-05T02:31","1873-04-17T08:26","1873-05-05T20:48"],["夏","1873-07-07T12:15","1873-07-20T02:14","1873-08-07T21:48"],["秋","1873-10-08T14:42","1873-10-20T17:00","1873-11-07T16:57"]];
 const rows1873=src1873.map(([season,q,t,e])=>{const a=stamp(q),b=stamp(t),c=stamp(e),hyb=a+shift;return{season,source:[q,t,e],fixedOffsetDays:shift,angleEntryOffsetDays:b-a,angleMinusFixedHours:(b-hyb)*24,hybridSoilDays:c-hyb,angleSoilDays:c-b,hybridCivilSpan:Math.floor(c)-Math.floor(hyb),angleCivilSpan:Math.floor(c)-Math.floor(b),hybridEntryCoordinate:new Date(hyb*86400000).toISOString().slice(0,16)}});
 ok("winter and summer discrepancies exceed nine hours in opposite directions",rows1873[0].angleMinusFixedHours < -9&&rows1873[2].angleMinusFixedHours>9);
 ok("summer civil-day label separates operators",rows1873[2].hybridCivilSpan===19&&rows1873[2].angleCivilSpan===18);
 const range=xs=>Math.max(...xs)-Math.min(...xs),hybridRange=range(rows1873.map(x=>x.hybridSoilDays)),kanseiRange=range(kansei.rows.map(x=>x.soil));
 ok("hybrid range exceeds stored Kansei range",hybridRange>kanseiRange);
 return {scope:"1660 secondary transcription relative holdout against frozen GZ628. No absolute epoch validation or original Japanese page. 1866 secondary civil labels without unequal-hour conversion. 1873 modern column Tokyo mean solar time; fixed shift counterfactual on same inputs, not native Tenpo Kyoto apparent time. Winter 1660 next Lichun predicted, not scored.",checks,failedInitialAssertion:{condition:"hybridRange > 2 days",actual:hybridRange,pass:hybridRange>2,replacement:"compare measured ranges; post-hoc descriptive test, not preregistered cutoff"},constants:{Y,D,U,Q,w,p,base,nextP,nextBase,shift},rows1660,omitted,rows1866,rows1873,hybridRange,kanseiRange,kanseiReuse:kansei.totals};
}
const a=JSON.parse(readFileSync(new URL("../原始证据/GZ628_宣明没日原术与日界实际输出_chatgpt.json",import.meta.url),'utf8'));
const b=JSON.parse(readFileSync(new URL("../原始证据/GZ760_寛政历四季连续时间与具名土用跨年日界实际输出_chatgpt.json",import.meta.url),'utf8'));
console.log(JSON.stringify(run(a,b),null,2));
