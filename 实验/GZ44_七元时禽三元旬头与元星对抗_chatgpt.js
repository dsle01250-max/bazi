const mod=(x,m)=>((x%m)+m)%m,N=[..."角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸"],W=[..."日月火水木金土"],w=h=>mod(h-3,7),A=[..."火孛木金土月水炁计罗"];
const j0=Array.from({length:420},(_,i)=>i).find(i=>mod(i+49,60)===0&&mod(i+11,28)===10);
const u=j=>Math.floor(mod(j-j0,420)/60);
const fixed=(j,h)=>mod(10+12*w(mod(j+11,28))+h,28),rot=(j,h)=>mod(fixed(j,h)+12*u(j),28);
let counts={same:0,different:0},per=Array(7).fill(0),hist=Array.from({length:10},()=>Object.fromEntries(W.map(v=>[v,0]))),same=0;
for(let j=j0;j<j0+420;j++){let eq=fixed(j,0)===rot(j,0);counts[eq?"same":"different"]++;per[u(j)]+=Number(eq);let s=mod(j+49,10),v=W[w(mod(j+11,28))];hist[s][v]++;same+=Number(A[s]===v);}
const cyc=N.map((_,i)=>i).filter(i=>i!==8),adv=(i,k)=>cyc[mod(cyc.indexOf(i)+k,27)],all=[[6,17,27,10,20,2],[22,4,15,25,7,18],[0,11,21,3,14,24]].flat();
const edges=all.map((v,i)=>({from:N[v],to:N[all[(i+1)%18]],prediction:N[adv(v,10)],ok:adv(v,10)===all[(i+1)%18]}));
const j=2336118,p=2148701; // J from independent Swiss 1683 solstice calculation; p frozen GZ37
const out={j0,counts,per,hist,same,edges,cycle:{after180:N[adv(6,180)],after270:N[adv(6,270)],nextMiddle:N[adv(2,10)]},case1170:{yuan:u(p)+1,fixed:N[fixed(p,4)],rot:N[rot(p,4)],ming:["子","丑","寅","卯","辰","巳","午","未","申","酉","戌","亥"][mod(3-(9-1)+4,12)]},case1684:{year:N[mod(1684+14,28)],month1683named11:N[mod(12*1683+11+19,28)],month1684named11:N[mod(12*1684+11+19,28)],monthTianzheng1:N[mod(12*1684+1+19,28)],day:N[mod(j+11,28)],fixedHour:N[fixed(j,0)],rotHour:N[rot(j,0)],nextDayHour:N[fixed(j+1,0)]}};
if(j0!==251||counts.same!==60||same!==36||edges.filter(e=>e.ok).length!==17||out.case1170.fixed!=="鬼"||out.case1170.rot!=="毕"||out.case1684.day!=="尾")throw Error("regression");
console.log(JSON.stringify(out,null,2));