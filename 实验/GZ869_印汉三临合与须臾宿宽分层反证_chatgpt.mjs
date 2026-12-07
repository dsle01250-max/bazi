// GZ869 standalone; frozen GZ868 7bd99942217e9d0f29f715c0bab2424b173bc5f1
import {readFileSync} from 'node:fs';
function experiment(d){
const seq="昴 毕 觜 参 井 鬼 柳 星 张 翼 轸 角 亢 氐 房 心 尾 箕 斗 牛 女 虚 危 室 壁 奎 娄 胃".split(" ");
const before="奎 娄 胃 昴 毕 觜".split(" "),mid="参 井 鬼 柳 星 张 翼 轸 角 亢 氐 房".split(" "),after="心 尾 箕 斗 女 虚 危 室 壁".split(" ");
const role=n=>before.includes(n)? "before":mid.includes(n)?"mid":after.includes(n)?"after":null;
const long=[2,5,10,14,19,25],short=[4,7,13,16,23],nkshort=[...short,28];
const width=(n,system)=>n===20?(system==="SKA"?6:1):long.includes(n)?45:(system==="SKA"?short:nkshort).includes(n)?15:30;
const fromWidth=w=>w>30?"before":w===30?"mid":"after";
const rows=seq.map((cn,i)=>({cn,id:i+1,role:role(cn),ska:width(i+1,"SKA"),nk:width(i+1,"NK"),bsRole:i>=25||i<=2?"before":i<=14?"mid":i===19?null:"after"}));
const classes=["before","mid","after"];
const confusion=system=>Object.fromEntries(classes.map(r=>[r,Object.fromEntries(classes.map(w=>[w,rows.filter(x=>x.role===r&&fromWidth(x[system])===w).length]))]));
const matrices={ska:confusion("ska"),nk:confusion("nk")};
const hits=system=>rows.filter(x=>x.role&&x.role===fromWidth(x[system])).length;
const maxCode=system=>{let perms=[["before","mid","after"],["before","after","mid"],["mid","before","after"],["mid","after","before"],["after","before","mid"],["after","mid","before"]];return Math.max(...perms.map(p=>rows.filter(x=>x.role&&p[classes.indexOf(fromWidth(x[system]))]===x.role).length))};
const month=d.rows.map(m=>({month:m.month,cn:m.cn,role:role(m.cn),delta6:m.delta6,actual:m.actual}));
const bounds=Object.fromEntries(classes.map(r=>[r,Math.max(...month.filter(x=>x.role===r).map(x=>x.delta6))]));
const stats={bsExact:rows.filter(x=>x.role&&x.role===x.bsRole).length,skaTotal:rows.reduce((s,x)=>s+x.ska,0),nkTotal:rows.reduce((s,x)=>s+x.nk,0),skaHits:hits("ska"),nkHits:hits("nk"),skaMaxRecoding:maxCode("ska"),nkMaxRecoding:maxCode("nk"),bounds,nonzero:month.filter(x=>x.delta6>0)};
const checks={n28:rows.length===28,n27:rows.filter(x=>x.role).length===27,bs27:stats.bsExact===27,ska831:stats.skaTotal===831,nk811:stats.nkTotal===811,ska9:stats.skaHits===9,nk9:stats.nkHits===9,skaMax10:stats.skaMaxRecoding===10,nkMax9:stats.nkMaxRecoding===9,midResidual:bounds.mid===20,afterResidual:bounds.after===40};
if(!Object.values(checks).every(Boolean))throw Error(JSON.stringify(checks));return {scope:"Textual identity and duration class comparison, not actual stellar geometry. Widths from Yano Table 3 SKA/NK; no arbitrary angular tolerance. Prior GZ868 residuals reused.",rows,matrices,month,stats,checks}
}
console.log(JSON.stringify(experiment(JSON.parse(readFileSync(new URL('../原始证据/GZ868_望宿宫界闭区间反证与逐日异序传播实际输出_chatgpt.json',import.meta.url),'utf8'))),null,2));
