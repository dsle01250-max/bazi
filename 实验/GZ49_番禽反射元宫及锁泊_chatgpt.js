// GZ49 Node-compatible; V8 arithmetic, fixed offsets
const m=(n,d)=>(n%d+d)%d,S="角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸",B="子丑寅卯辰巳午未申酉戌亥",P=[4,4,3,3,3,2,2,1,1,0,0,0,11,11,10,10,9,9,9,8,8,7,7,6,6,6,5,5];
const F=(a,b)=>m(2*b-a,28),W=(a,b)=>{let d=m(b-a,28),q=Math.floor(d/12),r=d%12;return m(b+12*q+m(-r,12),28)};
let p=0,rev=0,zero=0,extra=0,distinct=new Set();
for(let a=0;a<28;a++)for(let b=0;b<28;b++){let d=m(b-a,28);p+=m(a+d+d,28)===F(a,b);rev+=m(b-d,28)===a;zero+=F(a,b)===a;extra+=W(a,b)===F(a,b);distinct.add(F(a,b));}
let counts=Array(12).fill(0);for(let x of P)counts[x]++;let steps=P.map((v,i)=>m(P[(i+1)%28]-v,12));
let cases=[];for(let J of [2148701,2336118]){let n=m(J-251,420),r=n%15,G=m(10+n-r,28),H=m(J+11,28),h=J===2148701?4:0;for(let u of [0,Math.floor(n/60)]){let T=m(10+12*n+12*u+h,28);cases.push({J,h,G:S[G],H:S[H],T:S[T],GT:S[F(G,T)],GH:S[F(G,H)],TH:S[F(T,H)],WGT:S[W(G,T)]})}}
let same=[0,0,0,0];for(let n=0;n<420;n++){let H=m(10+n,28),G=m(H-n%15,28),u=Math.floor(n/60);for(let h=0;h<12;h++){let C=m(10+12*n+h,28),R=m(C+12*u,28);same[0]+=F(G,C)===F(G,R);same[1]+=F(G,H)===F(G,H);same[2]+=F(C,H)===F(R,H);same[3]+=W(G,C)===W(G,R)}}
const L=[6,7,2,8,11,5,8],names=["山","水","田","园","井","刀","天","草","岸","风","火","月"];let lock=["井","张"].map(s=>{let w=m(S.indexOf(s)-3,7);return {s,w,base:B[L[w]],h:"巳",result:names[m(5-L[w],12)]}});
let example={GT:S[F(4,19)],GH:S[F(4,8)],TH:S[F(19,8)],WGT:S[W(4,19)]};
console.log(JSON.stringify({counts,steps:steps.reduce((a,v)=>(a[v]=(a[v]||0)+1,a),{}),p,rev,zero,extra,distinct:distinct.size,example,same,cases,lock},null,2));
if(p!==784||rev!==784||zero!==56||extra!==140||same.join()!=="720,5040,720,1740"||Object.values(example).join()!=="箕,室,张,室"||lock.map(x=>x.result).join()!=="天,火")throw Error("GZ49 regression");
