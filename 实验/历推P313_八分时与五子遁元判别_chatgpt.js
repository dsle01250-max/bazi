// P313: finite exact label comparison, not historical person data.
const mod=(a,n)=>(a%n+n)%n;
const c=["土","木","火","日","金","水","月"],W=["日","月","火","水","木","金","土"];
let match=0,match24=0,blank=0,seq=[];
for(let w=0;w<7;w++){let I=Array.from({length:16},(_,j)=>j%8===7?null:W[mod(w+4*Math.floor(j/8)+j%8,7)]);let K=Array.from({length:16},(_,j)=>c[mod(3+3*w+5*j,7)]);match+=I.filter((v,i)=>v===K[i]).length;for(let j=0;j<48;j++){let v=I[Math.floor(j/3)];if(v===null)blank++;if(v===c[mod(3+3*w+Math.floor(j/2),7)])match24++;}seq.push({w,day:I.indexOf("土")+1,night:I.slice(8).indexOf("土")+1})}
const rows=[[0,0,0],[1,0,2],[2,0,4],[3,0,6],[4,0,8],[0,2,2],[0,3,3],[0,4,4],[1,11,3],[3,6,2],[2,11,5],[0,6,6],[0,5,5],[1,8,0],[2,6,0],[3,4,0],[4,2,0]];
let hits=rows.filter(([d,h,a])=>mod(2*d+h,10)===a).length;
let solutions=[];for(let a=0;a<10;a++)for(let b=0;b<10;b++)for(let c=0;c<10;c++)if(rows.every(([d,h,k])=>mod(a*d+b*h+c,10)===k))solutions.push([a,b,c]);
let neg=0;for(let d=0;d<60;d++)for(let h=0;h<12;h++)neg+=+(mod(d+h,10)===mod(2*d+h,10));
if(match!==14||match24!==56||blank!==42||hits!==17||solutions.length!==1||solutions[0].join()!=="2,1,0"||neg!==72)throw Error("P313 mismatch");
console.log({match,match24,blank,seq,hits,total:rows.length,solutions,neg});
