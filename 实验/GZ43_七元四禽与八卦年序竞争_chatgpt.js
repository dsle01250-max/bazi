const names=[..."角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸"],mod=(x,m)=>((x%m)+m)%m,wy=[..."日月火水木金土"],w=h=>mod(h-3,7),M=[0,12,24,8,20,4,16],T=[10,22,6,18,2,14,26];
const hy=Y=>mod(Y+14,28),hd=J=>mod(J+11,28),hm=(Y,m)=>mod(M[w(hy(Y))]+m-1,28),ht=(J,h)=>mod(T[w(hd(J))]+h,28);
const anchors=[[1129,"柳"],[1133,"轸"],[1504,"箕"],[1564,"虚"],[1567,"壁"],[1573,"觜"],[1579,"张"],[1597,"娄"],[1609,"轸"],[1684,"毕"]];
const out={anchors:anchors.map(([y,ref])=>({y,ref,result:names[hy(y)],match:ref===names[hy(y)]})),predYears:[1170,1171].map(y=>names[hy(y)]),baseM:M.map(i=>names[i]),baseT:T.map(i=>names[i]),affine:M.every((x,i)=>x===mod(12*i,28))&&T.every((x,i)=>x===mod(10+12*i,28))};
let y=1170,J=2148701;out.case=[hy(y),hm(y,9),hd(J),ht(J,4)].map(i=>names[i]+wy[w(i)]);
let monthEq=0,hourEq=0,same60=0,setsM=new Map(),setsT=new Map();
for(let i=0;i<420;i++){
same60+=Number(hy(i)===hy(i+60));
for(let a=0;a<12;a++){
const mm=hm(i,a+1),tt=ht(i,a);monthEq+=Number(mm===mod(12*i+a+20,28));hourEq+=Number(tt===mod(12*i+a+22,28));
for(const [map,v] of [[setsM,mm],[setsT,tt]]){const k=i%60+":"+a;if(!map.has(k))map.set(k,new Set());map.get(k).add(v)}
}}
out.count={monthEq,hourEq,same60,mPossibilities:[...new Set([...setsM.values()].map(s=>s.size))],tPossibilities:[...new Set([...setsT.values()].map(s=>s.size))]};
const seqs=[["后天方位顺序",[..."坎艮震巽离坤兑乾"]],["先天数序",[..."乾兑离震巽坎艮坤"]],["先天方位顺序",[..."坤震离兑乾巽坎艮"]]];
out.trigrams=seqs.flatMap(([key,s])=>[1,-1].map(d=>({key,d,fit:s[mod(s.indexOf("乾")+4*d,8)]==="巽",pred:[1170,1171].map(y=>s[mod(s.indexOf("乾")+(y-1129)*d,8)])})));
out.nine=[1,-1].map(d=>mod(6-1+4*d,9)+1);
out.leap1170=[5,5,6,7,8,9].map((m,i)=>({m,isLeap:i===1,repeat:names[hm(1170,m)],continuous:names[mod(hm(1170,5)+i,28)]}));
out.exampleHour=names[mod(T[w(0)],28)];
out.lcm={base:420,with8:840,with9:1260,with3:1260};
if(!out.affine||monthEq!==5040||hourEq!==5040||same60!==0||out.case.join("")!=="牛金室火参水鬼金"||out.anchors.some(a=>!a.match)||out.exampleHour!=="氐")throw Error("regression");
console.log(JSON.stringify(out,null,2));