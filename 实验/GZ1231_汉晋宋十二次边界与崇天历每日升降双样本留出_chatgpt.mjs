function run(){
const names="星纪 玄枵 娵訾 降娄 大梁 实沈 鹑首 鹑火 鹑尾 寿星 大火 析木".split(" ");
const N="斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸角亢氐房心尾箕".split("");
const han=[["斗",12],["女",8],["危",16],["奎",5],["胃",7],["毕",12],["井",16],["柳",9],["张",18],["轸",12],["氐",5],["尾",10]];
const jin=[["斗",12],["女",8],["危",16],["奎",5],["胃",7],["毕",12],["井",16],["柳",9],["张",17],["轸",12],["氐",5],["尾",10]];
const song=[["斗",12],["女",8],["危",16],["奎",5],["胃",7],["毕",12],["井",16],["柳",9],["张",17],["轸",12],["氐",5],["尾",10]];
const fei=[["斗",10],["女",6],["危",14],["奎",2],["娄",10],["毕",9],["井",12],["柳",5],["张",13],["轸",7],["氐",11],["尾",9]];
const cai=[["斗",6],["女",10],["危",10],["奎",8],["胃",1],["毕",6],["井",10],["柳",3],["张",12],["轸",6],["亢",8],["尾",4]];
const R=[26,8,12,10,17,16,9,16,12,14,11,16,2,9,33,4,15,7,18,18,17,12,9,15,5,5,18,11];
const sum=x=>x.reduce((s,v)=>s+v,0),cum=R.map((_,i)=>sum(R.slice(0,i))),W=sum(R),mod=(x,m)=>(x%m+m)%m;
const compare=(arr)=>arr.map(([n,d],i)=>({name:names[i],mansion:n,offset:d,same:n===song[i][0]&&d===song[i][1],deltaHanGrid:cum[N.indexOf(n)]+d-cum[N.indexOf(song[i][0])]-song[i][1]}));
const comparisons={han:compare(han),jin:compare(jin),fei:compare(fei),cai:compare(cai)};
const D=10590,Q=3867940/D/24,frac=20.60434372049103%1;
function seg(s0,s1,phase,dist,tmax){let m=s0*32/487,delta=(s0-s1)*32/487,daydiff=delta*32/487,first=m+delta/2-daydiff/2,rate=k=>1+(first-k*daydiff)/10000;let t=0,x=0,hit=null,steps=[];while(t<tmax-1e-12){let k=Math.floor(phase+t+1e-9),dt=Math.min(k+1-phase-t,tmax-t);if(dt<=0)throw Error("dt");let v=rate(k);if(hit===null&&x+v*dt>=dist)hit=t+(dist-x)/v;steps.push({k,v,dt});x+=v*dt;t+=dt}return {phase,first,daydiff,hit,x,steps};}
const winter=seg(7347,6021,frac,5.74,6),rain=seg(3396,2070,(frac+3*Q)%1,15.03,Q);rain.delay=rain.hit-Q;rain.res=.97+rain.x-16.53;
const sens=[0,.5,.99].map(p=>({p,w:seg(7347,6021,p,5.74,6).hit,r:seg(3396,2070,p,15.03,Q).hit-Q}));
const checks={han11:comparisons.han.filter(x=>x.same).length===11,jin12:comparisons.jin.every(x=>x.same),feiDifferent:comparisons.fei.every(x=>!x.same),caiDifferent:comparisons.cai.every(x=>!x.same),han365:W===365,winter6:Math.ceil(winter.hit)===6,rainBefore:rain.delay<-.5,rainHoldout:Math.abs(rain.res)<.005,phaseRobust:sens.every(x=>x.w>5&&x.w<6&&x.r<0)};
if(!Object.values(checks).every(Boolean))throw Error(JSON.stringify(checks));
return {scope:"Han/Jin/Song electronic source comparison, numeric address only. Fei/Cai differences on common Han integer grid conditional, not physical coordinates. Daily solar rates reconstructed by unrounded 32/487 recurrence, piecewise constant per civil day; first midnight phase inherited from GZ1230 candidate not independently verified. Both anchors from Shen Ding Jing, rainwater held out from local Lichun anchor. No absolute historical date or original edition verification.",comparisons,W,Q,frac,winter,rain,sens,checks};
}
console.log(JSON.stringify(run(),null,2));
