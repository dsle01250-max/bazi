// GZ04: core V8 computed in two calls; consolidated entry not independently run.
const rows=["虚室奎胃毕参鬼星翼角氐心","危壁娄昴觜井柳张轸亢房尾","室奎胃毕参鬼星翼角氐心箕","壁娄昴觜井柳张轸亢房尾斗","奎胃毕参鬼星翼角氐心箕牛","娄昴觜井柳张轸亢房尾斗女","胃毕参鬼星翼角氐心箕牛虚","昴觜井柳张轸亢房尾斗女危","毕参鬼星翼角氐心箕牛虚室","觜井柳张轸亢房尾斗女危壁","参鬼星翼角氐心箕牛虚室奎","井柳张轸亢房尾斗女危壁娄","鬼星翼角氐心箕牛虚室奎胃","柳张轸亢房尾斗女危壁娄昴","星翼角氐心箕牛虚室奎胃毕","张轸亢房尾斗女危壁娄昴觜","翼角氐心箕牛虚室奎胃毕参","轸亢房尾斗女危壁娄昴觜井","角氐心箕牛虚室奎胃毕参鬼","亢房尾斗女危壁娄昴觜井柳","氐心箕牛虚室奎胃毕参鬼星","房尾斗女危壁娄昴觜井柳张","心箕牛虚室奎胃毕参鬼星翼","尾斗女危壁娄昴觜井柳张轸","箕牛虚室奎胃毕参鬼星翼角","斗女危壁娄昴觜井柳张轸亢","牛虚室奎胃毕参鬼星翼角氐","女危壁娄昴觜井柳张轸亢房","虚室奎胃毕参鬼星翼角氐心","危壁娄昴觜井柳张轸亢房尾"];
const H=[..."角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸"],I=H.filter(x=>x!=="牛"),mod=(x,m)=>(x%m+m)%m;
const p=["星星星星张张张张翼","翼翼翼轸轸轸轸角角","角角亢亢亢亢氐氐氐","氐房房房房心心心心","尾尾尾尾箕箕箕箕斗","斗斗斗女女女女虚虚","虚虚危危危危室室室","室壁壁壁壁奎奎奎奎","娄娄娄娄胃胃胃胃昴","昴昴昴毕毕毕毕觜觜","觜觜参参参参井井井","井鬼鬼鬼鬼柳柳柳柳"];
const flat=p.join(""),ideal=[..."星张翼轸角亢氐房心尾箕斗女虚危室壁奎娄胃昴毕觜参井鬼柳"].map(x=>x.repeat(4)).join("");
const anchor=[..."翼角氐心箕女室娄昴觜鬼星"];
let m28=0,m27=0,byMonth=Array(12).fill(0),match15=0,offsets=[];for(let m=0;m<12;m++){match15+=+(rows[14][m]===anchor[m]);offsets.push(mod(H.indexOf(rows[14][m])-H.indexOf(anchor[m]),28));for(let d=0;d<30;d++){m28+=+(rows[d][m]===H[mod(10+2*m+d,28)]);const eq=rows[d][m]===I[mod(I.indexOf(anchor[m])+d-14,27)];m27+=+eq;byMonth[m]+=+eq}}
const map=(a)=>Object.fromEntries([...new Set(a)].sort().map(k=>[k,a.filter(x=>x===k).length]));
const dasha=[..."计金日月火罗木土水"],chinese=[..."木金土日月火水"],U=Array.from({length:108},(_,k)=>({k,sign:Math.floor(k/9),n:Math.floor(k/4),p:k%4,nav:k%12,lord:dasha[Math.floor(k/4)%9]}));
const c=(fields)=>{let o={};for(let u of U){let key=fields.map(x=>u[x]).join(":");o[key]=(o[key]||0)+1}return {distinct:Object.keys(o).length,hist:map(Object.values(o))}};
const compare=Array.from({length:27},(_,i)=>{let n=I[mod(I.indexOf("娄")+i,27)];return [n,chinese[H.indexOf(n)%7],dasha[i%9]]});
let phase=[];for(let s of [1,-1])for(let j=0;j<9;j++)phase.push(compare.filter((x,i)=>x[1]===dasha[mod(s*i+j,9)]).length);
const a=[...rows[0]],diff=(v,s)=>v.map((x,i)=>mod(s.indexOf(v[(i+1)%12])-s.indexOf(x),s.length));
const mat=Array.from({length:12},(_,k)=>{let n=0;for(let m=0;m<12;m++)for(let d=0;d<30;d++)n+=+(rows[d][(m+k)%12]===I[mod(I.indexOf(anchor[m])+d-14,27)]);return n});
let day=new Set(),duo=new Set(),tri=new Set();for(let t=0;t<3780;t++){day.add([t%60,t%27].join(":"));duo.add([t%60,t%9].join(":"));tri.add([t%420,t%27].join(":"))}
console.log(JSON.stringify({pLengths:p.map(x=>x.length),total:flat.length,idealExact:[...flat].filter((x,i)=>x===ideal[i]).length,counts:map([...flat]),split:[...new Set([...flat])].filter(x=>p.filter(r=>r.includes(x)).length===2),m28,m27,rotationMatches:mat,byMonth,match15,offsets,upperMonthSteps:diff(a,H),lowerMonthSteps:diff(anchor,I),navLord:c(["nav","lord"]),signLord:c(["sign","lord"]),signNav:c(["sign","nav"]),sameLords:compare.filter(x=>x[1]===x[2]),maxPhase:Math.max(...phase),phase,compare,cycle:{dashaYears:[7,20,6,10,7,18,16,19,17].reduce((a,b)=>a+b,0)},day27:day.size,day9:duo.size,day420_27:tri.size},null,2));
