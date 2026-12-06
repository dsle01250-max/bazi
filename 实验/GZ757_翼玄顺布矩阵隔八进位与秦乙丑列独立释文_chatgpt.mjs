import {readFileSync} from "node:fs";
function run(a,q){
const checks=[],ok=(n,b)=>{if(!b)throw Error(n);checks.push(n)},mod=(x,n)=>(x%n+n)%n;
const E=["火","土","木","金","水"],S="甲乙丙丁戊己庚辛壬癸",B="子丑寅卯辰巳午未申酉戌亥";
const grid=[[4,8,0],[10,2,6]].flatMap((cols,t)=>E.flatMap((e,r)=>cols.flatMap((b,c)=>[0,1].map(p=>{let s=2*mod(r+c,5)+p,branch=b+p,d=a.out.find(x=>x.i%10===s&&x.i%12===branch).i;return{t,r,c,p,s,b:branch,d,pillar:S[s]+B[branch],e,fine:r+1,expected:a.out[d].computed}}))));
ok("native matrix 60/60",grid.length===60&&new Set(grid.map(x=>x.d)).size===60&&grid.every(x=>x.e===x.expected));
const locate=(t,r,c,p)=>grid.find(x=>x.t===t&&x.r===mod(r,5)&&x.c===mod(c,3)&&x.p===p);
const moves=grid.map(x=>{const plus8=grid.find(y=>y.d===mod(x.d+8,60)),plus12=grid.find(y=>y.d===mod(x.d+12,60)),pred8=locate(x.t,x.r+(x.c===0?2:0),x.c-1,x.p),pred12=locate(x.t,x.r+1,x.c,x.p);return{d:x.d,t:x.t,r:x.r,c:x.c,p:x.p,plus8:plus8.d,plus12:plus12.d,pred8:pred8.d,pred12:pred12.d,carry:x.c===0}});
ok("carry +8",moves.every(x=>x.plus8===x.pred8)&&moves.filter(x=>x.carry).length===20);
ok("fixed branch +12",moves.every(x=>x.plus12===x.pred12));
ok("commute",grid.every(x=>locate(x.t,x.r+1+(x.c===0?2:0),x.c-1,x.p).d===mod(x.d+20,60)));
const cols=[0,1].flatMap(t=>[0,1,2].map(c=>{let x=grid.filter(y=>y.t===t&&y.c===c);return{t,c,branches:B[x[0].b]+B[x[0].b+1],valid:x.length,raw:x.length*2,fineValid:x.reduce((s,y)=>s+y.fine,0),fineRaw:2*x.reduce((s,y)=>s+y.fine,0),coarse:x.reduce((s,y)=>s+a.out[y.d].n,0)}}));
ok("two counting contracts",cols.every(x=>x.valid===10&&x.raw===20&&x.fineValid===30&&x.fineRaw===60&&x.coarse===50));
const role=[0,1].flatMap(t=>E.map((e,r)=>{let x=grid.filter(y=>y.t===t&&y.r===r);return{t,e,valid:x.length,fineSum:x.reduce((s,y)=>s+y.fine,0),nativeCount:120,uniformMultiplicity:120/x.length}}));
ok("different measure",role.every(x=>x.valid===6&&x.fineSum!==120&&x.uniformMultiplicity===20));
const trans=[{slip:225,b:"酉",list:"辛酉 癸酉 乙酉 丁酉 己酉"},{slip:228,b:"丑",list:"己丑 辛丑 癸丑 乙丑 丁丑"},{slip:229,b:"子",list:"壬子 甲子 丙子 戊子 庚子"},{slip:234,b:"巳",list:"己巳 辛巳 癸巳 乙巳 丁巳"},{slip:236,b:"戌",list:"戊戌 庚戌 壬戌 甲戌 丙戌"}];
const Q=["木","金","水","火","土"],by=Object.fromEntries(a.out.map(x=>[x.pillar,x.computed]));
const independent=trans.map(x=>{let list=x.list.split(" "),got=list.map(p=>by[p]);return{...x,list,got,shifts:Array.from({length:5},(_,k)=>({k,hits:got.filter((e,i)=>e===Q[mod(i+k,5)]).length})),sameGZ756:list.every((p,i)=>q.rows.some(y=>y.p===p&&y.e===Q[i]))}});
ok("five independent full columns",independent.every(x=>x.sameGZ756)&&independent.filter(x=>x.shifts[0].hits===5).length===4&&independent.find(x=>x.slip===228).shifts[3].hits===5);
const test=Array.from({length:5},(_,k)=>({k,hits:independent.reduce((s,x)=>s+x.shifts[k].hits,0)}));ok("global shift cannot explain",Math.max(...test.map(x=>x.hits))===20);
return{scope:"Printed Yixuan pp115–117 matrix transcription; fine numbers native, Cartesian extension and duplication are conditional count witnesses only. +8 carry exact equivalence of addresses, not temporal direction or unique ancient counting algorithm. Academia Sinica independent electronic transcription of five complete columns; normalize 已 to 己 at 225, no restoration of other fragments. No original Qin photo.",checks,grid,moves,cols,role,independent,test};
}
const read=p=>JSON.parse(readFileSync(new URL("../"+p,import.meta.url),"utf8"));
console.log(JSON.stringify(run(...["原始证据/GZ754_翼玄隔八纳音与十二土锚顺数停止原术复原实际输出_chatgpt.json","原始证据/GZ756_翼玄天地人计数层与秦乙丑支五态循环错配实际输出_chatgpt.json"].map(read)),null,2));
