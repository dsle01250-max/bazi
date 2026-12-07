// GZ870 standalone; frozen GZ869 2dc8025edee58d61c3208839b7789171b0624abc
import {readFileSync} from 'node:fs';
function experiment(d){
const dn=[1,8,9,17,18,24],n=[4,7,13,16,23,28],dnd=[2,5,10,14,19,25],nd=[3,6,11,12,15,21,22,26,27];
const rows=d.rows.map(r=>{let word=dn.includes(r.id)?"DN":n.includes(r.id)?"N":dnd.includes(r.id)?"DND":nd.includes(r.id)?"ND":"";let nkRole=word==="DN"?"before":word==="ND"?"after":word?"mid":null;return {...r,word,nkRole}});
const normal=rows.filter(r=>r.word),roles=["before","mid","after"];
const confusion=Object.fromEntries(roles.map(a=>[a,Object.fromEntries(roles.map(b=>[b,normal.filter(r=>r.role===a&&r.nkRole===b).length]))]));
const season=[12,15,18].map(day=>{let night=30-day;let elapsed=0;const rs=rows.map(r=>{let start=elapsed,w=r.word?[...r.word].reduce((s,c)=>s+(c==="D"?day:night),0):1;elapsed+=w;return {cn:r.cn,start,w,end:elapsed,idealStart:start-(r.id>20?1:0),phase:start%30}});return {day,night,total:elapsed,rows:rs}});
const literal=d.rows.map(r=>({cn:r.cn,id:r.id,raw:r.id===15?null:r.id===7?30:r.id===18?15:[10,25].includes(r.id)?35:r.ska,summary:r.id===7?30:r.id===18?15:r.ska}));
const literalTotal=literal.reduce((s,r)=>s+(r.raw??0),0),summaryTotal=literal.reduce((s,r)=>s+r.summary,0);
const fixed30=literal.map(r=>({...r,filled:r.raw??30}));
const closure=[1,6].map(b=>({b,ordinary:810,total:810+b,phaseCycle:30/gcd(30,b),halfGridCycle:15/gcd(15,b),externalOffsetAfter28:b*28%30}));function gcd(a,b){while(b)[a,b]=[b,a%b];return a}
const stats={rolesSame:normal.filter(r=>r.role===r.nkRole).length,confusion,rolesNK:Object.fromEntries(roles.map(r=>[r,normal.filter(x=>x.nkRole===r).length])),dayN:[...normal.map(r=>r.word).join("")].filter(c=>c==="D").length,nightN:[...normal.map(r=>r.word).join("")].filter(c=>c==="N").length,literalTotal,summaryTotal,filledTotal:fixed30.reduce((s,r)=>s+r.filled,0),filledVsNK:fixed30.filter((r,i)=>r.filled===rows[i].nk).length,closure,seasonTotals:season.map(s=>s.total)};
const checks={roles9:stats.rolesSame===9,roleCounts:roles.map(r=>stats.rolesNK[r]).join(",")==="6,12,9",balance:stats.dayN===27&&stats.nightN===27,seasonInvariant:season.every(s=>s.total===811),literalMissing:literal.filter(r=>r.raw===null).length===1,known781:literalTotal===781,summary831:summaryTotal===831,filled811:stats.filledTotal===811,notSame:stats.filledVsNK===22,cycle1:closure[0].phaseCycle===30,cycle6:closure[1].phaseCycle===5,grid1:closure[0].halfGridCycle===15,grid6:closure[1].halfGridCycle===5};
if(!Object.values(checks).every(Boolean))throw Error(JSON.stringify(checks));return {scope:"NK 5.6 role inference conditional on Yano reading of corrupt text; not BS named role list; seasonal lengths constant per hypothetical cycle; literal T1301 missing one entry, filled30 is conditional not restoration; insertion on closed 810 base, not SKA 825 base.",rows,season,literal,fixed30,stats,checks}
}
console.log(JSON.stringify(experiment(JSON.parse(readFileSync(new URL('../原始证据/GZ869_印汉三临合与须臾宿宽分层反证实际输出_chatgpt.json',import.meta.url),'utf8'))),null,2));
