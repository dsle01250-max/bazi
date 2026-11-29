// Node.js from repo root; frozen prior outputs
const fs=require("fs");const read=n=>JSON.parse(fs.readFileSync("实验/历推GZ"+n+"_实际输出_chatgpt.json","utf8"));
const [data,a,b,c,d]=[279,280,281,282,283].map(read);
const raw4=[
  "寅已申 子亥戍 戍申午 申已寅 戊午寅 午丑申 寅申寅 寅未子 申子辰 申亥寅 辰午申 辰已午",
  "辰已申 夘寅丑 丑亥酉 丑戍未 酉已丑 午丑申 已亥已 寅未子 酉丑已 未戍丑 申戊子 未申酉",
  "已申寅 夘寅丑 丑亥酉 子罔午 戍午寅 子未寅 午子午 辰酉寅 酉丑已 中亥寅 申戊子 申酉戍",
  "未丑戌 夘午午 丑已已 亥辰辰 夘亥未 酉辰亥 已丑丑 已戊卯 亥卯未 亥戊戍 酉亥丑 申酉戍",
  "已申寅 夘寅丑 丑亥酉 寅亥申 子申辰 子未寅 寅申寅 夘申丑 辰申子 寅已申 子寅辰 戍酉午",
  "酉未丑 戍午申 夘丑亥 午夘子 已丑酉 亥午丑 夘酉夘 未子已 亥夘未 夘午酉 丑夘已 亥子丑",
  "申寅已 午已辰 午辰寅 已寅亥 子申辰 戌已子 寅申寅 申丑午 辰申子 寅已申 子寅辰 亥子丑",
  "亥戌未 戌酉申 子辰寅 已寅亥 未夘亥 午丑申 已亥已 卯申丑 未亥夘 已申亥 丑夘已 丑寅夘",
  "亥子夘 戌酉申 戌申午 午夘子 未夘亥 午丑申 午子午 巳戌夘 未亥夘 午酉子 辰午申 寅夘辰",
  "丑戌未 子亥戌 亥酉未 戌未辰 已丑酉 夘戍已 未丑未 午亥辰 酉丑已 辰未戍 夘巳未 寅夘辰"
];
const raw2=[
  "寅巳申 子亥戍 戌申午 丑亥亥 戍午寅 酉𫝕亥 寅申寅 子巳戌 申午午 申亥寅 辰午申 辰已午",
  "辰卯子 丑子亥 丑亥酉 丑戍未 未卯亥 戍巳子 夘酉夘 寅未子 未亥卯 酉子卯 甲戍子 辰巳午",
  "巳申寅 夘寅丑 丑亥酉 亥申已 子申辰 午丑申 已亥已 寅未子 酉丑已 申亥寅 申戍子 亥午午",
  "已申寅 夘寅丑 丑亥酉 亥申已 亥未夘 酉辰亥 已亥已 已戌夘 酉丑已 申亥寅 酉亥丑 申酉戌",
  "已申寅 夘寅丑 丑亥酉 寅亥申 戌午寅 子未寅 午子午 辰酉寅 寅午戌 酉子外 申戌子 寅午午",
  "未丑戌 夘午午 丑已已 亥辰辰 夘亥未 酉辰亥 已丑丑 已戌夘 亥卯未 亥戌戌 酉酉酉 未申申",
  "申寅已 酉未未 午辰寅 已寅亥 子申辰 戊已子 寅申寅 夘丑丑 辰申子 丑亥亥 子寅辰 亥酉酉",
  "酉戊未 丑酉酉 牛辰寅 午夘子 已丑酉 亥午丑 子酉夘 未子已 寅午戍 夘午酉 丑夘己 亥子丑",
  "亥戍未 戊酉申 午辰寅 已寅亥 未夘亥 午丑申 已亥已 辰酉寅 未亥夘 辰未戌 子寅辰 亥子丑",
  "丑戊未 戍酉申 未已夘 已寅亥 未夘亥 夘戍已 已亥已 午亥𫝕 酉丑已 辰未戍 丑夘已 未知"
];
function audit(data,raw,offset){let m=(x,n)=>((x%n)+n)%n,bs="子丑寅卯辰巳午未申酉戌亥",rows=[],counts={};for(let d=0;d<10;d++)for(let j=0;j<12;j++){let b=m(d+offset,12),v=data.rows.find(x=>x.d===d&&x.b===b&&x.k===m(-j,12)),s=raw[d].split(" ")[j],t=s.replaceAll("已","巳").replaceAll("戍","戌").replaceAll("夘","卯"),pred=v.t.map(i=>bs[i]).join(""),status=[...t].length!==3||[...t].some(x=>!bs.includes(x))?"OCR":t===pred?"same":"diff";rows.push({d,b,j:j+1,k:v.k,kind:v.kind,raw:s,norm:t,pred,status});counts[status]=(counts[status]||0)+1}return {counts,rows}}
function algebra(){let m=(x,n)=>((x%n)+n)%n,N=(d,b)=>m(Math.floor(d/2)+Math.floor(b/2)%3,5),I=(q,b)=>2*m(q-Math.floor(b/2)%3,5)+b%2,F=(y,b)=>m(2*y+2+m(b-2,12),10),H=(d,b)=>m(2*d+b,10),J=[4,2,6,5,3],out={};for(let [name,f] of [["month",F],["hour",H]]){let rows=[];for(let i=0;i<60;i++)for(let b=0;b<12;b++){let d=i%10,p=i%12,q=N(d,p),c=f(d,b),z=N(c,b),parentGroup=m((I(z,b)-(name==="month"?2+m(b-2,12):b))/2,5);rows.push({i,p,d,q,b,c,z,recovered:f(I(q,p),b)===c,parentGroup,parentStem:m(d,5)===parentGroup,ju:J[z]})}let keys={};for(let names of [["b","z"],["p","b","z"],["p","z"],["b","q"],["p","b","q"]])keys[names.join("+")]=new Set(rows.map(r=>names.map(x=>r[x]).join(","))).size;let maps=Array.from({length:12},(_,b)=>new Set(rows.filter(x=>x.b===b).map(x=>x.z)).size);out[name]={count:rows.length,forward:rows.filter(x=>x.recovered).length,inverseGroup:rows.filter(x=>x.parentStem).length,keys,maps}}
let cnt=0,full=0,amb=new Set,yearDayGroup=new Set;for(let y=0;y<60;y++)for(let d=0;d<60;d++)for(let b=0;b<12;b++)for(let h=0;h<12;h++){cnt++;let ny=N(y%10,y%12),nd=N(d%10,d%12),nm=N(F(y%10,b),b),nh=N(H(d%10,h),h);full+=+(F(I(ny,y%12),b)===F(y%10,b)&&H(I(nd,d%12),h)===H(d%10,h));amb.add([b,nm,h,nh].join(","));yearDayGroup.add([y%12,b,nm,d%12,h,nh].join(","))}
let rows=[];for(let b=0;b<12;b++)for(let q=0;q<5;q++){let p=I(q,b);rows.push({b,q,stem:p,ju:J[q],yearGroup:m((p-2-m(b-2,12))/2,5),dayGroup:m((p-b)/2,5)})}
return {out,cnt,full,childOnly:amb.size,parentBranchChild:yearDayGroup.size,rows}}
function compete(all){const B=[0,2,1,1,2,3,3,2,4,4,2,0],S=[1,1,3,3,2,2,4,4,0,0],L=[2,4,5,7,5,7,8,10,11,1],m=(x,n)=>((x%n)+n)%n,ke=(a,b)=>[3,2,0,4,1][a]===b,bs="子丑寅卯辰巳午未申酉戌亥";
function variant(d,b,k,include,first){let T=x=>m(x+k,12),a=T(L[d]),c=T(b),us=[a,T(a),c,T(c)],rows=[[a,S[d]],[T(a),B[a]],[c,B[b]],[T(c),B[c]]],lo=rows.filter(([u,l])=>ke(l,B[u])),hi=rows.filter(([u,l])=>ke(B[u],l)),p=[...new Set((lo.length?lo:hi).map(x=>x[0]))],q=p.filter(x=>x%2===d%2);if(q.length)p=q;if(!p.length)return null;let depth=p.map(u=>{let g=m(u-k,12),n=0;for(let j=include?0:1;j<k;j++){let x=m(g+j,12);for(let el of [B[x],...L.flatMap((v,i)=>v===x?[S[i]]:[])])n+=+(lo.length?ke(el,B[u]):ke(B[u],el))}return {u,n,r:g%3===2?2:g%3===0?1:0}}).sort((a,b)=>first?b.r-a.r||b.n-a.n:b.n-a.n||b.r-a.r);let ties=depth.filter(x=>x.n===depth[0].n&&x.r===depth[0].r).map(x=>x.u);let p0=ties.length===1?ties[0]:(d%2?[c,T(c),a,T(a)]:us).find(x=>ties.includes(x));return [p0,T(p0),T(T(p0))].map(i=>bs[i]).join("")}
return [all.slice(0,480),all.slice(480),all].map((part,i)=>({part:i,n:part.length,modes:[false,true].flatMap(inc=>[false,true].map(first=>{let cases=part.filter(x=>x.kind==="涉害"&&x.status!=="OCR"),changed=cases.map(x=>({...x,v:variant(x.d,x.b,x.k,inc,first)}));return {inc,first,n:cases.length,old:cases.filter(x=>x.status==="same").length,new:changed.filter(x=>x.v===x.norm).length,regress:changed.filter(x=>x.status==="same"&&x.v!==x.norm).map(x=>[x.d,x.b,x.k]),fix:changed.filter(x=>x.status==="diff"&&x.v===x.norm).map(x=>[x.d,x.b,x.k]),ding:variant(3,3,10,inc,first)}}))}))}
const last4=audit(data,raw4,4),last2=audit(data,raw2,2),all=[...a.rows.map(x=>({...x,d:x.day,b:x.day})),...b.holdout.rows,...c.holdout.rows,...d.audit.rows,...last4.rows,...last2.rows];let totals={};for(let row of all)totals[row.status]=(totals[row.status]||0)+1;console.log(JSON.stringify({last4,last2,totals,algebra:algebra(),competition:compete(all),all},null,2));
