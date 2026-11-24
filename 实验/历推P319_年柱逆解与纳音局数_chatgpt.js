// P319 reproducible year decoding
console.log(JSON.stringify((function run(){
 const mod=(x,n)=>(x%n+n)%n, check=(x,s)=>{if(!x)throw Error(s)};
 const lu=[2,3,5,6,5,6,8,9,11,0],kui=[0,1,2,2,0,1,0,3,4,4],na=[4,6,3,5,4,6,2,5,4,3,2,5,6,3,2,4,6,3,5,4,6,2,5,4,3,2,5,6,3,2],trine=[2,11,8,5];
 const records=[];for(let i=0;i<60;i++){let y=i%10,b=i%12;records.push({i,y,b,lu:lu[y],kui:kui[y],pc:y%5,hong:mod(3-b,12),xi:mod(9-b,12),ma:trine[b%4],shen:b%6,xun:Math.floor(i/10)});}
 function stat(keys){let a=new Map();for(let r of records){let k=keys.map(x=>r[x]).join(',');a.set(k,(a.get(k)||0)+1)}let h={};for(let v of a.values())h[v]=(h[v]||0)+1;return {groups:a.size,hist:h}}
 let results={};for(let keys of [['lu'],['lu','hong'],['lu','pc','hong'],['lu','kui','hong'],['pc','hong'],['ma','shen'],['xun','hong'],['xun','y'],['xun','lu'],['xun','pc'],['xun','lu','ma'],['xun','lu','shen']])results[keys.join('+')]=stat(keys);
 const groupTables=[];for(let b=0;b<12;b++){let v=[];for(let y=0;y<5;y++){let s=mod(2*y+2+mod(b-2,12),10),i=records.find(x=>x.y===s&&x.b===b).i;v.push(na[Math.floor(i/2)])}check(new Set(v).size===5,'ju bijection');groupTables.push(v)}
 check(results['lu+hong'].groups===48&&results['lu+pc+hong'].groups===60&&results['lu+kui+hong'].groups===60&&results['pc+hong'].groups===60,'year resolution');
 check(results['ma+shen'].groups===12,'branch CRT');
 let ycount=0;for(let i=0;i<60;i++)for(let b=0;b<12;b++){let y=i%10,s=mod(2*(y%5)+2+mod(b-2,12),10),g=mod((s-2-mod(b-2,12))/2,5);check(g===y%5,'stem');check(mod(g+5*mod(i%12-g,2),10)===y,'parity');ycount++;}
 const jdn=(y,m,d)=>{let a=Math.floor((14-m)/12),Y=y+4800-a,M=m+12*a-3;return d+Math.floor((153*M+2)/5)+365*Y+Math.floor(Y/4)-Math.floor(Y/100)+Math.floor(Y/400)-32045};
 const dates=[[1925,1,24],[1985,2,20],[1925,4,23],[1985,5,20]].map(a=>{let j=jdn(...a);return {date:a.join('-'),jdn:j,day:mod(j+49,60)}});
 return {results,groupTables,ycount,dates,delta:dates[3].jdn-dates[2].jdn};
})(),null,2));
