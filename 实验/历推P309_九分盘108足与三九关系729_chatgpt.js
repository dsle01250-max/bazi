// P309 E1 finite exact tests; node this file
const order="婁胃昴畢觜參井鬼柳星張翼軫角亢氐房心尾箕斗女虛危室壁奎";
const raw=[["星",4,"張",4,"翼",1],["翼",3,"軫",4,"角",2],["角",2,"亢",4,"氐",3],["氐",1,"房",4,"心",4],["尾",4,"箕",4,"斗",1],["斗",3,"女",4,"虛",2],["虛",2,"危",4,"室",3],["室",1,"壁",4,"奎",4],["婁",4,"胃",4,"昴",1],["昴",3,"畢",4,"觜",2],["觜",2,"參",4,"井",3],["井",1,"鬼",4,"柳",4]];
const feet=raw.flatMap(x=>x.flatMap((a,j)=>j%2===0?Array(x[j+1]).fill(a):[]));
const pairs=new Map(),ds=new Map(),d1d9=new Set();
let varg=0,mat=0;
for(let q=0;q<108;q++){
  const s=Math.floor(q/9),r=q%9,i=Math.floor(q/4),p=q%4,g=i%9,d=(s+[0,8,4][s%3]+r)%12;
  if(d!==q%12||d!==(4*g+p)%12)throw Error("D9");
  const k=g+","+d;pairs.set(k,(pairs.get(k)||0)+1);ds.set(d,(ds.get(d)||0)+1);d1d9.add(s+","+d);varg+=+(s===d);mat+=+(feet[q]===order[Math.floor((q+36)/4)%27]);
}
const example="畢觜參井鬼柳星張翼軫角亢氐房心尾箕斗女虛危室壁奎婁胃昴";
if(Array.from({length:27},(_,d)=>order[(3+d)%27]).join("")!==example)throw Error("T1299 case");
const rel={};let agree=0,disagree=0,sameLord=0;
const n28=i=>i+(i>=21?1:0);
for(let a=0;a<27;a++)for(let b=0;b<27;b++){
  const d=(b-a+27)%27,r=d%9,t=r===0?["命","業","胎"][d/9]:"命榮衰安危成壞友親"[r];
  rel[t]=(rel[t]||0)+1;if(r===0)sameLord++;
  if((b%9-a%9+9)%9!==r||(b%9===a%9)!==(r===0))throw Error("mod");
  const e=(n28(b)-n28(a)+28)%28;if(e%9===r)agree++;else disagree++;
}
if(mat!==108||varg!==12||d1d9.size!==108||pairs.size!==36||[...pairs.values()].some(x=>x!==3)||[...ds.values()].some(x=>x!==9)||sameLord!==81||agree!==378||disagree!==351||["命","業","胎"].some(x=>rel[x]!==27)||[..."榮衰安危成壞友親"].some(x=>rel[x]!==81))throw Error("counts");
console.log({feet:mat,D9Each:[...ds.values()],D1D9:d1d9.size,VimD9:pairs.size,preimages:[...new Set(pairs.values())],varg,rel,agree,disagree,sameLord});
