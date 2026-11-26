// GZ52 Node-compatible; frozen GZ49 and GZ50 constants
const m=(n,d)=>(n%d+d)%d,S="角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸",B="子丑寅卯辰巳午未申酉戌亥",P=[4,4,3,3,3,2,2,1,1,0,0,0,11,11,10,10,9,9,9,8,8,7,7,6,6,6,5,5];
const boundary=[["轸",12,4],["氐",5,3],["尾",10,2],["斗",12,1],["女",8,0],["危",16,11],["奎",5,10],["胃",7,9],["毕",12,8],["井",16,7],["柳",9,6],["张",17,5]].map(([s,d,b])=>({s:S.indexOf(s),d,b})).sort((a,b)=>a.s-b.s);
const classify=(s,d)=>{let a=boundary.filter(x=>x.s<s||(x.s===s&&x.d<=d));return (a.at(-1)||boundary.at(-1)).b};
const terms=[["冬至","斗",626],["小寒","斗",2222],["大寒","女",677],["立春","危",97],["雨水","危",1653],["惊蛰","室",1420],["春分","奎",250],["清明","娄",40],["谷雨","胃",240],["立夏","昴",252],["小满","毕",628],["芒种","参",389],["夏至","井",913],["小暑","井",2366],["大暑","柳",540],["立秋","星",598],["处暑","张",1386],["白露","翼",1012],["秋分","轸",601],["寒露","角",254],["霜降","亢",498],["立冬","氐",1105],["小雪","尾",148],["大雪","箕",30]];
const out=terms.map(([name,s,d],i)=>{let b=classify(S.indexOf(s),d/100),p=P[S.indexOf(s)],q=m(1-Math.floor(i/2),12);return {name,s,d,actual:B[b],fixed:B[p],qi:B[q],same:b===p,qsame:b===q}});
const F=(a,b)=>m(2*b-a,28);let cases=[[10,24,10],[25,2,7],[25,3,9],[25,4,11]].map(([g,t,e])=>({g:S[g],t:S[t],pred:S[F(g,t)],expected:S[e],cancel:S[g]}));
let live=(t,h,A)=>{let a=A[m(t-3,7)],d=m(t-a,28),b=m(2-d,12),e=m(h-b,12);return m(t+e,28)};
let head=[18,5,14,2,10,8,6],headM=[18,5,14,2,10,8,26],direct=(t,h,A)=>m(A[m(t-3,7)]+m(h-2,12),28);
let match=0,match2=0,hd=0;for(let t=0;t<28;t++)for(let h=0;h<12;h++){match+=direct(t,h,head)===live(t,h,head);match2+=direct(t,h,headM)===live(t,h,head);hd+=direct(t,h,head)===direct(t,h,headM)}
const result={cases,out,fixed:out.filter(x=>x.same).length,qi:out.filter(x=>x.qsame).length,mid:out.filter((x,i)=>i%2===0&&x.qsame).length,match,match2,hd,active:{ming:S[direct(10,6,headM)],rong:S[live(2,0,head)],rongDirect:S[direct(2,0,headM)],fourWingMing:S[live(24,6,head)]}};
console.log(JSON.stringify(result,null,2));
if(result.fixed!==16||result.qi!==13||result.mid!==1||match!==42||match2!==44||hd!==288||cases.some(x=>x.pred!==x.expected)||cases.filter(x=>x.cancel===x.expected).length!==1||result.active.ming!=="鬼"||result.active.rong!=="室")throw Error("GZ52 regression");
