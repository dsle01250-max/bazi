// GZ66: independent official four-luminary phase reconstruction, no fitting.
const Y=3652425n,N=194n,F=10000n,mod=(a,b)=>(a%b+b)%b;
const table=[["气",102271792n,81949623n,12565224n,28,1],["孛",32319684n,12204659n,23841092n,8.848492,1],["罗",67934432n,53336217n,16808602n,18.59910776,-1],["计",67934432n,19369001n,50775818n,18.59910776,-1]];
const names=[..."角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸"],width=[12.74,9.45,16.21,5.42,6.2,17.81,9.58,23.63,6.98,11.25,9.1,16.13,18.44,9.33,17.74,12.23,15.63,10.95,16.35,.05,10.24,31.23,2.13,13.15,6.38,18,20.22,18.68],C=width.reduce((a,b)=>a+b,0),O=width.slice(0,6).reduce((a,b)=>a+b,0),wrap=x=>((x+180)%360+360)%360-180;
const f=mod(N*Y+550375n,600000n);
const jdn=(y,m,d)=>{let a=Math.floor((14-m)/12),b=y+4800-a,c=m+12*a-3;return d+Math.floor((153*c+2)/5)+365*b+Math.floor(b/4)-Math.floor(b/100)+Math.floor(b/400)+(-32045)};
const ref=jdn(1578,1,18),wj=jdn(1577,12,22);let candidates=Array.from({length:61},(_,i)=>wj-30+i).filter(j=>(j+49)%60===Number(f/F));
let ws=candidates[0]+Number(f%F)/10000,dt=ref-ws;
const target={气:["张",14],孛:["危",13],罗:["角",7]};
const coord=(s,d)=>width.slice(0,names.indexOf(s)).reduce((a,b)=>a+b,0)+d;
const calc=(t,normalize=false)=>table.map(([k,p,a,aY,r,s])=>{let phase=Number(mod(N*Y+a+BigInt(Math.round(t*10000)),p))/10000;let raw=O+s*phase/(normalize?Number(p)/10000/C:r),z=((raw%C)+C)%C,i=0,lambda=z*360/C,res=target[k]?wrap(lambda-coord(...target[k])*360/C):null;while(z>=width[i])z-=width[i++];return {k,phase,s:names[i],d:z,lambda,res,offsetCheck:String(mod(103n*Y+aY,p)-a),cycle:Number(p)/10000/r}});
const ex=1161470196n,example=table.map(([k,p,a,aY])=>({k,phase:Number(mod(ex+aY,p))/10000})); // 邢云路万历乙亥有消长中积, direct published phase check
const out={f:String(f),ref,wj,candidates,ws,dt,O,at0:calc(dt),at12:calc(dt+.5),at24:calc(dt+1),normalized:calc(dt+.5,true),example,shift103:String(103n*Y),shift104:String(104n*Y)};
if(out.at0.some(x=>x.offsetCheck!=="0")||example.map(x=>x.phase.toFixed(4)).join("|")!=="4904.5708|2180.2664|2339.3454|5736.0670")throw Error("GZ66 regression");console.log(JSON.stringify(out,null,2));