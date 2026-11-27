function run(){
const mod=(x,n)=>(x%n+n)%n,X="角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸",Z=X.replace("牛",""),full="翼角氐心箕女室娄昴觜鬼星";
const raw=["虚室奎胃毕参鬼星翼角氐心","危壁娄昴觜井柳张轸亢房尾","室奎胃毕参鬼星翼角氐心箕","壁娄昴觜井柳张轸亢房尾斗","奎胃毕参鬼星翼角氐心箕牛","娄昴觜井柳张轸亢房尾斗女","胃毕参鬼星翼角氐心箕牛虚","昴觜井柳张轸亢房尾斗女危","毕参鬼星翼角氐心箕牛虚室","觜井柳张轸亢房尾斗女危壁","参鬼星翼角氐心箕牛虚室奎","井柳张轸亢房尾斗女危壁娄","鬼星翼角氐心箕牛虚室奎胃","柳张轸亢房尾斗女危壁娄昴","星翼角氐心箕牛虚室奎胃毕","张轸亢房尾斗女危壁娄昴觜","翼角氐心箕牛虚室奎胃毕参","轸亢房尾斗女危壁娄昴觜井","角氐心箕牛虚室奎胃毕参鬼","亢房尾斗女危壁娄昴觜井柳","氐心箕牛虚室奎胃毕参鬼星","房尾斗女危壁娄昴觜井柳张","心箕牛虚室奎胃毕参鬼星翼","尾斗女危壁娄昴觜井柳张轸","箕牛虚室奎胃毕参鬼星翼角","斗女危壁娄昴觜井柳张轸亢","牛虚室奎胃毕参鬼星翼角氐","女危壁娄昴觜井柳张轸亢房","虚室奎胃毕参鬼星翼角氐心","危壁娄昴觜井柳张轸亢房尾"];
const a28=(m,d)=>X[mod(10+2*(m-1)+d-1,28)],a27=(m,d)=>Z[mod(Z.indexOf(full[m-1])+d-15,27)];
let table=0,match=0,formula27=0;for(let m=1;m<=12;m++)for(let d=1;d<=30;d++){table+=+(raw[d-1][m-1]===a28(m,d));match+=+(a28(m,d)===a27(m,d));formula27+=+(a27(m,d)===Z[mod(Z.indexOf(full[m-1])+d+13-1,27)])}
const jdn=(y,m,d,g)=>{let a=Math.floor((14-m)/12),Y=y+4800-a,M=m+12*a-3;return d+Math.floor((153*M+2)/5)+365*Y+Math.floor(Y/4)+(g?-Math.floor(Y/100)+Math.floor(Y/400)-32045:-32083)};
const dates=[false,true].map(g=>{let j=jdn(930,10,3,g);let i=mod(j+49,60);return {calendar:g?"Gregorian":"Julian",j,weekday:"一二三四五六日"[mod(j,7)],day:"甲乙丙丁戊己庚辛壬癸"[i%10]+"子丑寅卯辰巳午未申酉戌亥"[i%12],candidate28:X[mod(j+11,28)]}});
let D=new Map(),G=new Map(),joint=new Map(),three=new Set(),with27=new Set(),crt=0,dayWeek=new Set();for(let d=0;d<420;d++){let g=d%60,x=d%28,w=d%7;if(!D.has(g))D.set(g,new Set());D.get(g).add(x);if(!G.has(x))G.set(x,new Set());G.get(x).add(g);joint.set(g+","+x,d);three.add(g+","+x+","+w);dayWeek.add(g+","+w);crt+=+(g+60*mod((x-g)/4,7)===d)}for(let d=0;d<3780;d++)with27.add(d%60+","+d%28+","+d%27);
const branchMap=["氐房心","尾箕","斗牛","女虚危","室壁","奎娄","胃昴毕","觜参","井鬼","柳星张","翼轸","角亢"],groups="卯寅丑子亥戌酉申未午巳辰";
let palace=x=>groups[branchMap.findIndex(v=>v.includes(x))];
let boundaries=[];for(let m=1;m<=12;m++){let next=m%12+1;for(let L of [29,30])boundaries.push({m,L,delta28:mod(X.indexOf(a28(next,1))-X.indexOf(a28(m,L)),28),delta27:mod(Z.indexOf(a27(next,1))-Z.indexOf(a27(m,L)),27)})}
return {table,match,formula27,dates,period:{joint:joint.size,triple:three.size,dayWeek:dayWeek.size,crt,perDay:[...new Set([...D.values()].map(s=>s.size))],perLodge:[...new Set([...G.values()].map(s=>s.size))],with27:with27.size,sevenOrigins:Array.from({length:7},(_,i)=>X[mod(10+60*i,28)]).join("")},p4071:{table28:a28(9,9),table27:a27(9,9),palace28:palace(a28(9,9)),palace27:palace(a27(9,9)),observed:palace("房"),actualMoonReported:palace("女"),alternativeReported:palace("翼")},boundaries,phase:"X+11 modern candidate only"};
}
console.log(JSON.stringify(run(),null,2));
