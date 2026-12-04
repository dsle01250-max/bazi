// GZ616 independent research; reuse stored GZ614 sex rows. Run: node 实验/GZ616_生死覆写与纳音主客条件_chatgpt.mjs
import {readFileSync} from 'node:fs';
const sex=JSON.parse(readFileSync(new URL('../原始证据/GZ614_五方配筹与纳音实际输出_chatgpt.json',import.meta.url),'utf8')).sex;
function run(sex){
 const cycle="木火土金水", stemMap="木木火火土土金金水水", branchMap="水土木木土火火土金金土水", stems="甲乙丙丁戊己庚辛壬癸", branches="子丑寅卯辰巳午未申酉戌亥";
 const cases=[["生","土","申","庚申"],["生","水","申","戊申"],["生","火","寅","甲寅"],["生","金","巳","乙巳"],["生","木","亥","辛亥"],["死","水","卯","癸卯"],["死","土","卯","丁卯"],["死","木","午","丙午"],["死","金","子","庚子"],["死","火","酉","辛酉"]];
 const rows=cases.flatMap(([mode,target,branch,witness])=>sex.filter(x=>x.pillar[1]===branch).map(x=>{const required=cycle[(cycle.indexOf(target)+(mode==="生"?3:4))%5];const stem=stemMap[stems.indexOf(x.pillar[0])], b=branchMap[branches.indexOf(branch)], n=x.element;return {mode,target,branch,pillar:x.pillar,required,stem,b,n,observed:x.pillar===witness,pred:{stem:stem===required,branch:b===required,nayin:n===required,any:[stem,b,n].includes(required)}}}));
 const metrics=Object.fromEntries(["stem","branch","nayin","any"].map(k=>[k,{tp:rows.filter(x=>x.observed&&x.pred[k]).length,fp:rows.filter(x=>!x.observed&&x.pred[k]).length,fn:rows.filter(x=>x.observed&&!x.pred[k]).length,tn:rows.filter(x=>!x.observed&&!x.pred[k]).length}]));
 const variant=rows.filter(x=>x.target==="金"&&x.mode==="生");
 const large=["庚寅","辛卯","戊辰","己巳"],small=["壬午","癸未","庚申","辛酉"];
 const hosts=["庚寅","辛卯","壬午","癸未"], wood=sex.filter(x=>x.element==="木").map(x=>x.pillar);
 const pair=hosts.flatMap(host=>wood.map(guest=>{const h=large.includes(host)?"大":"小";const g=large.includes(guest)?"大":small.includes(guest)?"小":"未定";const trigger=h==="大"?small.includes(guest):large.includes(guest);const explicit=h==="大"?["壬午","癸未","庚申","辛酉"].includes(guest):["庚寅","辛卯","戊辰","己巳"].includes(guest);return {host,guest,h,g,trigger,explicit,output:explicit?g:"未裁"};}));
 const noGuest=hosts.map(host=>({host,guest:null,output:large.includes(host)?"大":"小"}));
 const explicit=pair.filter(x=>x.explicit);
 const mixed={host:"庚寅",guests:["壬午","庚申"],bothTrigger:true,selectedSubtype:"未裁",reason:"L976 does not choose between willow and pomegranate"};
 const assertions={fifty:rows.length===50,tenWitness:rows.filter(x=>x.observed).length===10,nayinPerfect:metrics.nayin.tp===10&&metrics.nayin.fp===0,variant:variant.find(x=>x.pillar==="乙巳").pred.nayin&&!variant.find(x=>x.pillar==="己巳").pred.nayin,wood16:explicit.length===16,constantWood:[...new Set(explicit.flatMap(x=>[sex.find(s=>s.pillar===x.host).element,sex.find(s=>s.pillar===x.guest).element]))].join("")==="木",twoDirections:new Set(explicit.map(x=>x.output)).size===2};
 return {scope:"Textual 10 exceptions and 40 formal within-branch alternatives. Alternatives are unlisted, not observed negatives. Wuxing Jingji wood examples explicit switches only; other cells undetermined. No natal prediction or independent validation.",cases,rows,metrics,variant,wood,woodPairs:pair,noGuest,mixed,assertions};
}
const out=run(sex); if(!Object.values(out.assertions).every(Boolean)) throw Error('assertion'); console.log(JSON.stringify(out,null,2));
