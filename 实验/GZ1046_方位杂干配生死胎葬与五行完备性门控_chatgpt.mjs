import fs from "node:fs";
function exp(old,life){
 let checks=0;const ck=(b,m)=>{if(!b)throw Error(m);checks++},el=["木","火","土","金","水"],stems="甲乙丙丁戊己庚辛壬癸",phase=s=>el[Math.floor(stems.indexOf(s)/2)],mod=(x,n)=>(x%n+n)%n;
 const at=(b,p)=>life.stage[mod(life.months.indexOf(b)-life.lifeStart[p],12)],get=(b,s)=>Object.keys(life.lifeStart).filter(p=>at(b,p)===s);
 const rows=old.fixed.map(r=>{
 let [a,y,m,z,j]=r.addresses,base=phase(a),spouse=phase(stems[mod(stems.indexOf(y)+5,10)]),birth=get(m,"长生"),death=get(z,"死"),fetal=get(z,"胎"),grave=get(j,"葬");
 let combos=[...death.map(p=>({p,s:"死"})),...fetal.map(p=>({p,s:"胎"}))].flatMap(mid=>[{p:"土",s:"本体"},...grave.map(p=>({p,s:"葬/方位死"}))].map(last=>({mid,last,roles:[base,spouse,birth[0],mid.p,last.p]})));
 const valid=combos.filter(c=>new Set(c.roles).size===5);
 ck(birth.length===1&&death.length===1&&fetal.length===1&&grave.length===1,"unique stages");
 ck(valid.length===1,"unique all-five");
 ck(valid[0].roles.every((p,i)=>p===r.roles[i]),"native matches");
 const bodyNext=el[(el.indexOf(base)+1)%5];
 return {host:r.host,addresses:r.addresses,base,spouse,birth:birth[0],death:death[0],fetal:fetal[0],grave:grave[0],bodyNext,expected:r.roles,combos,valid:valid[0],stageLabels:{mid:valid[0].mid.s,last:valid[0].last.s}};
 });
 const score=(m,z)=>rows.reduce((n,r)=>n+[r.base,r.spouse,r.birth,r[m],z==="soil"?"土":r.grave].filter((p,i)=>p===r.expected[i]).length,0);
 const baselines=[{mid:"death",last:"soil",score:score("death","soil")},{mid:"fetal",last:"soil",score:score("fetal","soil")},{mid:"death",last:"grave",score:score("death","grave")},{mid:"fetal",last:"grave",score:score("fetal","grave")}];
 const spouseAll=[..."乙丁己辛癸"].map(y=>({y,mate:stems[mod(stems.indexOf(y)+5,10)],guest:phase(stems[mod(stems.indexOf(y)+5,10)])}));
 ck(spouseAll.map(r=>r.guest).join("")==="金水木火土","five pairings");
 ck(rows.filter(r=>r.bodyNext===r.birth).length===3,"summer soil/metal");
 ck(rows.filter(r=>r.valid.last.p==="土").length===3,"north grave");
 ck(rows.map(r=>r.valid.mid.s).join("")==="死死胎胎","role switch");
 return {rows,baselines,spouseAll,checks,scope:"Typed addresses, not temporal subdivisions. All-five coverage is stated in L38, hence conditional reconstruction not independent prediction. Grave vs death not collapsed outside this interface."};
}
const read=p=>JSON.parse(fs.readFileSync(p,"utf8"));
console.log(JSON.stringify(exp(read(process.argv[2]??"原始证据/GZ1045_五行体杂方位杂类型地址与五曜循环门控反证实际输出_chatgpt.json"),read(process.argv[3]??"原始证据/GZ634_四土生命周期与主客门控实际输出_chatgpt.json")),null,2));
