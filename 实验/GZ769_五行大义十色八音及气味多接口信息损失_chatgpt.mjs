import {readFileSync} from 'node:fs';
function run(m,s,g){
 const checks=[],ok=(n,v)=>{if(!v)throw Error(n);checks.push(n)},st=[..."甲乙丙丁戊己庚辛壬癸"],e=[..."木火土金水"],phase=x=>e[Math.floor(st.indexOf(x)/2)],mod=(n,k)=>(n%k+k)%k;
 const colorRows=[["甲","青","木"],["乙","縹","金"],["丙","赤","火"],["丁","紫","水"],["戊","黄","土"],["己","緑","木"],["庚","白","金"],["辛","紅","火"],["壬","黑","水"],["癸","驪黄","土"]].map(([stem,color,group],i)=>({stem,color,group,own:phase(stem),partner:st[(i+5)%10],kind:i%2?"間":"正"}));
 const colors=Object.fromEntries(colorRows.map(x=>[x.color,x]));
 ok("ten distinct color labels, five two-address husband groups",new Set(colorRows.map(x=>x.color)).size===10&&e.every(x=>colorRows.filter(y=>y.group===x).length===2));
 ok("mixed colors agree with frozen yin-stem partner element",m.mixedStem.every(x=>colorRows.find(y=>y.stem===x.stem).group===x.guest));
 ok("five yang husbands control wife intrinsic element",colorRows.filter(x=>x.kind==="正").every(x=>phase(x.partner)===e[mod(e.indexOf(x.own)+2,5)]));
 const toneBy={木:"角",火:"徴",土:"宮",金:"商",水:"羽"},tonePhase=Object.fromEntries(Object.entries(toneBy).map(([k,v])=>[v,k]));
 const oct=[["坎","冬至","黑","竹","管","徴","水"],["艮","立春","紅","土","塤","宮","土"],["震","春分","青","革","鼓","商","木"],["巽","立夏","緑","匏","笙","徴","木"],["離","夏至","赤","絲","絃","宮","火"],["坤","立秋","黄","石","磬","角","土"],["兌","秋分","白","金","鍾","羽","金"],["乾","立冬","紫","木","柷圄","商","金"]].map(([gua,term,color,material,instrument,favored,guaPhase],i)=>({i,gua,term,color,stem:colors[color].stem,colorGroup:colors[color].group,material,instrument,favored,favoredPhase:tonePhase[favored],guaPhase,kind:colors[color].kind}));
 ok("eight independent source labels in each gua term material instrument and exact color field",["gua","term","color","material","instrument","stem"].every(k=>new Set(oct.map(x=>x[k])).size===8));
 const missing=colorRows.filter(x=>!oct.some(y=>y.color===x.color)).map(x=>x.color);
 ok("eight color projection omits Piao and Lihuang, Kun explicit yellow exception",missing.join(",")==="縹,驪黄"&&oct.find(x=>x.gua==="坤").kind==="正");
 ok("favored tone phase and color group disagree all eight",oct.every(x=>x.colorGroup!==x.favoredPhase));
 ok("ordinary gua phase matches favored tone only Gen and Qian",oct.filter(x=>x.guaPhase===x.favoredPhase).map(x=>x.gua).join("")==="艮乾");
 const fibers=(ks)=>Object.entries(oct.reduce((a,x)=>{const key=ks.map(k=>x[k]).join("|");(a[key]??=[]).push(x.gua);return a},{})).map(([key,guas])=>({key,guas}));
 const colorFibers=fibers(["colorGroup"]),toneFibers=fibers(["favored"]),joint=fibers(["colorGroup","favored"]);
 ok("five phase-group and five tone keys, joint seven keys and Gen Li collision",colorFibers.length===5&&toneFibers.length===5&&joint.length===7&&joint.find(x=>x.guas.length>1).guas.join("")==="艮離");
 ok("fixed Huangzhong absolute pipe has all five roles in stored GZ742",new Set(s.huangzhongRoles.map(x=>x.role)).size===5);
 const foods=[["春","麥","木","火","苦"],["春","羊","火","火","苦"],["夏","菽","水","水","鹹"],["夏","雞","木","金","辛"],["秋","麻","金","木","酸"],["秋","犬","金","木","酸"],["冬","黍","火","金","辛"],["冬","豕","水","水","鹹"]].map(([season,food,zheng,jiayi,taste])=>({season,food,zheng,jiayi,taste,same:zheng===jiayi}));
 ok("eight directly compared noncentral food assignments, three agree five differ",foods.filter(x=>x.same).length===3&&foods.length===8);
 const tastes=[["木","酸","羶","肝"],["火","苦","焦","心"],["土","甘","香","脾"],["金","辛","腥","肺"],["水","鹹","朽","腎"]].map(([element,taste,odor,organ])=>({element,taste,odor,organ}));
 const tasteTarget=tastes.map(x=>({taste:x.taste,phase:x.element,entry:x.organ,generate:tastes.find(y=>y.element===e[mod(e.indexOf(x.element)+1,5)]).organ,restrain:tastes.find(y=>y.element===e[mod(e.indexOf(x.element)+2,5)]).organ}));
 ok("three typed taste-organ readouts pairwise distinct in all five",tasteTarget.every(x=>new Set([x.entry,x.generate,x.restrain]).size===3));
 ok("frozen generation pairs remain five distinct phases, not color pairing",g.rows.length===5&&g.rows.every(x=>x.completion-x.birth===5));
 return{scope:"Kyoto volume3 L7–26, NLC scan pp45–52, Shidian color electronic. Historical classification only, no claim of modern color mixing, acoustic or medical effect; explicit ancient role versus comparison model. Guas ordinary phases are diagnostic convention; material '瓦' matched to soil xun as same pottery class, explicit association inferred not unique instrument pitch. GZ763/742/764 frozen. Central millet/cow omitted from eight noncentral food comparisons because JiaYi explicit eight contrast only. Taste-organ claims are textual relation coding not dietary or medical advice.",checks,colorRows,oct,missing,colorFibers,toneFibers,joint,foods,tastes,tasteTarget,huangzhong:s.huangzhongRoles};
}
const paths=["../原始证据/GZ763_五行大义体杂支干杂方位杂多层读出反证实际输出_chatgpt.json","../原始证据/GZ742_京房六十律三百六十六日与中央土宫声双址反证实际输出_chatgpt.json","../原始证据/GZ764_五行大义体性生成双解释与相生双层提升实际输出_chatgpt.json"];
console.log(JSON.stringify(run(...paths.map(x=>JSON.parse(readFileSync(new URL(x,import.meta.url),'utf8')))),null,2));
