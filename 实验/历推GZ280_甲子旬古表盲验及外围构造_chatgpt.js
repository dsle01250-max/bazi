// Node.js from repository root; uses frozen GZ279 JSON
const fs=require("fs");const data=JSON.parse(fs.readFileSync("实验/历推GZ279_实际输出_chatgpt.json","utf8"));
const raw=[
  "寅已申 子亥戌 戍申午 午卯子 戌午寅 寅酉辰 寅申寅 子已戍 辰申子 申亥寅 辰午申 辰已午",
  "辰丑戌 子亥戌 亥酉未 丑戍未 已丑自 卯戍已 戊辰戌 寅未子 酉丑已 未或丑 申戍子 寅卯辰",
  "已申寅 子亥戍 丑亥酉 亥申已 戍午寅 子未寅 寅申寅 子已戊 酉丑已 申亥寅 辰午申 辰已午",
  "卯子午 丑子亥 亥酉未 子酉午 未卯亥 戈已子 卯酉夘 已戊卯 未亥夘 酉子卯 酉亥丑 辰已午",
  "已申寅 卯寅丑 丑亥酉 寅亥申 子申辰 子未寅 已亥已 寅未于 子辰申 亥寅已 申戍子 寅午午",
  "已申寅 夘寅丑 丑亥酉 寅亥申 夘亥未 酉辰亥 巳亥已 巳戌夘 酉丑已 申亥寅 亥丑夘 申申午",
  "申寅已 午已辰 午辰寅 已寅亥 戌午寅 戌已子 寅申寅 辰酉寅 辰申子 酉子卯 申戊子 戎未酉",
  "未丑戌 已辰夘 午辰寅 亥未未 夘亥未 酉辰亥 已丑辰 巳戌夘 亥夘未 亥丑丑 寅辰午 申亥申",
  "亥申寅 戌酉申 午辰寅 已寅亥 子申辰 午丑申 寅申寅 辰酉寅 未亥卯 已申亥 子寅辰 丑寅夘",
  "丑戍未 未午已 未已夘 午夘子 已丑酉 夘戍已 夘酉夘 未子已 酉丑已 辰未戍 丑夘已 亥子丑"
];
function audit(data,raw){
const names="子丑寅卯辰巳午未申酉戌亥",norm=s=>s.replaceAll("已","巳").replaceAll("戍","戌").replaceAll("夘","卯"),mod=(x,n)=>((x%n)+n)%n;
let a=[];for(let d=0;d<10;d++)for(let j=0;j<12;j++){let s=raw[d].split(" ")[j],t=norm(s),v=data.rows.find(x=>x.d===d&&x.b===d&&x.k===mod(-j,12)),pred=v.t.map(i=>names[i]).join("");a.push({day:d,j:j+1,k:v.k,kind:v.kind,raw:s,norm:t,pred,status:[...t].some(x=>!names.includes(x))?"OCR":t===pred?"same":"diff"})}
let alt=0;for(let d=0;d<10;d++)for(let j=0;j<12;j++){let s=norm(raw[d].split(" ")[j]),v=data.rows.find(x=>x.d===d&&x.b===d&&x.k===j);alt+=+(s===v.t.map(i=>names[i]).join(""))}
let counts={};for(let x of a)counts[x.status]=(counts[x.status]||0)+1;
const sums=(a,n)=>[...Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>a[i*n+j]).reduce((a,b)=>a+b,0)),...Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>a[j*n+i]).reduce((a,b)=>a+b,0)),Array.from({length:n},(_,i)=>a[i*n+i]).reduce((a,b)=>a+b,0),Array.from({length:n},(_,i)=>a[i*n+n-1-i]).reduce((a,b)=>a+b,0)];
const opp=(i,n)=>{let r=Math.floor(i/n),c=i%n;if((r===0||r===n-1)&&(c===0||c===n-1))return n*n-1-i;if(r===0||r===n-1)return (n-1-r)*n+c;return r*n+n-1-c};
const build=(n,core,lowPos)=>{let a=Array(n*n).fill(0),z=2*n-2;core.forEach((v,i)=>a[(Math.floor(i/(n-2))+1)*n+i%(n-2)+1]=v+z);lowPos.forEach((p,i)=>{a[p]=i+1;a[opp(p,n)]=n*n-i});return a};
let high=[22,21,6,23,4,1,20,15],p5=high.slice().reverse().map(x=>opp(x-1,5)),five=build(5,[2,9,4,7,5,3,6,1,8],p5);
let core6=Array(16);[1,7,12,14,15,9,6,4,10,16,3,5,8,2,13,11].forEach((p,i)=>core6[p-1]=i+1);let six=build(6,core6,[0,31,29,5,6,32,33,23,12,4]);
const indian=[6,28,34,2,36,5,30,18,21,24,11,7,29,23,12,17,22,8,10,13,26,19,16,27,4,20,15,14,25,33,32,9,3,35,1,31],china=[28,4,3,31,35,10,36,18,21,24,11,1,7,23,12,17,22,30,8,13,26,19,16,29,5,20,15,14,25,32,27,33,34,6,2,9],khar=[6,28,34,2,36,5,4,14,24,25,11,33,30,19,17,16,22,7,29,15,21,20,18,8,10,26,12,13,23,27,32,9,3,35,1,31];
const core=a=>Array.from({length:16},(_,i)=>a[(Math.floor(i/4)+1)*6+i%4+1]-10),eq=(a,b)=>a.filter((x,i)=>x===b[i]).length;
let specs=[["印度",indian],["安西",china],["Khar",khar],["Buni",six]].map(([name,a])=>({name,a,sums:sums(a,6),unique:new Set(a).size,core:core(a),sameCore:eq(core(a),core(indian)),sameBorder:a.filter((v,i)=>(Math.floor(i/6)===0||Math.floor(i/6)===5||i%6===0||i%6===5)&&v===indian[i]).length}));
const B=[0,2,1,1,2,3,3,2,4,4,2,0],S=[1,1,3,3,2,2,4,4,0,0],L=[2,4,5,7,5,7,8,10,11,1],ke=(a,b)=>[3,2,0,4,1][a]===b;
let depths=a.filter(x=>x.status==="diff").map(x=>{let d=x.day,b=d,k=x.k,T=x=>mod(x+k,12),aa=T(L[d]),c=T(b),rows=[[aa,S[d]],[T(aa),B[aa]],[c,B[b]],[T(c),B[c]]],lo=rows.filter(([u,l])=>ke(l,B[u])),hi=rows.filter(([u,l])=>ke(B[u],l)),p=[...new Set((lo.length?lo:hi).map(x=>x[0]))],q=p.filter(x=>x%2===d%2);if(q.length)p=q;return {...x,depth:p.map(u=>{let g=mod(u-k,12),vals=[];for(let j=0;j<k;j++){let x=mod(g+j,12),es=[B[x],...L.flatMap((v,i)=>v===x?[S[i]]:[])];vals.push(es.filter(e=>lo.length?ke(e,B[u]):ke(B[u],e)).length)}return {u,g,inner:vals.slice(1).reduce((a,b)=>a+b,0),inclusive:vals.reduce((a,b)=>a+b,0),rank:g%3===2?2:g%3===0?1:0}})}});
let result={counts,alt,rows:a,depths,uniqueTriples:new Set(data.rows.map(x=>x.t.join(","))).size,uniqueByParity:[0,1].map(q=>new Set(data.rows.filter(x=>x.d%2===q).map(x=>x.t.join(","))).size),five:{a:five,sums:sums(five,5),unique:new Set(five).size,p5},specs};
if(counts.same!==107||counts.OCR!==9||counts.diff!==4||specs[1].sameCore!==16||specs[1].sameBorder!==0||five.some(x=>!x)||specs.some(x=>x.sums.some(s=>s!==111)))throw Error("regression");return result}
console.log(JSON.stringify(audit(data,raw),null,2));
