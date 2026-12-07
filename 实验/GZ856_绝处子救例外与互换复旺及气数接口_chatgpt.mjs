// GZ856 V8 actual function, replay Node from root
import fs from 'node:fs';
function experiment(nayin,stage,color,old){
 const E="木火土金水",mod=(x,n)=>(x%n+n)%n,S=nayin.sex,get=(e,b)=>stage.rows.find(x=>x.element===e&&x.branch===b).k;
 const examples=[["火","丁亥",true],["土","辛巳",true],["金","甲寅",true],["水","己巳",true],["木","丙申",false]].map(([e,p,rescue])=>{const q=S.find(x=>x.pillar===p),k=get(e,p[1]),childK=get(q.element,p[1]);return {e,p,rescue,child:q.element,k,childK,d:mod(E.indexOf(q.element)-E.indexOf(e),5)}});
 const fits={all:examples.filter(x=>x.rescue).length,exceptWood:examples.filter(x=>x.rescue===(x.e!=="木")).length,childStageCollision:examples.filter(x=>x.childK===9).map(x=>({e:x.e,rescue:x.rescue}))};
 const pairs=[];for(let i=0;i<60;i++)for(let j=i+1;j<60;j++){const a=S[i],b=S[j],ka=get(a.element,a.pillar[1]),kb=get(b.element,b.pillar[1]),la=get(a.element,b.pillar[1]),lb=get(b.element,a.pillar[1]);if(la===7&&lb===7&&ka!==7&&kb!==7)pairs.push({a:a.pillar,b:b.pillar,e:a.element,f:b.element,before:[ka,kb],after:[la,lb]})}
 const native=pairs.find(x=>x.a==="癸卯"&&x.b==="辛酉");
 const orig=stage.rows.filter(x=>[3,7].includes(x.k)&&S.some(p=>p.element===x.element&&p.pillar[1]===x.branch)).length;
 const hour= S.filter(p=>[3,7].includes(get(p.element,p.pillar[1]))).map(p=>({p:p.pillar,k:get(p.element,p.pillar[1])}));
 const nums=[1,2,3,4,5].map(n=>({n,decline:n*2/3,deadDirect:n/2,deadAfterDecline:n/3,difference:n/6}));
 const checks={oldReuse:color.checks.reuse&&stage.checks.table60&&old.rows.length===55,child:examples.every(x=>x.k===0&&x.d===1),exception:fits.all===4&&fits.exceptWood===5,collision:fits.childStageCollision.length===3&&new Set(fits.childStageCollision.map(x=>x.rescue)).size===2,mutual:pairs.length===9&&native.before.join(",")==="1,1",hour:hour.length===10&&orig===10,weights:nums.every(x=>Math.abs(x.deadDirect-x.deadAfterDecline-x.difference)<1e-9),noColorResolution:color.role[7].length===2};
 if(!Object.values(checks).every(Boolean))throw Error(JSON.stringify({checks,examples,fits,pairs,hour,orig,oldLen:old.rows.length}));
 return {scope:"Textual symbolic cases; 9 reciprocal address-swap candidates are conditional algebraic candidates, not historical charts or automatic eligibility. Child-rescue exception is fitted to five explicit examples, not predictive validation. Numeric factors in two texts not merged.",examples,fits,pairs,native,hour,nums,checks};
}
const read=p=>JSON.parse(fs.readFileSync(p,'utf8'));
console.log(JSON.stringify(experiment(read('原始证据/GZ614_五方配筹与纳音实际输出_chatgpt.json'),read('原始证据/GZ854_藏汉十二生死所同锚与土体用及载体门控实际输出_chatgpt.json'),read('原始证据/GZ855_生衰色数双输出与水火土同宫门控实际输出_chatgpt.json'),read('原始证据/GZ636_五行精纪正反五行状态实际输出_chatgpt.json')),null,2));
