const S="甲乙丙丁戊己庚辛壬癸",B="子丑寅卯辰巳午未申酉戌亥",A="火孛木金土月水炁计罗",Z="月土火木水计日月罗炁金孛",L=[2,3,5,6,5,6,8,9,11,0],D="土土木火金水日月水金火木";
const a1664=["己巳","壬午","丙申","己酉","庚申","癸酉","丁亥","庚子","壬寅","乙卯"],a1887=[...a1664.slice(0,9),"己卯"],stars=["月计","日计","罗木","月炁","水罗","罗炁","金孛","水月","计火","孛木"];
const rows=[...S].map((y,i)=>{let b=(L[i]+3)%12,h=(2*(i%5)+2+(b-2+12)%12)%10,p=S[h]+B[b],q=A[h]+Z[b];return [y,B[L[i]],p,a1664[i],a1887[i],q,stars[i],[...q].sort().join("")===[...stars[i]].sort().join("")]});
const steps=Array.from({length:12},(_,k)=>[k,rows.filter((r,i)=>B[(L[i]+k)%12]===r[3][1]).length]);
console.log(JSON.stringify({rows,steps,match1664:rows.filter(r=>r[2]===r[3]).length,match1887:rows.filter(r=>r[2]===r[4]).length,star:rows.filter(r=>r[7]).length,standard:rows.filter(r=>Z[B.indexOf(r[2][1])]===D[B.indexOf(r[2][1])]).length},null,2));
