// Node.js from repository root; frozen GZ279 JSON
const fs=require("fs");const data=JSON.parse(fs.readFileSync("实验/历推GZ279_实际输出_chatgpt.json","utf8"));
const raw=[
  "寅已申 子亥戍 午辰寅 申已寅 戍午寅 子未寅 寅申寅 子已戍 寅午戍 申亥寅 辰午申 辰已午",
  "辰亥已 戍酉申 酉未已 丑戍未 未夘亥 午丑申 已亥已 寅未子 未亥卯 未戍丑 申戍子 丑寅夘",
  "已申寅 戌酉申 丑亥酉 午夘子 申辰子 子未寅 午子午 已戌夘 酉丑巳 申亥寅 辰午申 寅夘辰",
  "丑戌未 子亥戍 亥酉未 子辰戌 已丑酉 夘戌已 亥未丑 已戌夘 酉丑已 午戌辰 酉亥丑 申酉戌",
  "已申寅 子亥戌 丑亥酉 寅亥申 戌午寅 子未寅 寅申寅 子已戌 丑午酉 申亥寅 辰午申 辰已午",
  "夘子午 子亥戌 丑亥酉 寅亥申 未夘亥 戍已子 夘酉夘 已戍夘 未亥夘 酉子夘 亥丑夘 辰已午",
  "申寅巳 夘寅丑 午辰寅 巳寅亥 子申辰 午丑申 寅申寅 寅未子 辰申子 寅巳申 申戍子 午未申",
  "己申寅 夘寅丑 丑亥酉 寅亥申 午寅戍 未寅酉 巳亥已 夘申丑 酉丑已 申亥寅 寅辰午 午未申",
  "亥午子 戍酉申 寅子戍 已寅亥 戍午寅 午丑申 午子午 辰酉寅 未亥卯 酉子夘 申戍子 丑寅夘",
  "丑戍未 已辰夘 已夘丑 戍未辰 已丑酉 夘戍已 未丑未 已戍夘 酉丑己 辰未戍 已未酉 申寅申"
];
function audit(data,raw){const names="子丑寅卯辰巳午未申酉戌亥",mod=(x,n)=>((x%n)+n)%n,norm=s=>s.replaceAll("已","巳").replaceAll("戍","戌").replaceAll("夘","卯");let rows=[],counts={};for(let d=0;d<10;d++)for(let j=0;j<12;j++){let b=mod(d+10,12),v=data.rows.find(x=>x.d===d&&x.b===b&&x.k===mod(-j,12)),s=raw[d].split(" ")[j],t=norm(s),pred=v.t.map(i=>names[i]).join(""),status=[...t].some(x=>!names.includes(x))?"OCR":t===pred?"same":"diff";rows.push({d,b,j:j+1,k:v.k,kind:v.kind,raw:s,norm:t,pred,status});counts[status]=(counts[status]||0)+1}return {counts,rows}}
function test(){const alphabet=[..."ابجدهوزحطيكلمنسعفصقرشتثخذضظغ"],vals=[1,2,3,4,5,6,7,8,9,10,20,30,40,50,60,70,80,90,100,200,300,400,500,600,700,800,900,1000],archaic={س:300,ص:60,ش:1000,ض:90,ظ:800,غ:900},m=(x,n)=>((x%n)+n)%n,p=["火","金","水","月","日","水","金","火","木","土","土","木"],A=alphabet.map((c,i)=>archaic[c]??vals[i]),n=alphabet.length;let counts={};for(let len of [1,2,3]){let count=0,sign=0,planet=0;function rec(depth,a,b){if(depth===len){count++;sign+=+(m(a-1,12)===m(b-1,12));planet+=+(p[m(a-1,12)]===p[m(b-1,12)]);return}for(let i=0;i<n;i++)rec(depth+1,a+A[i],b+vals[i])}rec(0,0,0);counts[len]={count,sign,planet}}let shifts=[];for(let N=1;N<=84;N++){let center=N,mag=3*N,all=9*N;shifts.push([N,m(center,12),m(mag,12),m(all,12),m(center,28),m(mag,28),m(all,28)])}let distinct=Array.from({length:6},(_,i)=>new Set(shifts.map(x=>x[i+1])).size);let examples=[[747,"line"],[111,"center"],[1185,"line"]].map(([N,mode])=>{let center=mode==="line"?N/3:N,a=[4,9,2,3,5,7,8,1,6].map(v=>v+center-5),sums=[[0,1,2],[3,4,5],[6,7,8],[0,3,6],[1,4,7],[2,5,8],[0,4,8],[2,4,6]].map(l=>l.reduce((s,i)=>s+a[i],0));return {N,mode,center,magic:3*center,total:9*center,square:a,sums}});return {counts,letters:alphabet.map((c,i)=>({c,scientific:vals[i],archaic:A[i],delta12:m(A[i]-vals[i],12)})).filter(x=>x.scientific!==x.archaic),distinct,examples}}
console.log(JSON.stringify({holdout:audit(data,raw),abjad:test()},null,2));
