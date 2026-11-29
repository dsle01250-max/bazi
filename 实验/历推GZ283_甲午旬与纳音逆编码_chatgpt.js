// Node.js from repository root, frozen GZ279 JSON
const fs=require("fs");const data=JSON.parse(fs.readFileSync("实验/历推GZ279_实际输出_chatgpt.json","utf8"));
const raw=[
  "寅已申 子玄戊 戍申午 申已寅 戍午寅 酒辰亥 寅申寅 子已戊 寅午戍 申亥寅 辰午申 辰已午",
  "辰未丑 戍夘午 亥寅已 丑戊未 夘亥未 午丑申 戍辰戍 已戍夘 亥夘未 未戍丑 申戍子 酉戍亥",
  "已申寅 夘寅丑 丑亥酉 已寅亥 子申辰 戍已子 寅申寅 夘申丑 酉丑己 申亥寅 子寅辰 亥子丑",
  "酉未丑 申未午 丑已己 午夘子 己丑酉 亥午丑 卯酉卯 未子已 亥夘未 子夘午 酉亥丑 亥子丑",
  "已申寅 夘寅丑 丑亥酉 寅亥申 寅戊午 子末蜜 已亥已 申丑午 寅午戍 亥寅已 子寅辰 亥子丑",
  "亥未丑 戍酉申 夘丑亥 已寅亥 未如亥 午丑申 巳亥己 已戍卯 未亥卯 寅巳申 丑卯巳 丑寅卯",
  "申寅巳 戌酉申 午辰寅 午夘子 子申辰 戍巳子 寅申寅 巳戍夘 辰申子 午酉子 辰午申 寅夘辰",
  "丑戍未 子亥戍 亥酉未 已未未 巳丑西 夘戍已 亥未辰 夘申丑 酉丑已 已丑丑 夘已未 寅夘辰",
  "亥寅已 子亥戍 戌申午 已寅亥 戍午寅 午丑申 寅申寅 子巳戌 未亥夘 申亥寅 辰午申 辰巳午",
  "丑戍未 丑子亥 丑亥酉 戊未辰 未夘亥 夘戍已 如酉夘 午亥辰 酉丑已 酉子夘 未酉玄 辰已午"
];
function audit(data,raw){let m=(x,n)=>((x%n)+n)%n,bs="子丑寅卯辰巳午未申酉戌亥",rows=[],counts={};for(let d=0;d<10;d++)for(let j=0;j<12;j++){let b=m(d+6,12),v=data.rows.find(x=>x.d===d&&x.b===b&&x.k===m(-j,12)),s=raw[d].split(" ")[j],t=s.replaceAll("已","巳").replaceAll("戍","戌").replaceAll("夘","卯"),pred=v.t.map(i=>bs[i]).join(""),status=[...t].some(x=>!bs.includes(x))?"OCR":t===pred?"same":"diff";rows.push({d,b,j:j+1,k:v.k,kind:v.kind,raw:s,norm:t,pred,status});counts[status]=(counts[status]||0)+1}return {counts,rows}}
function algebra(){const D=["土","土","木","火","金","水","日","月","水","金","火","木"],P=[1,8,8,3,4,4,9,2,2,7,6,6],N=["金","水","火","土","木"],m=(x,n)=>((x%n)+n)%n;let rows=Array.from({length:60},(_,i)=>{let d=i%10,b=i%12,q=m(Math.floor(d/2)+Math.floor(b/2)%3,5),target=[6,7,4,5,2,3][b%6],dist=m(target-d,10)+1,lookup={7:"金",3:"火",9:"木",1:"土",5:"水"},even=i-i%2,s=Array.from({length:2},(_,j)=>18-((even+j)%10)%5-((even+j)%12)%6).reduce((a,b)=>a+b),rem=m(49-s-1,5)+1;return {i,d,b,y:d%2,dom:D[b],p:P[b],n:N[q],n2:lookup[dist],n3:["木","土","火","水","金"][rem-1],he:d%5,stemElement:Math.floor(d/2),name:Math.floor(i/2),phase:Math.floor(i/30),inverse:2*m(q-Math.floor(b/2)%3,5)+b%2}});
let sets={};for(let keys of [["b","n"],["dom","n"],["dom","n","y"],["p","n"],["p","n","y"],["dom","p","n"],["dom","he"],["dom","he","y"],["p","he","y"],["b","he"],["n","he"],["name","y"],["n","b","he"]]){let map={};for(let r of rows){let k=keys.map(x=>r[x]).join("/");map[k]=(map[k]||0)+1}let hist={};for(let v of Object.values(map))hist[v]=(hist[v]||0)+1;sets[keys.join("+")]={distinct:Object.keys(map).length,hist}}
let dyn=[],periods=[];for(let k=0;k<60;k++){let u=new Set(rows.map((r,i)=>[r.n,rows[(i+k)%60].n].join("/")));dyn.push({k,distinct:u.size});if(rows.every((r,i)=>r.n===rows[(i+k)%60].n))periods.push(k)}let mismatches=rows.filter(r=>r.n!==r.n2||r.n!==r.n3||r.inverse!==r.d);let windows=[];for(let len=1;len<=60;len++)windows.push({len,distinct:new Set(rows.map((r,i)=>Array.from({length:len},(_,j)=>rows[(i+j)%60].n).join(""))).size});return {rows,sets,dyn,periods,windows,mismatches,opposite:rows.filter(r=>r.n===rows[(r.i+30)%60].n).length,heParity:new Set(rows.map(r=>[r.he,r.y].join("/"))).size}}
console.log(JSON.stringify({audit:audit(data,raw),algebra:algebra()},null,2));
