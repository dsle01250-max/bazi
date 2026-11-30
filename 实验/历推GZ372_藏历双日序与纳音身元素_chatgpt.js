// GZ372 Janson E3/E4, modern date labels, formal comparator
const mod=(x,n)=>(x%n+n)%n,am=(x,n)=>mod(x-1,n)+1;
const J=(y,m,d)=>Math.floor(Date.UTC(y,m-1,d)/864e5)+2440588;
const D=[25,26,27,29,30,1,2,3,4,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,22,23,24,25,26];
let rows=D.map((d,i)=>{let j=J(2024,7,i+1),m=i<5?5:6,a=am(m+4,12),l=d+30*(a-3);return {date:i+1,m,d,j,gz:mod(j+49,60),lt:am(l,8),ln:am(l,9),st:am(j+2,8),sn:am(-j,9),lb:am(d+6*m+8,12),sb:am(j+2,12)}});
let same=[0,0,0],deltaL={},deltaS={};for(let i=0;i<rows.length;i++){const r=rows[i];same[0]+=r.lt===r.st;same[1]+=r.ln===r.sn;same[2]+=r.lb===r.sb;if(i){let p=rows[i-1],k=[mod(r.lt-p.lt,8),mod(r.ln-p.ln,9),mod(r.lb-p.lb,12)].join(",");deltaL[k]=(deltaL[k]||0)+1;k=[mod(r.st-p.st,8),mod(r.sn-p.sn,9),mod(r.sb-p.sb,12)].join(",");deltaS[k]=(deltaS[k]||0)+1;}}
const p=Array.from({length:2520},(_,j)=>({g:mod(j+49,60),w:mod(j,7),t:am(j+2,8),n:am(-j,9),x:mod(j+11,28)}));
let keys=["g,w","g,w,x","g,w,t","g,w,n","g,w,t,n","g,w,t,n,x"].map(s=>[s,new Set(p.map(x=>s.split(",").map(k=>x[k]).join(","))).size]);
let monthly=0,annual=0;for(let y=1864;y<2044;y++){annual+=am(2-y,9)===am(1-(y-1864),9);for(let m=1;m<=12;m++)monthly+=am(3-(12*y+m),9)===am(8-3*(y-1864)-(m-1),9)}
let anchors=[J(2023,12,22),J(2024,6,21),J(2024,12,21),J(2025,6,21)].map(j=>j+mod(-j-49,60));
let comp={n:0,same:0,rot:0,by:[]};for(let k=0;k<anchors.length-1;k++){let a=anchors[k],b=anchors[k+1],c=0;for(let j=a;j<b;j++){let t=am(k%2?4-(j-a):5+(j-a),9),q=am(-j,9),ch=am(k%2?9-(j-a):1+(j-a),9);comp.n++;c+=t===q;comp.same+=t===q;comp.rot+=t===am(ch+4,9)}comp.by.push({len:b-a,same:c})}
const tib="金火木土金火水土金木水土火木水".split(""),cn="金火木土金火水土金木水土火木水金火木土金火水土金木水土火木水".split("");
let nayin=0,table=0;for(let i=0;i<60;i++){let q=Math.floor(i/2),y=q%5+1,x=[1,5,4][q%3],b=["金","水","火","土","木"][mod(y-x,5)];nayin+=b===cn[q];table+=b===tib[q%15];}
let raw=0,aligned=0;for(let y=1864;y<1924;y++)for(let m=1;m<=12;m++){let p=am(m<=10?Math.ceil((y-1)/2)+Math.floor((m+1)/2):Math.ceil(y/2)+Math.floor((m-11)/2),5),t=am(y-2+Math.floor((m-1)/2),5),m2=am(m+2,12),y2=y+(m>=11?1:0),t2=am(y2-2+Math.floor((m2-1)/2),5);raw+=p===t;aligned+=p===t2;}
console.log(JSON.stringify({rows,same,deltaL,deltaS,keys,monthly,annual,anchors,comp,nayin,table,raw,aligned},null,2));
