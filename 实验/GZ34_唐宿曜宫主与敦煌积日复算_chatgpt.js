// GZ34, V8 diagnostic, not a full historical natal chart.
const mod=(x,m)=>(x%m+m)%m;
function jdn(y,m,d,greg=false){let a=Math.floor((14-m)/12),Y=y+4800-a,M=m+12*a-3;return d+Math.floor((153*M+2)/5)+365*Y+Math.floor(Y/4)+(greg?-Math.floor(Y/100)+Math.floor(Y/400)-32045:-32083)}
let n=jdn(930,10,3);
const D=["土","土","木","火","金","水","日","月","水","金","火","木"], Z=["月","土","火","木","水","计","日","月","罗","炁","金","孛"];
const X=["日","水","金","火","木","土","土","木","火","金","水","月"];
const DfromTang=Array.from({length:12},(_,b)=>X[mod(6-b,12)]);
const rows=[["月",5],["日",6],["木",10],["火",5],["土",9],["金",6],["水",5],["罗",3],["计",9],["孛",10],["炁",4]].map(([a,s])=>{let b=mod(10-s,12);return {a,s,b,d:D[b],z:Z[b],dHit:a===D[b],zHit:a===Z[b]}});
const st="角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸".split("");
const m0="虚室奎胃毕参鬼星翼角氐心".split("");
const r=Array.from({length:30},(_,i)=>m0.map(x=>st[mod(st.indexOf(x)+i,28)]).join(""));
console.log(JSON.stringify({n,greg:jdn(930,10,3,true),g:mod(n+49,60),w:mod(n+1,7),s:mod(n+11,28),sName:st[mod(n+11,28)],epoch660:jdn(660,2,18),diff:n-jdn(660,2,18),epoch22073:n-22073,epoch15873:n-15873,months9d9:r[8][8],DfromTang,dMatches:DfromTang.filter((a,i)=>a===D[i]).length,rows,r9:r[8]},null,2));
