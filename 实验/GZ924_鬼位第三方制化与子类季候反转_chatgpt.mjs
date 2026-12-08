import fs from 'node:fs';
// Usage: node <script> <GZ614 output> <GZ923 output>
function run(n,old){
 const E="木火土金水",G="甲乙丙丁戊己庚辛壬癸",B="子丑寅卯辰巳午未申酉戌亥",core="水土木木土火火土金金土水",A={木:11,火:2,土:8,金:5,水:8},L=["生","沐浴","冠带","临官","旺","衰","病","死","墓","绝","胎","养"],mod=(x,n)=>(x%n+n)%n;
 const hidden=["水","土水金","木火土","木","土木水","火土金","火土","土火木","金水土","金","土金火","水木"];
 const N=new Map(n.sex.map(x=>[x.pillar,x.element])),stem=p=>E[Math.floor(G.indexOf(p[0])/2)],branch=p=>core[B.indexOf(p[1])],phase=(e,b)=>L[mod(B.indexOf(b)-A[e],12)],rel=(a,b)=>["同","生","克","被克","被生"][mod(E.indexOf(b)-E.indexOf(a),5)];
 const protect=[["辛丑","木","金","制鬼","金库"],["戊戌","金","火","制鬼","戌中火"],["丁巳","木","金","制鬼","巳金生"],["甲寅","土","木","制鬼","干支二木"],["乙卯","土","木","制鬼","干支二木"],["庚午","木","火","养身","午旺火"],["丁巳","木","火","养身","二火养土"]].map(([p,enemy,m,kind,source])=>({p,subject:N.get(p),enemy,m,kind,source,enemyToHost:rel(enemy,N.get(p)),mediatorToEnemy:rel(m,enemy),mediatorToHost:rel(m,N.get(p)),hostOwn:phase(N.get(p),p[1]),enemyAtHost:phase(enemy,p[1]),mediatorAtHost:phase(m,p[1]),stem:stem(p)===m,branch:branch(p)===m,hidden: hidden[B.indexOf(p[1])].includes(m),birthOrStore:["生","旺","墓"].includes(phase(m,p[1]))}));
 const predictors=Object.fromEntries(["stem","branch","hidden","birthOrStore"].map(k=>[k,protect.filter(x=>x[k]).length]));predictors.stemOrBranch=protect.filter(x=>x.stem||x.branch).length;
 const exceptions=[{p:"癸酉",q:"丁酉",generic:"火死于酉",specific:"就位克"},{p:"甲戌",q:"壬戌",generic:"不嫌众水",specific:"墓中受克"},{p:"丙子",q:"庚子",generic:"不忌众土",specific:"旺中逢鬼"}].map(x=>({...x,host:N.get(x.p),guest:N.get(x.q),sameBranch:x.p[1]===x.q[1],relation:rel(N.get(x.q),N.get(x.p)),enemyAtHost:phase(N.get(x.q),x.p[1])}));
 const seasons=[...B].map(b=>{let j=mod(B.indexOf(b)-2,12),season=["春","夏","秋","冬"][Math.floor(j/3)],sourceA=["秋","冬"].includes(season)?"+":"-",sourceB=["春","冬"].includes(season)?"+":"-";return {b,season,firePhase:phase("火",b),woodPhase:phase("木",b),strongFireGeneral:sourceA,yiSiWuXingYaoLun:sourceB,wuWuYanDongSou:sourceA}});
 const waterFire=[["戊子","丙午"],["丙午","戊子"],["戊子","丁未"]].map(([p,q])=>({p,q,hostN:N.get(p),guestN:N.get(q),hostB:branch(p),guestB:branch(q),relation:rel(N.get(q),N.get(p)),branchClash:mod(B.indexOf(q[1])-B.indexOf(p[1]),12)===6,hostOwn:phase(N.get(p),p[1]),guestAtHost:phase(N.get(q),p[1])}));
 const horse=b=>B[mod(2+3*mod(B.indexOf(b),4),12)];
 const pomegranate={p:"庚申",e:N.get("庚申"),at:"午",ordinary:phase("木","午"),subtype:"旺",own:phase("木","申"),peer:"戊午",relation:rel(N.get("庚申"),N.get("戊午")),horseWuWu:horse("午"),horseGengShen:horse("申")};
 // Horse lookup uses groups 申子辰->寅, 巳酉丑->亥, 寅午戌->申, 亥卯未->巳.
 pomegranate.horseWuWu=["寅","亥","申","巳"][B.indexOf("午")%4];pomegranate.horseGengShen=["寅","亥","申","巳"][B.indexOf("申")%4];
 const assertions=[];const check=(k,v)=>{if(!v)throw Error(k);assertions.push(k)};
 check("allGhostControlHost",protect.every(x=>x.enemyToHost==="克"));
 check("fiveCounterControl",protect.filter(x=>x.kind==="制鬼").every(x=>x.mediatorToEnemy==="克"));
 check("twoNourish",protect.filter(x=>x.kind==="养身").every(x=>x.mediatorToHost==="生"));
 check("hiddenAll",predictors.hidden===7);check("visibleNotAll",predictors.stemOrBranch===5);check("stateNotAll",predictors.birthOrStore===5);
 check("twoMediatorsSameHost",protect.filter(x=>x.p==="丁巳").length===2);
 check("sameBranch3",exceptions.every(x=>x.sameBranch&&x.relation==="克"));check("deadEnemyException",exceptions[0].enemyAtHost==="死");
 check("seasonalDifferences",seasons.filter(x=>x.strongFireGeneral!==x.yiSiWuXingYaoLun).length===6);
 check("waterFireCarrierReverse",waterFire.slice(0,2).every(x=>x.hostN===x.guestB&&x.guestN===x.hostB&&x.branchClash));
 check("pomegranateOverride",pomegranate.ordinary==="死"&&pomegranate.subtype==="旺"&&pomegranate.own==="绝");
 check("horseDirection",pomegranate.horseWuWu==="申"&&pomegranate.horseGengShen==="寅");check("oldReuse",old.ghost.length===5);
 return {scope:"Source-specific directed relation candidates; hidden membership is a modern table compatibility check, no historical derivation or efficacy. Seasonal signs are textual descriptions, not predictions. Named exceptions not an exhaustive rule.",protect,predictors,exceptions,seasons,waterFire,pomegranate,assertions};
}
console.log(JSON.stringify(run(...process.argv.slice(2).map(p=>JSON.parse(fs.readFileSync(p,'utf8')))),null,2));
