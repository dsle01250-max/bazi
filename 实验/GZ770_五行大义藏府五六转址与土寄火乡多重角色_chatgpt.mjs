import {readFileSync} from 'node:fs';
function run(prev,mix){
 const checks=[],ok=(s,v)=>{if(!v)throw Error(s);checks.push(s)},e=[..."木火土金水"],mod=(x,n)=>(x%n+n)%n,org=["肝","心","脾","肺","腎"],stem=["甲己","丙辛","戊癸","庚乙","壬丁"],phase=o=>e[org.indexOf(o)];
 const ancient=["脾","肺","心","肝","腎"],ritual=[["脾","腎"],["肺","心","肝"],["心","肺"],["肝","心","肺"],["腎","脾"]];
 const organs=e.map((x,i)=>({element:x,now:org[i],ancient:ancient[i],ritual:ritual[i],ritualFirst:ritual[i][0],mappedPhase:phase(ancient[i])}));
 ok("four of five phase assignments differ, ritual first all match ancient",organs.filter(x=>x.now!==x.ancient).length===4&&organs.every(x=>x.ancient===x.ritualFirst));
 const perm=ancient.map(o=>org.indexOf(o)),cycles=[],seen=new Set;for(let i=0;i<5;i++){if(seen.has(i))continue;let c=[],j=i;while(!seen.has(j)){seen.add(j);c.push(e[j]);j=perm[j]}cycles.push(c)}
 ok("ritual first is one four-cycle plus fixed water, not production or control",cycles.map(x=>x.length).sort().join()==="1,4"&&perm.some((n,i)=>n!==mod(i+1,5))&&perm.some((n,i)=>n!==mod(i+2,5)));
 const senses=org.map((o,i)=>({organ:o,element:e[i],jiayi:["目","舌","口","鼻","耳"][i],dao:["目","鼻","舌","口","耳"][i],guanzi:["目","下竅","鼻","口","耳"][i]}));
 const pairs=[["jiayi","dao"],["jiayi","guanzi"],["dao","guanzi"]].map(([a,b])=>({a,b,match:senses.filter(x=>x[a]===x[b]).map(x=>x.organ)}));
 ok("only liver and kidney invariant in three selected sense schemes",senses.filter(x=>x.jiayi===x.dao&&x.dao===x.guanzi).map(x=>x.organ).join("")==="肝腎"&&pairs.map(x=>x.match.length).join()==="2,2,3");
 const locations=senses.map(x=>({organ:x.organ,site:x.jiayi==="舌"?"口":x.jiayi,role:x.jiayi}));
 ok("five functional roles at four sites, one pair co-located",new Set(locations.map(x=>x.site)).size===4&&locations.filter(x=>x.site==="口").map(x=>x.organ).join("")==="心脾");
 const fu=[["膽","木","風","肝","肺"],["小腸","火","陰","心","腎"],["胃","土","明","脾","肝"],["大腸","金","雨","肺","心"],["膀胱","水","陽","腎","脾"],["三焦","水","晦",null,"脾"]].map(([name,element,qi,same,cross])=>({name,element,qi,same,cross,crossPhase:phase(cross)}));
 ok("six distinct qi at five element addresses, duplicate water",new Set(fu.map(x=>x.qi)).size===6&&new Set(fu.map(x=>x.element)).size===5&&fu.filter(x=>x.element==="水").length===2);
 ok("same element pair scheme five matches one isolated",fu.filter(x=>x.same===null).map(x=>x.name).join()==="三焦"&&fu.filter(x=>x.same).every(x=>phase(x.same)===x.element));
 ok("cross scheme all six outputs controlling organ, only earth double",fu.every(x=>e[mod(e.indexOf(x.crossPhase)+2,5)]===x.element)&&org.every(o=>fu.filter(x=>x.cross===o).length===(o==="脾"?2:1)));
 const cross=org.map((o,i)=>{const f=fu.filter(x=>x.cross===o),pair=stem[i].split("");return{organ:o,element:e[i],fu:f.map(x=>x.name),targetPhase:f[0].element,stemPair:stem[i],colorPair:prev.colorRows.filter(x=>x.group===e[i]).map(x=>x.stem).sort().join(""),matches:pair.sort().join("")===prev.colorRows.filter(x=>x.group===e[i]).map(x=>x.stem).sort().join("")}});
 ok("five cross-pairs match frozen color husband group, partner intrinsic phase matches",cross.every(x=>x.matches)&&mix.mixedStem.every(x=>{let c=cross.find(y=>y.stemPair.includes(x.stem));return c.element===x.guest&&c.targetPhase===prev.colorRows.find(y=>y.stem===x.stem).own}));
 const virtue=["仁","禮","信","義","智"],zheng=["仁","禮","智","義","信"],affair=["貌","視","思","言","聽"],gua=["震","離","坤","兌","坎"],planet=["歳星","熒惑","鎭星","太白","辰星"],weather=["雨","燠","風","陽","寒"],virt=e.map((x,i)=>({element:x,virtue:virtue[i],zheng:zheng[i],affair:affair[i],gua:gua[i],planet:planet[i],weather:weather[i],organ:org[i]}));
 ok("virtue competing assignment swaps earth water only",virt.filter(x=>x.virtue!==x.zheng).map(x=>x.element).join("")==="土水");
 const oct=prev.oct,joins=virt.map(x=>{let o=oct.find(y=>y.gua===x.gua);return {...x,eightTerm:o.term,eightColor:o.color,colorGroup:o.colorGroup,tonePhase:o.favoredPhase}});
 ok("five affairs select five of eight gua but Kun selects Lq, not independent center",new Set(joins.map(x=>x.gua)).size===5&&joins.find(x=>x.element==="土").eightTerm==="立秋");
 const stateCounts={samePartner:fu.filter(x=>x.same).length,crossPartner:fu.filter(x=>x.cross).length,fu:fu.length,organ:org.length,physicalSenseSites:new Set(locations.map(x=>x.site)).size};
 return{scope:"Wuxing Dayi Kyoto v3 L29–47, NLC selected pages. Historical classifications and symbolic relations only, not medical/astronomical predictive validity. Ritual first permutation uses winter kidney per explicit Yue Ling statement; '祭者必三' not used to fill missing items. The three selected sense systems are Jiayi, Dao another saying, Guanzi; other sources remain separate. Physical site projection is a diagnostic from explicit mouth/tongue co-location, not literal physiology. Six qi yin yang wind rain darkness brightness not equated with later six climatic qi. GZ769/763 frozen. Five affairs Kun read with eight-terms from GZ769 is cross-context diagnostic, not calendar rule.",checks,organs,cycles,senses,pairs,locations,fu,cross,virt,joins,stateCounts,centralText:["土寄治於火鄕","三焦孤立","脾配二府","土總四行","思者心爲五事之主、猶土體爲五行主也"],spiritCounts:[{type:"三魂七魄",yang:3,yin:7,total:10},{type:"五藏神五魂六府神六魄",yang:5,yin:6,total:11}]};
}
const paths=["../原始证据/GZ769_五行大义十色八音及气味多接口信息损失实际输出_chatgpt.json","../原始证据/GZ763_五行大义体杂支干杂方位杂多层读出反证实际输出_chatgpt.json"];
console.log(JSON.stringify(run(...paths.map(x=>JSON.parse(readFileSync(new URL(x,import.meta.url),'utf8')))),null,2));
