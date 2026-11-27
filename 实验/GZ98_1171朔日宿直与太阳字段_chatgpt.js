// GZ98: 1171 reconstructed almanac rows; exploratory solar-field semantics.
const mod=(a,b)=>(a%b+b)%b,rad=Math.PI/180;
function jul(y,m,d){let a=Math.floor((14-m)/12),Y=y+4800-a,M=m+12*a-3;return d+Math.floor((153*M+2)/5)+365*Y+Math.floor(Y/4)-32083}
const names="角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸",stems="甲乙丙丁戊己庚辛壬癸",branches="子丑寅卯辰巳午未申酉戌亥",g=x=>stems[mod(x,10)]+branches[mod(x,12)];
let j=jul(1171,10,31)-118;const months=[30,29,29,30,29,30,29];const arr=months.map((L,i)=>{let row={month:i+6,J:j,day:g(j+49),lodge:names[mod(j+11,28)],weekday:mod(j+1,7)};j+=L;return row});
function sun(j){let T=(j-2451545)/36525,L=mod(280.46646+36000.76983*T+.0003032*T*T,360),M=mod(357.52911+35999.05029*T-.0001537*T*T,360),C=(1.914602-.004817*T-.000014*T*T)*Math.sin(M*rad)+(.019993-.000101*T)*Math.sin(2*M*rad)+.000289*Math.sin(3*M*rad);return mod(L+C,360)}
const data=[[18,6,12],[16,5,12],[20,4,14],[23,3,15],[22,2,16],[20,1,16],[17,0,17]];
const rows=data.map(([day,h,q],i)=>{let {month,J}=arr[i],target=120+30*i,jd=J+day-1-.5+(h*2-8)/24,longitude=sun(jd);return{month,day,h,longitude,delta:mod(longitude-target+180,360)-180,gap:day-q,palaceCandidate:mod(12-month,12)===h}});
const mean=rows.reduce((s,r)=>s+r.delta,0)/rows.length,train=rows.slice(0,4).reduce((s,r)=>s+r.delta,0)/4,rmse=(r,o)=>Math.sqrt(r.reduce((s,x)=>s+(x.delta-o)**2,0)/r.length);
if(arr.map(r=>r.day).join()!=="甲辰,甲戌,癸卯,壬申,壬寅,辛未,辛丑"||arr.slice(1).map(r=>r.lodge).join()!=="参,井,鬼,星,张,轸"||!rows.every(r=>r.palaceCandidate))throw Error("GZ98");
console.log(JSON.stringify({arr,rows,mean,rmse0:rmse(rows,0),rmseFit:rmse(rows,mean),train,holdoutRmse:rmse(rows.slice(4),train)},null,2));