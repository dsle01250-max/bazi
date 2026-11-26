const S="甲乙丙丁戊己庚辛壬癸",B="子丑寅卯辰巳午未申酉戌亥",A="火孛木金土月水炁计罗",Z="月土火木水计日月罗炁金孛",D="土土木火金水日月水金火木";
const yang="子丑寅卯巳未申酉亥丑",yin="申未午巳卯丑子亥酉未",ref=[["辛未","丁丑"],["甲申","戊子"],["丁酉","己亥"],["辛亥","己酉"],["乙丑","己未"],["丙子","壬申"],["己丑","癸未"],["庚寅","甲午"],["癸卯","乙巳"],["丁巳","乙卯"]],obs=[["炁月","土金"],["火罗","土月"],["金炁","月孛"],["炁孛","月炁"],[null,null],["木月","罗计"],["土月","罗月"],["水火","火日"],["罗木","孛计"],["金计","孛木"]];
const h=(y,b)=>(2*(y%5)+2+(b-2+12)%12)%10,sort=x=>[...x].sort().join("");
const rows=[...S].flatMap((s,y)=>[yang[(y+5)%10],yin[(y+5)%10]].map((b,j)=>{const i=B.indexOf(b),p=S[h(y,i)]+b,q=A[h(y,i)]+Z[i];return {s,kind:j,branch:b,p,ref:ref[y][j],q,obs:obs[y][j],match:obs[y][j]===null?null:sort(q)===sort(obs[y][j]),dmatch:Z[i]===D[i]}}));
const horse=[0,1,2,3].map(i=>{const b=[2,11,8,5][i];return {group:[i,i+4,i+8].map(j=>B[j]).join(""),b:B[b],star:Z[b],standard:D[b],obs:["火",null,"罗","计"][i]}});
const sex=[...B].map((b,i)=>[b,Z[i],Z[(i+6)%12],D[i]]);
const sx=Array.from({length:60},(_,q)=>{const y=q%10,b=q%12,m=(b+2)%12,n=(m+6)%12;return [A[h(y,m)]+Z[m],A[h(y,n)]+Z[n]]});
console.log(JSON.stringify({rows,stemMatches:rows.filter(x=>x.p===x.ref).length,known:rows.filter(x=>x.match!==null).length,matched:rows.filter(x=>x.match).length,standard:rows.filter(x=>x.dmatch).length,horse,horseMatch:horse.filter(x=>x.obs===x.star).length,sex,sexSame:sex.filter(x=>x[1]===x[2]).length,conditionalDistinctOrdered:new Set(sx.map(x=>x.join("/"))).size,conditionalFirst:new Set(sx.map(x=>x[0])).size,conditionalSecond:new Set(sx.map(x=>x[1])).size},null,2));
