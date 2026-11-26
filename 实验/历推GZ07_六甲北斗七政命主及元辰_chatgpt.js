const S=[..."甲乙丙丁戊己庚辛壬癸"],B=[..."子丑寅卯辰巳午未申酉戌亥"],mod=(x,m)=>(x%m+m)%m,K=b=>Math.min(b,12-b),R=["贪狼","巨门","禄存","文曲","廉贞","武曲","破军"],P=[..."木金火水土月日"],D=[..."土土木火金水日月水金火木"],A=[..."火孛木金土月水炁计罗"];
const rows=["甲子 丙子 戊子 庚子 壬子","乙丑 乙亥 丁丑 丁亥 己丑 己亥 辛丑 辛亥","丙寅 甲戌 戊寅 丙戌 壬寅 庚戌 甲寅 壬戌","丁卯 癸酉 己卯 乙酉 癸卯 己酉 乙卯 辛酉","戊辰 壬申 庚辰 甲申 壬辰 丙申 甲辰 戊申 丙辰 庚申","己巳 辛未 辛巳 癸未 癸巳 乙未 乙巳 己未","庚午 壬午 丙午 戊午 甲午"].map(s=>s.split(" "));
const all=Array.from({length:60},(_,q)=>({q,s:S[q%10],b:B[q%12],k:K(q%12),n:S[q%10]+B[q%12]}));
let seen=new Set(),matches=0,invalid=[];for(let i=0;i<7;i++)for(const n of rows[i]){const t=all.find(x=>x.n===n);if(t?.k===i)matches++;else invalid.push([n,i,t?.k]);seen.add(n)}
const missing=all.filter(x=>!seen.has(x.n)).map(x=>[x.n,x.k+1]);
const N=["贪狼","巨门","禄存","文曲","廉贞","武曲","破军","武曲","廉贞","文曲","禄存","巨门"];
const zh=Array.from({length:12},(_,b)=>({b:B[b],k:K(b)+1,n:R[K(b)],p:P[K(b)],d:D[b]}));
const stat=ar=>{let m={};for(const k of ar)m[k]=(m[k]||0)+1;return {distinct:Object.keys(m).length,hist:Object.values(m).reduce((o,n)=>(o[n]=(o[n]||0)+1,o),{})}};
let real=0,total=0;for(let q=0;q<60;q++)for(let m=1;m<=12;m++)for(let h=0;h<12;h++){total++;real+=+(K(q%12)===K(mod(m+1-h,12)))}
const F=(y,b)=>mod(2*y+2+mod(b-2,12),10);
const records=[];let agreement=0,counts={};for(let q=0;q<60;q++)for(let sex=0;sex<2;sex++){let dir=q%2===sex?1:-1,b=mod(q%12+6+dir,12),out=S[F(q%10,b)]+B[b],direct=S[mod(q+6+dir,10)]+B[b];agreement+=+(out===direct);if(q<2)records.push({q,sex,out,direct});counts[out]=(counts[out]||0)+1}
const src=["辛未","己巳","壬午","甲申"];
console.log(JSON.stringify({count:rows.map(x=>x.length),matches,unique:seen.size,missing,invalid,ziwei:zh.filter((r,b)=>r.n===N[b]).length,zh,physicalMatch:zh.filter(r=>r.p===r.d).map(r=>r.b),stemK:stat(all.map(r=>A[r.q%10]+":"+r.k)),KD:stat(zh.map(r=>r.k+":"+r.d)),Kbody:stat(zh.map((r,b)=>r.k+":"+b%6)),birthVsM:{real,total},yuan:{records,src,fiveTiger:records.filter((r,i)=>r.out===src[i]).length,direct:records.filter((r,i)=>r.direct===src[i]).length,agreement,total:120,distinct:Object.keys(counts).length,frequency:stat(Object.keys(counts).flatMap(k=>Array(counts[k]).fill(k)))}},null,2));