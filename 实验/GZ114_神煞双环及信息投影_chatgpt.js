// GZ114 finite tests; source-internal arithmetic, not astrological efficacy.
const m=(x,n)=>((x%n)+n)%n;
const old=["驿马","六害","华盖","劫杀","灾杀","天杀","地杀","年杀","月杀","亡神","将星","攀鞍"],modern=["岁驿","息神","华盖","劫煞","灾煞","天煞","指背","咸池","月煞","亡神","将星","攀鞍"],norm=s=>s.replace("杀","煞").replace("岁驿","驿马");
const os=["太岁","生气","丧门","天医","官符","死符","大耗","发盗","福德","大吉","吊客","病符"],ns=["岁建","晦气","丧门","贯索","官符","小耗","大耗","龙德","白虎","天德","吊客","病符"];
const B=Array.from({length:12},(_,b)=>{let M=[2,11,8,5][b%4],J=m(-3*b,12),S=[8,5,2,11][b%4];return {b,M,J,S,old:old.map((_,k)=>m(M+k,12)),modern:modern.map((_,k)=>m(J+2+k,12)),stages:[0,2,4,5,9,11].map(k=>m(J+k-S,12)),red:m(3-b,12),joy:m(9-b,12),resolve:m(10-b,12),cry:m(6-b,12),hair:m(4-b,12)}});
const same=B.reduce((n,r)=>n+r.old.filter((v,i)=>v===r.modern[i]).length,0);
console.log({same,names:old.filter((v,i)=>norm(v)===norm(modern[i])).length,taisuiname:os.filter((v,i)=>v.replace("太岁","岁建")===ns[i]).length,stage72:B.reduce((n,r)=>n+r.stages.filter((v,i)=>v===[4,6,8,9,1,3][i]).length,0),absolute:new Set(B.map(r=>r.old.join())).size,relative:new Set(B.map(r=>r.old.map(v=>m(v-r.b,12)).join())).size,back:B.every(r=>m(r.joy-r.red,12)===6&&m(r.resolve-r.red,12)===7)});
const L=[2,3,5,6,5,6,8,9,11,0],A=Array.from({length:60},(_,i)=>({i,b:i%12,J:B[i%12].J,L:L[i%10],red:B[i%12].red}));
for(const k of [["J"],["b"],["L"],["J","L"],["J","red"],["L","red"],["b","L"],["b","J","L"]])console.log(k,new Set(A.map(r=>k.map(x=>r[x]).join())).size);
if(same!==144)throw Error("ring");