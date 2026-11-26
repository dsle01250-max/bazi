// GZ53 Node-compatible, V8; no fitted phase; continuous quadrant and interpolation explicitly proxy
const S="角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸",m=(n,d)=>(n%d+d)%d,F=10590,Y=3867940/F,C=3868065.02/F,N=97556350,mod=(a,b)=>(a%b+b)%b;
const R=[12,9,15,5,5,18,11,26,8,12,10+C-365,17,16,9,16,12,14,11,17,1,10,33,3,15,7,18,18,17],H=[13,9.5,15.5,5,4,17,10,23.75,7.5,11.5,10.0064,17.75,17,9.25,17.5,12.75,14.75,11,16,1,9.25,30,2,14,7,18.75,19.25,18],cum=a=>a.map((_,i)=>a.slice(0,i).reduce((x,y)=>x+y,0)),R0=cum(R),H0=cum(H),sum=a=>a.reduce((x,y)=>x+y,0),hs=sum(H);
let p=Number(mod(BigInt(N)*12502n,386806502n))/1059000,rd=m(R0[10]+7-p,C),q=C/4;
function transform(r){let x=m(r-rd,C),k=Math.floor(x/q),t=x%q,z=Math.min(t,q-t),a=z*(125-z)/1200;return x+(k%2===0?-a:a)}
let gen=R0.map(transform),sorted=gen.map((v,i)=>({v,i})).sort((a,b)=>a.v-b.v),w=gen.map((v,i)=>m(gen[(i+1)%28]-v,C)),rms=a=>Math.sqrt(sum(a.map(x=>x*x))/a.length);
const obs=[["斗",6.26],["斗",22.22],["女",6.77],["危",.97],["危",16.53],["室",14.2],["奎",2.5],["娄",.4],["胃",2.4],["昴",2.52],["毕",6.28],["参",3.89],["井",9.13],["井",23.66],["柳",5.4],["星",5.98],["张",13.86],["翼",10.12],["轸",6.01],["角",2.54],["亢",4.98],["氐",11.05],["尾",1.48],["箕",.3]],ep=[0,7347,13568,18064,21460,23530,24287,23530,21460,18064,13367,7347,0,-7347,-13368,-18064,-21460,-23530,-24287,-23530,-21460,-18064,-12368,-7347,0];
let v=rd-R0[7],hd=v-v*(125-v)/1200,anchor=H0[7]+hd;
let result=[];for(let sign of [0,1]){let rows=obs.map(([s,v],i)=>{let x=m(i*Y/24+sign*ep[i]/F,C),b=sorted.filter(a=>a.v<=x).at(-1)||sorted.at(-1);let pred=[S[b.i],m(x-b.v,C)],err=m(x-(gen[S.indexOf(s)]+v)+C/2,C)-C/2;return {pred,err}});result.push({sign,rms:rms(rows.map(r=>r.err)),same:rows.filter((r,i)=>r.pred[0]===obs[i][0]).length,rows})}
let printed=[0,1].map(sign=>{let rows=obs.map(([s,v],i)=>{let x=m(anchor+i*Y/24+sign*ep[i]/F,hs),j=H0.findLastIndex(z=>z<=x),err=m(x-(H0[S.indexOf(s)]+v)+hs/2,hs)-hs/2;return {err,pred:S[j]}});return {sign,rms:rms(rows.map(r=>r.err)),same:rows.filter((r,i)=>r.pred===obs[i][0]).length}});
let x=ep.map((v,i)=>i*Y/24+v/F),boundaries=[["斗",12],["女",8],["危",16],["奎",5],["胃",7],["毕",12],["井",16],["柳",9],["张",17],["轸",12],["氐",5],["尾",10]];
let crossings=boundaries.map(([s,v],i)=>{let g=m(gen[S.indexOf(s)]+v,C),j=x.findIndex(a=>a>g)-1;if(j<0)j=23;let t=(j+(g-x[j])/(x[j+1]-x[j]))*Y/24;return {s,v,delta:t-i*Y/12,t}});
let phase=[N,N+1].map(n=>({n,p:Number(mod(BigInt(n)*12502n,386806502n))/1059000,d:Number(mod(BigInt(n)*3867940n,635400n))/10590}));
console.log(JSON.stringify({Y,C,p,rd,hd,q,phase,rs:sum(R),hs,quarters:sum(w.map(v=>Math.round(v*4)/4)),widthRms:rms(w.map((v,i)=>v-H[i])),w,result,printed,crossings},null,2));
if(Math.abs(sum(R)-C)>1e-8||Math.abs(sum(w)-C)>1e-8||result[1].same!==24||Math.abs(result[1].rms-.2769261)>1e-5||Math.abs(hs-362.0064)>1e-7||crossings.filter(v=>v.delta<0).length!==1)throw Error("GZ53 regression");
