// GZ48 Node-compatible, V8 arithmetic; frozen J offsets
const S="角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸",m=(n,d)=>(n%d+d)%d;
const rows=["虚张室轸","奎亢胃房","毕尾参斗","鬼女星危","翼壁角娄","氐昴心觜","箕井牛柳"], ends=["星危翼壁","角娄氐昴"];
let heads=new Set(),hit=0,endhit=0,dayeq=0,partition=0,overlap=0,day=[0,0],continuous=[0,0],reset=[0,0],firstOverlap=[];
for(let q=0;q<28;q++){
 let G=m(10+15*q,28);heads.add(G);hit+=S[G]===rows[Math.floor(q/4)][q%4];
 if(q<8)endhit+=S[m(G+14,28)]===ends[Math.floor(q/4)][q%4];
 const A=new Set(Array.from({length:15},(_,i)=>m(G-i,28))),B=new Set(Array.from({length:13},(_,i)=>m(G+i+1,28))),next=new Set(Array.from({length:15},(_,i)=>m(G+15-i,28)));
 partition+=A.size+B.size===28&&[...A].every(x=>!B.has(x));let ov=[...A].filter(x=>next.has(x));overlap+=ov.length===2;if(q===0)firstOverlap=ov.map(x=>S[x]);
 for(let r=0;r<15;r++){let n=15*q+r,H=m(10+n,28),u=Math.floor(n/60);dayeq+=m(G+r,28)===H;day[+!A.has(H)]++;
 for(let h=0;h<12;h++){let C=m(10+12*n+h,28),R=m(C+12*u,28);continuous[+!A.has(C)]++;reset[+!A.has(R)]++}}
}
let cases=[{J:2148701,h:4},{J:2336118,h:0}].map(({J,h})=>{let n=m(J-251,420),q=Math.floor(n/15),r=n%15;return {J,h,n,q,r,G:S[m(10+15*q,28)],H:S[m(J+11,28)],TC:S[m(10+12*n+h,28)],TR:S[m(10+12*n+12*Math.floor(n/60)+h,28)]}});
console.log(JSON.stringify({hit,unique:heads.size,endhit,dayeq,partition,overlap,day,continuous,reset,firstOverlap,cases},null,2));
if(hit!==28||heads.size!==28||endhit!==8||dayeq!==420||partition!==28||overlap!==28||day.join()!=="56,364"||continuous.join()!=="2700,2340"||reset.join()!=="2674,2366")throw Error("GZ48 regression");
