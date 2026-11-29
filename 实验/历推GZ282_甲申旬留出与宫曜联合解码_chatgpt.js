// Node.js from repository root; frozen GZ279 JSON
const fs=require("fs");const data=JSON.parse(fs.readFileSync("实验/历推GZ279_实际输出_chatgpt.json","utf8"));
const raw=[
  "寅已夘 子亥戍 干辰寅 已寅亥 戍午寅 戍已子 寅申寅 子已戍 辰申子 申亥寅 辰午申 辰已午",
  "辰酉夘 申未午 未已夘 丑戍未 已丑酉 午丑申 卵酉夘 未子已 申子辰 未戌丑 申戍子 亥子丑",
  "已申寅 夘寅丑 丑亥酉 寅申已 酉巳丑 子未寅 已亥已 申丑午 酉丑巳 申亥寅 子寅辰 亥子丑",
  "亥未丑 戊酉申 酉未己 己寅亥 未夘亥 午丑申 已亥已 已戊夘 未亥卯 午戍寅 酉亥丑 申酉戌",
  "已申寅 戌酉申 丑亥酉 寅亥申 己申丑 子未寅 午子午 己戎夘 辰申子 夘午酉 辰午申 寅夘辰",
  "丑戌未 子亥戍 亥酉未 子辰戌 已丑酉 夘戌已 亥未丑 巳戌夘 酉丑已 午成辰 夘已未 寅夘辰",
  "申寅已 子亥戌 午辰寅 已寅亥 戍午寅 戍已子 寅申寅 子巳戌 辰申子 申亥寅 辰午申 辰已午",
  "夘子午 丑子亥 丑亥酉 子未子 未夘亥 戍已子 夘酉夘 夘申丑 未亥卯 酉子夘 已未酉 辰已午",
  "亥辰戍 戊酉申 寅子戍 已寅亥 子申辰 午丑申 巳亥已 寅未子 未亥卯 戌丑辰 申戌子 丑寅卯",
  "丑戊未 夘寅丑 丑亥酉 戍未辰 已丑酉 夘戍己 已亥已 午亥辰 酉丑已 申亥寅 未酉亥 未申酉"
];
function audit(data,raw){let m=(x,n)=>((x%n)+n)%n,bs="子丑寅卯辰巳午未申酉戌亥",rows=[],counts={};for(let d=0;d<10;d++)for(let j=0;j<12;j++){let b=m(d+8,12),v=data.rows.find(x=>x.d===d&&x.b===b&&x.k===m(-j,12)),s=raw[d].split(" ")[j],t=s.replaceAll("已","巳").replaceAll("戍","戌").replaceAll("夘","卯"),pred=v.t.map(i=>bs[i]).join(""),status=[...t].some(x=>!bs.includes(x))?"OCR":t===pred?"same":"diff";rows.push({d,b,j:j+1,k:v.k,kind:v.kind,raw:s,norm:t,pred,status});counts[status]=(counts[status]||0)+1}return {counts,rows}}
function algebra(){let D=["土","土","木","火","金","水","日","月","水","金","火","木"],Z=["火","金","水","月","日","水","金","火","木","土","土","木"],P=[1,8,8,3,4,4,9,2,2,7,6,6],W=["日","月","火","水","木","金","土"],m=(x,n)=>((x%n)+n)%n,bs=Array.from({length:12},(_,i)=>i),unique=a=>new Set(a.map(x=>JSON.stringify(x))).size;
let sym=[];for(let e of [1,-1])for(let a of bs)sym.push({e,a,score:bs.filter(b=>D[b]===Z[m(a+e*b,12)]).length});
let pairs=bs.map(k=>({k,dom:unique(bs.map(b=>[D[b],D[m(b+k,12)]])),nine:unique(bs.map(b=>[P[b],P[m(b+k,12)]])),joint:unique(bs.map(b=>[D[b],P[b],D[m(b+k,12)],P[m(b+k,12)]]))}));
let phase=Array.from({length:7},(_,a)=>({a,agree:Array.from({length:84},(_,n)=>n).filter(n=>D[n%12]===W[(n+a)%7]).length}));let hist={};for(let n=0;n<84;n++){let k=D[n%12]+W[n%7];hist[k]=(hist[k]||0)+1}return {sym,pairs,phase,distinct:{D:unique(D),P:unique(P),Dparity:unique(bs.map(b=>[D[b],b%2])),DP:unique(bs.map(b=>[D[b],P[b]])),branchWeek:unique(Array.from({length:84},(_,n)=>[n%12,n%7])),domWeek:Object.keys(hist).length,stembranchWeek:unique(Array.from({length:420},(_,n)=>[n%60,n%7]))},hist}}
console.log(JSON.stringify({holdout:audit(data,raw),algebra:algebra()},null,2));
