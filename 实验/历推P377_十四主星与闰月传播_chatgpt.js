const mod=(x,m=12)=>((x%m)+m)%m;
const branches=[..."子丑寅卯辰巳午未申酉戌亥"];
const names=["紫微","天机","太阳","武曲","天同","廉贞","天府","太阴","贪狼","巨门","天相","天梁","七杀","破军"];
const a=[0,-1,-3,-4,-5,-8],b=[0,1,2,3,4,5,6,10];
const chart=z=>[...a.map(x=>mod(z+x)),...b.map(x=>mod(4-z+x))];
const N=q=>"金火木水土"[Math.floor(mod(4*Math.floor(mod(q,30)/2),15)/3)];
const bureau={水:2,木:3,金:4,土:5,火:6},B=(y,m)=>bureau[N(Array.from({length:60},(_,i)=>i).find(q=>q%10===mod(2*y+2+mod(m-2),10)&&q%12===m))];
const Z=(k,d)=>{let c=Math.ceil(d/k),r=k*c-d;return mod(1+c+(r%2?-r:r))};
let configs=[],samePairs={},patterns=new Set(),rot=new Set();
for(let z=0;z<12;z++){let c=chart(z),n=Array.from({length:12},(_,i)=>c.filter(x=>x===i).length);let sig=c.map(x=>mod(x-z)).join();rot.add(sig);patterns.add(c.join());for(let i=0;i<14;i++)for(let j=i+1;j<14;j++)if(c[i]===c[j]){let p=names[i]+"+"+names[j];samePairs[p]=(samePairs[p]||0)+1;}configs.push({z:branches[z],f:branches[c[6]],with:names.filter((s,i)=>i>0&&c[i]===z),opposite:names.filter((s,i)=>c[i]===mod(z+6)),empty:n.filter(x=>x===0).length,doubles:n.filter(x=>x===2).length,max:Math.max(...n),n});}
const cmp=(p,q)=>{let stats={cases:0,bureau:0,absoluteAny:0,roleAny:0,absoluteChanged:0,roleChanged:0,absHist:{},roleHist:{},roleStar:Array(14).fill(0),absStar:Array(14).fill(0)};for(let h=0;h<12;h++)for(let d=1;d<=29;d++){let M=m=>mod(m+1-h),ma=M(p(d)),mb=M(q(d)),ka=B(3,ma),kb=B(3,mb),ca=chart(Z(ka,d)),cb=chart(Z(kb,d));let x=0,y=0;for(let j=0;j<14;j++){let abs=+(ca[j]!==cb[j]),rel=+(mod(ma-ca[j])!==mod(mb-cb[j]));x+=abs;y+=rel;stats.absStar[j]+=abs;stats.roleStar[j]+=rel;}stats.cases++;stats.bureau+=ka!==kb;stats.absoluteAny+=x>0;stats.roleAny+=y>0;stats.absoluteChanged+=x;stats.roleChanged+=y;stats.absHist[x]=(stats.absHist[x]||0)+1;stats.roleHist[y]=(stats.roleHist[y]||0)+1;}return stats};
let occ=new Set(),classes=new Map();for(let z=0;z<12;z++)for(let m=0;m<12;m++){let c=chart(z).map(x=>mod(m-x)).join();occ.add(c);let v=classes.get(c)||[];v.push([z,m]);classes.set(c,v);}
let accessibility=new Set();for(let y=0;y<10;y++)for(let m=1;m<=12;m++)for(let d=1;d<=30;d++)for(let h=0;h<12;h++){let p=mod(m+1-h);accessibility.add(Z(B(y,p),d)+","+p)}
console.log(JSON.stringify({configs,patterns:patterns.size,rot:rot.size,samePairs,relative:occ.size,classSizes:[...new Set([...classes.values()].map(x=>x.length))],accessibility:accessibility.size,comparisons:[cmp(()=>6,()=>7),cmp(()=>6,d=>d>=16?7:6),cmp(d=>d>=16?7:6,()=>7)]},null,2));