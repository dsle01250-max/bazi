// GZ93: coordinate model comparison, not an ephemeris
const names="斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸角亢氐房心尾箕".split("");
const old=[94,30,45,40,71,69,39,70,51,59,44,65,4,37,120,11,57,27,75,77,75,52,38,63,23,16,68,41], newer=old.slice();newer[24]=20;newer[25]=19;
const P=365.25,sum=a=>a.reduce((s,x)=>s+x,0),bounds=a=>a.map((_,i)=>sum(a.slice(0,i))/4),b=bounds(old),c=bounds(newer);
const locate=(x,bd)=>{x=(x%P+P)%P;return bd.findLastIndex(y=>y<=x)};
let n=0,agree=0,uniform=0,shift=0,altshift=0;const delta=2.627751146986032;
for(let j=0;j<1461;j++){let x=(j+.5)/4,l=locate(x,b);n++;agree+=l===locate(x,c);uniform+=l===Math.floor(x/P*28);shift+=l!==locate(x+delta,b);altshift+=locate(x,c)!==locate(x+delta,c)}
const result={sumOld:sum(old)/4,sumNew:sum(newer)/4,groups:[0,7,14,21].map(i=>sum(old.slice(i,i+7))/4),n,agree,uniform,shift,altshift,heartBoundary:[b[25],c[25]],bounds:names.map((s,i)=>[s,b[i],old[i]/4,c[i],newer[i]/4]),quarters:[1,2,3,4].map(k=>{let q=6701279/(80*3040)*k/4;return {day:Math.floor(q)+1,fraction:(q%1)*3040}})};
if(result.sumOld!==P||result.sumNew!==P||agree!==1458||uniform!==676||shift!==301||altshift!==301)throw Error("GZ93 regression");
console.log(JSON.stringify(result,null,2));