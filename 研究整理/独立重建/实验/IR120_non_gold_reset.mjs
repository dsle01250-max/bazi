// IR120: user-checked p.34 transcription; reuse IR118/119 frozen generators.
const B='子丑寅卯辰巳午未申酉戌亥',S='甲乙丙丁戊己庚辛壬癸',E='木火土金水';
const mod=(x,n)=>(x%n+n)%n;
const gz=q=>S[mod(q,10)]+B[mod(q,12)];
const q=x=>Array.from({length:60},(_,i)=>i).find(i=>gz(i)===x);
const N=q=>'金火木水土'[Math.floor(mod(4*Math.floor(mod(q,30)/2),15)/3)];
const pillar=(year,b)=>Array.from({length:60},(_,i)=>i).find(i=>i%12===b&&i%10===mod(2*mod(year,5)+b,10));
const mountains={水:'甲寅辰巽戌子辛申',土:'丑癸坤庚未',火:'午壬丙乙',木:'卯艮巳',金:'乾亥酉丁'};
const tomb={水:'辰',土:'辰',火:'戌',木:'未',金:'丑'};
const type=m=>Object.keys(mountains).find(e=>mountains[e].includes(m));
const modes=['none','gold','all'];
const cases=[
 {id:'IR119-before',mountain:'乾',year:'癸亥',after:false,observed:'木',scope:'earlier recorded teaching example, not independently reverified in IR120'},
 {id:'IR119-after',mountain:'乾',year:'癸亥',after:true,observed:'金',scope:'earlier recorded teaching example, not independently reverified in IR120'},
 {id:'IR120-白玉源地',mountain:'未',year:'丙午',after:true,observed:'水',scope:'user transcription; after winter solstice conditional on 丑 month being solar-term month'}
];
function predict(c,mode,override){
 const e=override||type(c.mountain),b=tomb[e],reset=c.after&&(mode==='all'||(mode==='gold'&&e==='金'));
 const i=pillar(q(c.year)+Number(reset),B.indexOf(b));
 return {type:e,tomb:b,reset,pillar:gz(i),element:N(i),match:N(i)===c.observed};
}
const rows=cases.map(c=>({...c,predictions:Object.fromEntries(modes.map(m=>[m,predict(c,m)]))}));
const score=Object.fromEntries(modes.map(m=>[m,rows.filter(r=>r.predictions[m].match).length]));
const four=['丙午','辛丑','丁酉','壬寅'];
const ne=four.map(x=>N(q(x))),y=q(four[0]);
const oldMonth=gz(pillar(y,1)),nextMonth=gz(pillar(y+1,1)),hour=gz(pillar(q(four[2]),2));
function relation(actor,target){return ['比和','生出','克出','克入','生入'][mod(E.indexOf(actor)-E.indexOf(target),5)]}
// Explicit direction: relative to tomb, actor is +1 (tomb generates actor), +2 (tomb controls actor),
// +3 (actor controls tomb), +4 (actor generates tomb).
const c=cases[2],relations=Object.fromEntries(modes.map(m=>[m,ne.map((e,i)=>({role:['年','月','日','时'][i],pillar:four[i],element:e,relation:relation(e,predict(c,m).element)}))]));
const falseAddress=Object.fromEntries(modes.map(m=>[m,predict(c,m,'木')]));
const result={scope:'conditional text reconstruction, user transcription, no independently identified historical date or efficacy',rows,score,four:four.map((x,i)=>({pillar:x,element:ne[i]})),monthClock:{old:oldMonth,next:nextMonth,observed:four[1],hour,observedHour:four[3]},relations,falseAddress};
if(type('未')!=='土'||rows[2].predictions.none.pillar!=='壬辰'||rows[2].predictions.all.pillar!=='甲辰'||score.none!==2||score.gold!==3||score.all!==2||nextMonth!=='辛丑'||hour!=='壬寅'||falseAddress.all.element!=='水')throw Error('regression');
console.log(JSON.stringify(result,null,2));
