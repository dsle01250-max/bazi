// IR118. Source: Xu vol1; Sanming tonghui; Xieji bianfang shu vol2.
// Bits 0,1,2 are bottom, middle, top. No fitting to output.
const B='子丑寅卯辰巳午未申酉戌亥',S='甲乙丙丁戊己庚辛壬癸',E='木火土金水';
const mod=(x,n)=>(x%n+n)%n, shift=(e,n)=>E[mod(E.indexOf(e)+n,5)];
const trigrams={乾:7,坤:0,震:1,巽:6,坎:2,离:5,艮:4,兑:3};
const names=Object.fromEntries(Object.entries(trigrams).map(([k,v])=>[v,k]));
const elements={乾:'金',坤:'土',震:'木',巽:'木',坎:'水',离:'火',艮:'土',兑:'金'};
const raw=[
 ['甲','乾',5,'坎','水'],['乙','坤',5,'离','火'],['丙','艮',1,'离','火'],['丁','兑',4,'乾','金'],
 ['庚','震',1,'坤','土'],['辛','巽',4,'坎','水'],['壬','离',2,'乾','火'],['癸','坎',2,'坤','土']
];
const trig=raw.map(([s,t,mask,observedTrig,observedElement])=>{
 const pred=names[trigrams[t]^mask],pure=elements[pred];
 return {s,t,mask,pred,observedTrig,observedElement,pure,contextual:s==='壬'?elements[t]:pure,
 sanmingLiteral:s==='乙'?names[trigrams[t]^2]:pred};
});
const uniform=Array.from({length:8},(_,mask)=>({mask,intermediate:raw.filter(([,t,,obs])=>names[trigrams[t]^mask]===obs).length,element:raw.filter(([,t,,,obs])=>elements[names[trigrams[t]^mask]]===obs).length}));
const map={水:'甲寅辰巽戌子辛申',土:'丑癸坤庚未',火:'午壬丙乙',木:'卯艮巳',金:'乾亥酉丁'};
const groups=[['水土','辰',['戊辰木','庚辰金','壬辰水','甲辰火','丙辰土'],null],['火','戌',['甲戌火','丙戌土','戊戌木','庚戌金','壬戌水'],null],['木','未',['辛未土','癸未木','乙未金','丁未水','己未火'],null],['金','丑',['乙丑金','丁丑水','己丑火','辛丑土','癸丑木'],['丁丑水','己丑火','辛丑土','癸丑木','乙丑金']]];
const gz=q=>S[mod(q,10)]+B[mod(q,12)];
// P376 preserved Shen Kuo element generator; q=0 is 甲子.
const N=q=>'金火木水土'[Math.floor(mod(4*Math.floor(mod(q,30)/2),15)/3)];
const pillar=(year,b)=>{let s=mod(2*mod(year,5)+b,10);return Array.from({length:60},(_,q)=>q).find(q=>q%10===s&&q%12===b)};
const obs=groups.flatMap(([g,b,a,z])=>a.flatMap((v,y)=>[{g,b,y,after:false,observed:v},...(z?[{g,b,y,after:true,observed:z[y]}]:[])]));
const rows=obs.map(r=>{const b=B.indexOf(r.b),q=pillar(r.y+(r.after?1:0),b),q0=pillar(r.y,b);return {...r,pred:gz(q)+N(q),noReset:gz(q0)+N(q0),prohibited:shift(N(q),3)}});
const monthly=Array.from({length:12},(_,i)=>{const b=mod(i+2,12),y=b<=1?1:0,q=pillar(y,b),ne=N(q);
 const hit=groups.filter(([,b])=>shift(ne,2)===N(pillar(0,B.indexOf(b)))).flatMap(([g])=>[...g]).join('');
 const expected=['金','金','木','木','','','水土','水土','金','金','火','火'][i];
 return {month:i+1,pillar:gz(q),element:ne,hit,expected,match:hit===expected};});
const yearTests=[0,8].map(q=>{const affected=(after)=>groups.filter(([g,b])=>shift(N(q),2)===N(pillar(q+(after&&g==='金'?1:0),B.indexOf(b)))).flatMap(([g])=>[...g]).join('');return {year:gz(q),yearElement:N(q),before:affected(false),after:affected(true)}});
const out={scope:'electronic text rule reconstruction; categorical month index not historical solar term instant; no efficacy test',trig,uniform,counts:{intermediate:trig.filter(x=>x.pred===x.observedTrig).length,pure:trig.filter(x=>x.pure===x.observedElement).length,contextual:trig.filter(x=>x.contextual===x.observedElement).length,sanmingLiteral:trig.filter(x=>x.sanmingLiteral===x.observedTrig).length},hongfanCounts:Object.fromEntries(Object.entries(map).map(([k,v])=>[k,v.length])),rows,stageMatches:rows.filter(r=>r.pred===r.observed).length,withoutReset:rows.filter(r=>r.noReset===r.observed).length,monthly,yearTests};
if(out.counts.intermediate!==8||out.counts.pure!==7||out.counts.contextual!==8||out.counts.sanmingLiteral!==7||out.stageMatches!==25||out.withoutReset!==20||!monthly.every(r=>r.match)||yearTests[0].before!=='水土'||yearTests[1].before!==''||yearTests[1].after!=='金')throw Error('regression');
console.log(JSON.stringify(out,null,2));
