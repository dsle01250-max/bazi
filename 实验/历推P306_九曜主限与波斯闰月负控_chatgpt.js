// P306 E1 formal tests. node this file.
const w=[7,20,6,10,7,18,16,19,17],sum=a=>a.reduce((x,y)=>x+y,0),bounds=w.map((_,i)=>sum(w.slice(0,i))),hist=Array.from({length:10},(_,r)=>bounds.filter(b=>b%10===r).length);
let n=0;for(let i=0;i<9;i++){if(sum(w.map(j=>w[i]*j))!==120*w[i])throw Error("row");for(let j=0;j<9;j++){if(w[i]*w[j]!==w[j]*w[i])throw Error("sym");n++}}
const names=["Sun","Venus","Mercury","Moon","Saturn","Jupiter","Mars","Rahu","Ketu"],v=[10,8,13,9,11,12,7,3,2],night=[3,4,5,6,0,1,2,7,8],alt=[3,4,5,6,7,8,0,1,2];const seq=o=>o.flatMap(i=>Array(v[i]).fill(names[i]));let a=seq(night),b=seq(alt),same=a.filter((x,i)=>x===b[i]).length;
let m=[0,0];for(let d=0;d<59;d++){let g=Math.floor(d/28);if(g===(d<30?0:1))m[0]++;if(g===0)m[1]++}
let freq=Array(9).fill(0);for(let i=0;i<27;i++)freq[i%9]++;
if(sum(w)!==120||Math.max(...hist)!==3||n!==81||sum(v)!==75||same!==55||m[0]!==54||m[1]!==28||freq.some(x=>x!==3))throw Error("counts");
console.log({sum:sum(w),bounds,hist,max:Math.max(...hist),sub:n,firdaria:sum(v),nightSame:same,nightDiff:75-same,monthMatches:m,freq});