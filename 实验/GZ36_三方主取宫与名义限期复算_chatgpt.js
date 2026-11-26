const T=["土水木","金月火","日木土","金火月"],dur={日:28,月:24,水:24,金:26,火:28,木:30,土:26},mod=(x,m)=>((x%m)+m)%m;
const tri=(b,n)=>{const t=T[mod(b,4)];return n?t[1]+t[0]+t[2]:t};
let pairs=[0,0],hours=Array.from({length:12},()=>[0,0]),states=[];
for(let s=0;s<12;s++)for(let m=0;m<12;m++)for(let n=0;n<2;n++)pairs[Number(tri(s,n)!==tri(m,n))]++;
// n=1 is algebraic negative control, not a lunar ascendant rule.
for(let s=0;s<12;s++)for(let h=0;h<12;h++)for(let n=0;n<2;n++)hours[h][Number(tri(s,n)!==tri(s+3-h,n))]++;
for(let b=0;b<4;b++)for(let n=0;n<2;n++){let t=tri(b,n),d=[...t].map(p=>dur[p]);states.push({b,n,t,d,total:d.reduce((a,b)=>a+b,0)})}
let x={pairs,hours,states,liang:{sun:3,h:4,M:mod(3+3-4,12),lum:tri(3,0),fate:tri(2,0),equal:[25,25,25],bamboo:[...tri(2,0)].map(x=>dur[x])},song:{M:1,h:3,night:tri(1,1),day:tri(1,0)},example:{solar:28,jupiter:30,saturn:26,total:84,starts:[2,33,65],ends:[29,62,90],idle:[30,31,32,63,64]}};
if(pairs.join()!= "72,216"||x.liang.M!==2||x.liang.lum!=="金火月"||x.liang.fate!=="日木土"||x.song.night!=="月金火")throw Error("regression");
console.log(JSON.stringify(x,null,2));