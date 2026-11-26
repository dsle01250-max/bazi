// GZ08 numerical core executed in V8 blocks; saved consolidated CLI not independently run.
const mod=(x,m)=>(x%m+m)%m,st=[..."甲乙丙丁戊己庚辛壬癸"],br=[..."子丑寅卯辰巳午未申酉戌亥"],A=[..."火孛木金土月水炁计罗"],P=[..."木金火水土月日"],ng=[6,2,8,7,1,9,3,4,6,2],nb=[3,4,1,9,8,7,3,4,1,9,8,7],K=b=>1+Math.min(b,12-b);
const V1=["廉破武阳","机梁紫月","同机昌廉","月同机巨","贪月弼机","武贪梁曲","阳武月同","巨阳曲昌","梁紫府武","破巨月贪"].map(x=>[...x]);const V2=V1.map(x=>x.slice());V2[6]=[..."阳武同相"];
const stat=xs=>{let m={};for(let x of xs)m[x]=(m[x]||0)+1;return {distinct:Object.keys(m).length,hist:Object.values(m).reduce((o,n)=>(o[n]=(o[n]||0)+1,o),{})}};
const Q=Array.from({length:60},(_,q)=>[q,ng[q%10],nb[q%12]]),nine=Array.from({length:12},(_,b)=>[br[b],nb[b],K(b)]);
const variantsStats=[V1,V2].map(V=>{
 let best=[],max=-1;for(let c=1;c<9;c++)for(let j=1;j<9;j++)if(c!==j){
 let r=[0,9,c,j],pairs={};
 for(let y=0;y<10;y++)for(let k=0;k<4;k++){const z=V[y][k],a=mod(y+r[k],10);(pairs[z]??=Array(10).fill(0))[a]++}
 let score=Object.values(pairs).reduce((s,v)=>s+Math.max(...v),0);
 if(score>max){max=score;best=[]}if(score===max)best.push([c,j])
 }
 let cross=[];for(let i=0;i<10;i++)for(let j=0;j<10;j++)if(V[i][0]===V[j][1])cross.push({star:V[i][0],lu:st[i],quan:st[j],neededOffset:mod(i-j,10),ok:mod(i-j,10)===9});
 return {columns:[0,1,2,3].map(k=>stat(V.map(r=>r[k]))),union:stat(V.flat()),best,max,cross,ketuRoles:Array.from({length:10},(_,y)=>mod(8-y,10)),ketuTarget:V.map(r=>r[3])}
});
const base={乾:[0,1,0],坤:[1,-1,7],震:[6,1,0],巽:[7,-1,1],坎:[4,1,2],离:[5,-1,3],艮:[2,1,4],兑:[3,-1,5]};
const yao=Object.entries(base).flatMap(([g,[s,d,b]])=>Array.from({length:6},(_,i)=>{let stem=(g==="乾"||g==="坤")&&i>=3?s+8:s;let bb=mod(b+d*2*i,12);return {g,i:i+1,n:st[stem]+br[bb],b:bb,stem}}));
const rows=st.map((s,i)=>({s,palace:ng[i],pred:P[ng[i]-1]||null,target:A[i]}));
const collision=[];for(let i=0;i<12;i++)for(let j=i+1;j<12;j++)if(nb[i]===nb[j]&&K(i)===K(j))collision.push(br[i]+br[j]);
let luQuanOffsets=[];for(let r=0;r<10;r++)luQuanOffsets.push(V1.filter((row,y)=>row[0]===V1[mod(y-r,10)][1]).length);
console.log(JSON.stringify({nine,branchJoint:stat(nine.map(x=>x.slice(1).join(":"))),stemBranch:stat(Q.map(x=>x.slice(1).join(":"))),stemK:stat(Q.map(([q,g,b])=>[g,K(q%12)].join(":"))),stemMatch:Q.filter(([q,g,b])=>g===b).map(([q])=>st[q%10]+br[q%12]),yao:stat(yao.map(x=>x.n)),missing:Q.filter(([q])=>!yao.some(x=>x.n===st[q%10]+br[q%12])).map(([q])=>st[q%10]+br[q%12]),variantsStats,rows,known:rows.filter(x=>x.pred).length,matches:rows.filter(x=>x.pred===x.target).length,opposite:nb.every((x,i)=>x===nb[(i+6)%12]),collision,luQuanOffsets},null,2));
