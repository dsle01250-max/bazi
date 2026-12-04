// GZ595 direct research; run at repo root
import {readFileSync} from 'node:fs';
function research(previous,code){
if(previous.rows.length!==2||previous.rows[0].fate!=="寅"||previous.rows[1].fate!=="丑"||!code.includes("F=(y,b)"))throw Error("pin");
const B=[..."子丑寅卯辰巳午未申酉戌亥"],pal=[..."土土木火金水日月水金火木"],branch=[..."水土木木土火火土金金土水"];
const lodges=[..."角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸"],weekday=[..."木金土日月火水"];
// Source transcription: explicitly selected interior probes, not all degrees or a historical population.
const probes=[
["丑","斗",6,"any","木",null,"175"],["丑","斗",16,"any","土",null,"175"],
["寅","尾",5,"any","木","火","176/193"],["寅","箕",7,"any","水","水","176/193"],
["卯","氐",5,"any","土","土","177/195"],["卯","氐",12,"summer","火","火","177/195"],["卯","房",3,"any","火","火","177/195"],
["辰","轸",12,"any","金",null,"178/197"],["辰","角",5,"autumn","木","金","178/197"],["辰","氐",1,"any","土","土","178/197"],
["巳","翼",5,"summer","水","火","179/199"],["巳","翼",5,"autumn","水","水","179/199"],
["巳","轸",5,"any","水","水","179/199"],
["午","柳",6,"any","土","土","180/201"],["未","井",12,"any","木","木","181/203"],
["申","井",6,"甲乙","木","木","182/205"],["申","井",6,"other year stem","木","水","182/205"],
["申","毕",10,"night","月","月","182/205"],["申","毕",10,"day","月","水","182/205"],
["酉","胃",5,"any","土","土","183/207"],["戌","奎",5,"any","木",null,"184"],["亥","危",15,"any","月",null,"185"]
];
const rows=probes.map(([b,l,d,condition,A,C,line])=>({palace:b,lodge:l,degree:d,condition,A,C,line,baseLord:pal[B.indexOf(b)],branchElement:branch[B.indexOf(b)],lodgeTag:weekday[lodges.indexOf(l)%7]}));
const scoring=(key,target)=>{const rs=rows.filter(x=>x[target]!==null);return {n:rs.length,matches:rs.filter(x=>x[key]===x[target]).length}};
const summaries={A:["baseLord","branchElement","lodgeTag"].map(k=>({model:k,...scoring(k,"A")})),C:["baseLord","branchElement","lodgeTag","A"].map(k=>({model:k,...scoring(k,"C")}))};
const conflicts=rows.filter(x=>x.C!==null&&x.C!==x.A);
const pairs=rows.flatMap((a,i)=>rows.slice(i+1).filter(b=>a.palace===b.palace&&a.lodge===b.lodge&&a.degree===b.degree&&a.C!==null&&b.C!==null&&a.C!==b.C).map(b=>({palace:a.palace,lodge:a.lodge,degree:a.degree,conditions:[a.condition,b.condition],A:[a.A,b.A],C:[a.C,b.C]})));
if(pairs.length!==3||rows.some(x=>!x.lodgeTag)||conflicts.length!==5)throw Error(JSON.stringify({pairs,conflicts}));
return {scope:"E1 source-conditioned probes, E2 received text. A=卷五各度喜忌说; C=陈都宪十二宫安命论. Not independent charts or statistical accuracy. No arbitrary whole interval, no physical longitude reconstruction. Lodge weekday elemental label is a frozen comparison proxy, not the actual day ruler.",rows,summaries,conflicts,pairs,oldExamples:previous.rows.map(x=>({fate:x.fate,baseLord:pal[B.indexOf(x.fate)],branchElement:branch[B.indexOf(x.fate)]}))};
}
const paths=["原始证据/GZ594_双月将六壬星命实际输出_chatgpt.json","实验/GZ203_禄位遁干与五星捷论安命接口_chatgpt.js"];
console.log(JSON.stringify(research(JSON.parse(readFileSync(paths[0],'utf8')),readFileSync(paths[1],'utf8')),null,2));
