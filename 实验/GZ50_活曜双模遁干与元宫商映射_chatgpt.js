// GZ50 Node-compatible V8 experiment
const m=(n,d)=>(n%d+d)%d,S="角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸",P=[4,4,3,3,3,2,2,1,1,0,0,0,11,11,10,10,9,9,9,8,8,7,7,6,6,6,5,5],A=[18,5,14,2,10,8,6];
function live(t,h){let a=A[m(t-3,7)],d=m(t-a,28),b=m(2-d,12),e=m(h-b,12);return {a,d,b,e,v:m(t+e,28)}}
let counts=Array(28).fill(0),fold=0;for(let t=0;t<28;t++)for(let h=0;h<12;h++){let x=live(t,h);counts[x.v]++;fold+=x.v===m(h-2+2*t-x.a,28)}
let equiv=[];for(let k=0;k<28;k++){let p=Array.from({length:12},()=>new Set());for(let t=0;t<28;t++)p[P[t]].add(P[m(t+k,28)]);if(p.every(s=>s.size===1))equiv.push({k,offset:[...p[0]][0]})}
let liveSame=0;for(let n=0;n<420;n++)for(let h=0;h<12;h++){let C=m(10+12*n+h,28),R=m(C+12*Math.floor(n/60),28);liveSame+=live(C,h).v===live(R,h).v;}
let cases=[2148701,2336118].map(J=>{let n=m(J-251,420),h=J===2148701?4:0,C=m(10+12*n+h,28),R=m(C+12*Math.floor(n/60),28);return {J,h,C:S[C],R:S[R],Lc:S[live(C,h).v],Lr:S[live(R,h).v],hourStem:m(2*m(J+49,10)+h,10)}});
let rows=["虚鬼箕毕氐奎翼","鬼箕毕氐奎翼虚","箕毕氐奎翼虚鬼","毕氐奎翼虚鬼箕","氐奎翼虚鬼箕毕","奎翼虚鬼箕毕氐","翼虚鬼箕毕氐奎"],table=0;for(let w=0;w<7;w++)for(let u=0;u<7;u++)table+=S[m(10+12*(w+u),28)]===rows[w][u];
let sets=[[[8,9],[6,7],[4,5],[2,3],[0,1]],[[8,9],[6,7],[4,5],[2,3],[10,11]],[[8,9],[6,7],[4,5],[2,3],[0,1,10,11]]];let hits=sets.map(tab=>{let n=0;for(let g=0;g<10;g++)for(let h=0;h<12;h++)n+=(m(2*g+h,10)>=8)===tab[g%5].includes(h);return n});
let liu=0;for(let M=0;M<12;M++)for(let h=0;h<12;h++)for(let b=0;b<12;b++){let d=m(M-h,12);liu+=m(m(b+d,12)+d,12)===m(b+2*d,12)}
let example=[2,0,8,6].map(b=>m(b+11-1,12));
console.log(JSON.stringify({exampleLive:live(19,5),counts,fold,equiv,liveSame,cases,table,hits,liu,example,ratExample:m(2*0+3,10)},null,2));
if(fold!==87||liveSame!==1008||table!==49||hits.join()!=="116,116,120"||liu!==1728||example.join()!=="0,10,6,4"||equiv.map(x=>x.k).join()!=="0,7,14,21"||live(19,5).v!==27)throw Error("GZ50 regression");
