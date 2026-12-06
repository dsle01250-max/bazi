import {readFileSync} from 'node:fs';
function run(c,m,old,l){
 const checks=[],ok=(s,v)=>{if(!v)throw Error(s);checks.push(s)},mod=(x,n)=>(x%n+n)%n,bs=[..."子丑寅卯辰巳午未申酉戌亥"],gua=[..."坎艮震巽離坤兌乾"],winds=["廣莫","條","明庶","淸明","景","涼","閶闔","不周"],phase=[..."水土木木火土金金"],lines=[2,4,1,6,5,0,3,7],branchG=[0,1,1,2,3,3,4,5,5,6,7,7],names=["寒門","蒼門","開明門","陽門","暑門","白門","閶闔門","幽都門"];
 const rows=gua.map((g,i)=>({g,i,term:old.oct[i].term,wind:winds[i],door:names[i],phase:phase[i],branches:bs.filter((_,j)=>branchG[j]===i),mask:lines[i],yang:[0,1,2].filter(k=>(lines[i]>>k)&1).length,days:45,lo:i*45,hi:(i+1)*45,branchDays:30*branchG.filter(j=>j===i).length}));
 ok("eight terms agree with frozen GZ769; eight wind day cells 360",rows.every((x,i)=>x.g===old.oct[i].gua)&&rows.reduce((s,x)=>s+x.days,0)===360);
 ok("four single branch and four double branch fibers, 30/60 not 45",rows.every(x=>x.branches.length===(x.i%2?2:1)&&x.branchDays!==45));
 const pairs=rows.slice(0,4).map((x,i)=>({a:x.g,b:rows[i+4].g,maskA:x.mask,maskB:rows[i+4].mask,phaseA:x.phase,phaseB:rows[i+4].phase,complement:(x.mask^rows[i+4].mask)===7}));
 ok("only Kan-Li antipodal complement in this directional arrangement",pairs.filter(x=>x.complement).map(x=>x.a).join("")==="坎");
 const earthBranch=[1,4,7,10],earthGua=bs.map((z,i)=>({z,i,g:gua[branchG[i]],ownEarth:earthBranch.includes(i),earthGua:phase[branchG[i]]==="土"}));
 ok("four earth branch labels and Gen Kun projection overlap exactly Chou Wei",earthGua.filter(x=>x.ownEarth&&x.earthGua).map(x=>x.z).join("")==="丑未"&&earthGua.filter(x=>x.earthGua).map(x=>x.z).join("")==="丑寅未申");
 const origins=c.counters.tokens.reduce((o,t)=>(o[t.origin]=(o[t.origin]??0)+1,o),{});
 ok("five-origin counters equal nine each",Object.keys(origins).length===5&&Object.values(origins).every(n=>n===9));
 const days=Array.from({length:360},(_,i)=>i),wind=d=>Math.floor(mod(d,360)/45),branch=d=>Math.floor(mod(d+15,360)/30),target=d=>mod(d-45,90)>=72;
 const targets=days.filter(target);
 const byWind=rows.map(x=>({...x,targetDays:targets.filter(d=>wind(d)===x.i).length}));
 const upper=byWind.reduce((s,x)=>s+Math.min(9,x.targetDays),0);
 ok("45-day repeated nine-earth budget cannot fill four terminal 18-day windows",targets.length===72&&byWind.filter(x=>x.targetDays===18).length===4&&upper===36);
 // Construct saturating assignment: pick nine target days when available, otherwise first nine.
 const chosen=byWind.flatMap(x=>{let cell=days.filter(d=>wind(d)===x.i);return [...cell.filter(target),...cell.filter(d=>!target(d))].slice(0,9)});
 ok("sharp 36/72 upper bound attained, no claim of native internal ordering",chosen.length===72&&chosen.filter(target).length===upper);
 const cap=byWind.map(x=>({g:x.g,days:x.targetDays,requiredToMatch:x.targetDays,earthBudgetAssumption:9}));
 const phases=days.map(s=>({s,agreement:days.filter(d=>wind(d)===branchG[branch(d+s)]).length,soilAgreement:days.filter(d=>(phase[wind(d)]==="土")===(phase[branchG[branch(d+s)]]==="土")).length}));
 const max=Math.max(...phases.map(x=>x.agreement)),best=phases.filter(x=>x.agreement===max);
 ok("no global phase aligns equal wind cells to unequal branch cells",max===300);
 const sky=[["震","穀雨","昴","兌"],["兌","霜降","房","震"],["坎","大寒","虚","坎"],["離","大熱","星","離"]].map(([local,qi,su,sky])=>{let x=m.rows.find(x=>x.name===su);return{local,qi,su,sky,branch:x.branch,derived:gua[branchG[bs.indexOf(x.branch)]],localIndex:gua.indexOf(local),skyIndex:gua.indexOf(sky)}});
 ok("four cited solar mansion labels recover sky trigram through frozen branch groups",sky.every(x=>x.derived===x.sky));
 const fit=Array.from({length:8},(_,a)=>[1,-1].map(k=>({a,k,score:sky.filter(x=>mod(k*x.localIndex+a,8)===x.skyIndex).length}))).flat();
 ok("unique dihedral fit reflection, not rotation, for four sky/earth pairs",fit.filter(x=>x.score===4).length===1&&fit.find(x=>x.score===4).a===0&&fit.find(x=>x.score===4).k===-1);
 const base=l.three.find(x=>x.role==="地");
 ok("Gen Chou opposition shares Di-yuan target Wei, no extra input required for identity",base.calendarBranch==="丑"&&base.actual===7&&earthGua[1].earthGua&&earthGua[7].earthGua);
 const weights={soilMansion:m.totals.reduce((s,x)=>s+x.soilDegrees,0),soilBranchDays:120,soilGuaBranchDays:120,soilWindDays:90,soilOriginBudgetDaysConditional:72};
 return {scope:"Kyoto Wuxing Dayi 4 L73–79 and NLC pp77–80. GZ613/769/771/772 frozen. Wind cycle nominal 360, winter solstice d=0, equal day slots, branch centers nominal 30-day intervals with Zi centered winter solstice. Branch-derived temporal model is conditional, source states spatial addresses, not equal month duration. Nine earth days per wind is explicit counterfactual, not original formula. Target four 18-day windows before four li. Reflection fitted only four source labels, diagonal outputs not attested. Gua mask uses lower bit for bottom line; no historical binary notation claim. Print p78 '艮在西北' vs preceding northeast and Kyoto northeast retained.",checks,rows,pairs,earthGua,origins,byWind:cap,upper,chosen,phases,max,best,sky,fit,weights,variant:"印78艮在西北 / 本段首句艮東北 / 京都艮在東北"};
}
const paths=["../原始证据/GZ613_五方九筹与休旺双输出实际结果_chatgpt.json","../原始证据/GZ772_五行大义七政宿度三账与八土宿季相反证实际输出_chatgpt.json","../原始证据/GZ769_五行大义十色八音及气味多接口信息损失实际输出_chatgpt.json","../原始证据/GZ771_五行大义律吕双生成八度商与三元阴阳取址实际输出_chatgpt.json"];
console.log(JSON.stringify(run(...paths.map(x=>JSON.parse(readFileSync(new URL(x,import.meta.url),'utf8')))),null,2));
