import fs from 'node:fs';
// Usage: node <script> <GZ924 output> <GZ925 output> <GZ910 output>
function run(old,home,ring){
 const B="子丑寅卯辰巳午未申酉戌亥",E="木火土金水",core="水土木木土火火土金金土水",mod=(x,n)=>(x%n+n)%n;
 const R=(a,b)=>mod(E.indexOf(b)-E.indexOf(a),5),name=["同","生","克","受克","受生"],rel=(a,b)=>name[R(a,b)];
 const canon=(host,enemy,med)=>[R(host,enemy),R(host,med),R(med,enemy),R(med,host)];
 const saved=old.protect.map(x=>({p:x.p,subject:x.subject,enemy:x.enemy,mediator:x.m,kind:x.kind,signature:canon(x.subject,x.enemy,x.m)}));
 const rescue={subject:"金",enemy:"火",mediator:"水",signature:canon("金","火","水")};
 const alternatives=[...E].map(m=>({m,controlsFire:R(m,"火")===2,nourishesGold:R(m,"金")===1,signature:canon("金","火",m)}));
 const translations=[...E].map(e=>({subject:e,enemy:E[mod(E.indexOf(e)+3,5)],mediator:E[mod(E.indexOf(e)+1,5)]})).map(x=>({...x,signature:canon(x.subject,x.enemy,x.mediator)}));
 const eligible=[],counts={};let all=0,threat=0,threatRescued=0;
 for(let r=0;r<12;r++)for(let u=0;u<12;u++)for(let y=0;y<12;y++){all++;let g=mod(u-r,12),ys=mod(y+r,12);if(core[u]==="金"&&core[g]==="火"){threat++;if(core[ys]==="水"){threatRescued++;counts[r]=(counts[r]||0)+1;eligible.push({r,initialSky:B[u],initialGround:B[g],yearGround:B[y],yearSky:B[ys]});}}}
 const allTr=[];for(let r=0;r<12;r++)for(let u=0;u<12;u++){const a=[u,mod(u+r,12),mod(u+2*r,12)],es=a.map(i=>core[i]),edges=[R(es[0],es[1]),R(es[1],es[2])],endControls=R(es[2],es[0])===2;allTr.push({r,branches:a.map(i=>B[i]),es,edges:edges.map(i=>name[i]),bothGenerate:edges.every(i=>i===1),endControls});}
 const f=["螣蛇","朱雀","六合","勾陈","青龙"],back=["天后","太阴","玄武","太常","白虎"],en=new Map(home.rows.map(x=>[x.g,x.stem])),opp={火:"水",水:"火",木:"金",金:"木",土:"土"};
 const mirrored=(b)=>f.map((g,i)=>({front:g,back:b[i],frontE:en.get(g),backE:en.get(b[i]),matched:opp[en.get(g)]===en.get(b[i])}));
 const prior=mirrored(back),swapped=mirrored([back[0],back[2],back[1],back[3],back[4]]);
 const stateNames=["旺","相","死","囚","休"],states=home.rows.flatMap(x=>stateNames.map(s=>({general:x.g,state:s})));
 const norm=g=>g.replaceAll("陰","阴").replaceAll("龍","龙").replaceAll("陳","陈").replaceAll("螣","腾").replaceAll("騰","腾");
 const normalizedElements=new Map(home.rows.map(x=>[norm(x.g),x.stem]));
 const obs=ring.rows.flatMap(x=>x.observed.map(([u,g,kin])=>{let sky=B.indexOf(u),ground=mod(sky-x.r,12),generalE=normalizedElements.get(norm(g)),monthE=core[mod(x.month+1,12)];return {id:x.id,g,u,ground:B[ground],kin,generalE,skyE:core[sky],groundE:core[ground],monthE,skyRel:rel(core[sky],generalE),groundRel:rel(core[ground],generalE),monthRel:rel(monthE,generalE)};}));
 const t={all:allTr.length,bothGenerate:allTr.filter(x=>x.bothGenerate).length,endControls:allTr.filter(x=>x.endControls).length,intersection:allTr.filter(x=>x.bothGenerate&&x.endControls).length};
 let assertions=[];const check=(k,v)=>{if(!v)throw Error(k);assertions.push(k);};
 check("fiveMatchingTriangles",saved.filter(x=>x.signature.join()===rescue.signature.join()).length===5);
 check("twoNourishDistinct",saved.filter(x=>x.kind==="养身").every(x=>x.signature.join()!==rescue.signature.join()));
 check("cyclicSignature",translations.every(x=>x.signature.join()===rescue.signature.join()));
 check("uniqueCounter",alternatives.filter(x=>x.controlsFire).map(x=>x.m).join("")==="水");
 check("distinctSupport",alternatives.filter(x=>x.nourishesGold).map(x=>x.m).join("")==="土");
 check("formalSpace",all===1728);check("threat48",threat===48);check("rescue8",threatRescued===8);
 check("rescueNoAddressCollision",eligible.every(x=>x.yearGround!==x.initialGround));
 check("transmission144",t.all===144);check("twoGenerationNoEndControl",t.intersection===0);check("endControlReachable",t.endControls>0);
 check("mirror3",prior.filter(x=>x.matched).length===3);check("swapMirror5",swapped.every(x=>x.matched));check("state60",states.length===60);
 check("oldObservations",obs.length===9);check("frameDifference",obs.some(x=>x.skyRel!==x.groundRel));check("allGeneralNamesResolved",obs.every(x=>typeof x.generalE==="string"&&E.includes(x.generalE)));
 const referenceDiagnostic={skyGroundDifferent:obs.filter(x=>x.skyRel!==x.groundRel).length,skyMonthDifferent:obs.filter(x=>x.skyRel!==x.monthRel).length,groundMonthDifferent:obs.filter(x=>x.groundRel!==x.monthRel).length};
 return {scope:"Formal ordinary translation P(b)=b+r; initial use and year address unconstrained. Not full four lessons, initial selection, calendar, year-age, or empirical outcomes. Element triangles compare directed signatures only. Mirror is Shen Kuo edition note candidate, not historical reform.",saved,rescue,alternatives,translations,space:{all,threat,threatRescued,counts,eligible},transmissions:t,allTr,mirror:{prior,swapped},stateAddressCount:states.length,obs,assertions,referenceDiagnostic};
}
console.log(JSON.stringify(run(...process.argv.slice(2).map(p=>JSON.parse(fs.readFileSync(p,'utf8')))),null,2));
