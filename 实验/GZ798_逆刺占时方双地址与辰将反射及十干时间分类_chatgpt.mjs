import fs from "node:fs";
function experiment(hours){
 const checks=[],check=(n,b)=>{if(!b)throw Error(n);checks.push(n)},mod=(n,m)=>(n%m+m)%m;
 const branches=[..."子丑寅卯辰巳午未申酉戌亥"],standard=[..."坎艮艮震巽巽离坤坤兑乾乾"];
 const a=[..."巽艮艮震巽巽离坤坤兑乾坎"].map((q,b)=>({b,q}));
 const b=[[8,"离"],[7,"坤"],[5,"兑"],[11,"乾"],[1,"坎"],[3,"艮"],[6,"震"],[0,"巽"]].map(([b,q])=>({b,q}));
 const c=[[[2],"艮"],[[3],"震"],[[4,5],"巽"],[[5,6],"离"],[[7],"坤"],[[8,9],"兑"],[[10,11],"乾"],[[0,1],"坎"]].flatMap(([bs,q])=>bs.map(b=>({b,q})));
 const directions=[{id:"geometric",pairs:standard.map((q,b)=>({b,q}))},{id:"daily_time",pairs:a},{id:"eight_trigrams",pairs:b},{id:"wine",pairs:c}].map(({id,pairs})=>{
  let matched=pairs.filter(r=>r.q===standard[r.b]).length, n=new Set(pairs.map(r=>r.b)).size;
  let expanded=Array.from({length:60},(_,i)=>pairs.filter(r=>r.b===i%12).map(r=>({i,g:i%10,q:r.q}))).flat(), counts={};for(const e of expanded){let key=e.g+"|"+e.q;(counts[key]??=[]).push(e.i)}
  return {id,pairs,matched,n,expanded:expanded.length,keys:Object.keys(counts).length,collisions:Object.entries(counts).filter(([k,v])=>new Set(v).size>1)};
 });
 check("separate tables 12/8/13 observations",a.length===12&&b.length===8&&c.length===13);
 check("fixed eight direction projection not universal",directions.map(r=>r.matched).join()==="12,10,2,10");
 check("same time different direction across chapters",b.filter(r=>a[r.b].q===r.q).length===2);
 check("wine table one multiple direction time",c.filter(r=>r.b===5).length===2&&new Set(c.map(r=>r.b)).size===12);
 check("geometric direction plus stem reversible; variant five collisions",directions[0].keys===60&&directions[1].keys===55&&directions[1].collisions.length===5);
 check("wine table has 65 expanded keys no collisions",directions[3].expanded===65&&directions[3].keys===65&&directions[3].collisions.length===0);
 const forward=["天后","天乙","腾蛇","朱雀","六合","勾陈","青龙","天空","白虎","太常","玄武","太阴"];
 const observed=forward.map((v,i)=>i===9?["白虎","太常"]:[v]);
 const reverse=["太阴","玄武","太常","白虎","天空","青龙","勾陈","六合","朱雀","腾蛇","天乙","天后"];
 check("eleven unambiguous positions reverse; ambiguous is compatible",reverse.every((v,i)=>observed[11-i].includes(v))&&observed.filter(x=>x.length===1).length===11);
 const opp=Array.from({length:6},(_,i)=>[forward[i],forward[i+6]]);
 const oppB=Array.from({length:6},(_,i)=>[reverse[i],reverse[i+6]]);
 const norm=arr=>arr.map(x=>x.slice().sort().join("/")).sort().join("|");
 check("six opposing pairs invariant under reversal",norm(opp)===norm(oppB));
 const months=Array.from({length:12},(_,i)=>{let month=i+1,j=mod(10-i,12),build=mod(i+2,12);return {month,j,build,monthGeneral:branches[j],monthBuild:branches[build]}});
 check("month general versus month build reflection",months.every(r=>r.j===mod(-r.build,12)));
 check("reflection not fixed translation",new Set(months.map(r=>mod(r.j-r.build,12))).size===6);
 const hist=["cg","tg"].map(k=>Array.from({length:10},(_,i)=>hours.filter(x=>x[k]===i).length)),same=hours.filter(x=>x.cg===x.tg).length;
 check("different frozen hour generators same ten-class counts",hours.length===720&&same===144&&hist.every(a=>a.every(n=>n===72)));
 const taibai=Array.from({length:3},(_,i)=>({branch:branches[i],sourceStem:i,han:[...new Set(hours.filter(r=>r.g===0&&r.z===i).map(r=>r.cg))],tib:[...new Set(hours.filter(r=>r.g===0&&r.z===i).map(r=>r.tg))]}));
 check("Taibai received example three hours conditional on Jia day",taibai.every(r=>r.han.length===1&&r.han[0]===r.sourceStem)&&taibai.filter(r=>r.tib[0]===r.sourceStem).length===1);
 return {scope:"Modern compilation not original manuscripts. Direction pairs compared without conflating separate chapters; geometric reference explicitly the quoted cardinal/diagonal branch grouping. General sequence normalization flagged ambiguous You entry; no independent proof of original reading. Month index labels nominal; no lunar/solar boundary inference. Taibai Jia-day conditional, received Jia-Si typo retained. Historical techniques, no divination accuracy claims.",checks,directions,commonAB:b.filter(r=>a[r.b].q===r.q),generals:{observed,forwardNormalized:forward,reverse,opp,oppB},months,hourClasses:{hist,same,total:hours.length,taibai}};
}
const hours=JSON.parse(fs.readFileSync(process.argv[2]||"原始证据/GZ790_六子三钥匙中间计数互逆与藏汉月日时生成反证实际输出_chatgpt.json","utf8")).hours;
console.log(JSON.stringify(experiment(hours),null,2));
