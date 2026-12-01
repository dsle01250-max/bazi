function run(){
const m=(x,n)=>(x%n+n)%n, R=[0,12,24,37,49,61,74,86,98,111,123,136,148,160,173,185,197,210,222], J=[0,0,1,0,0,1,0,0,1,0,1,0,0,1,0,0,1,0,1];
const name=n=>"甲乙丙丁戊己庚辛壬癸"[m(n,10)]+"子丑寅卯辰巳午未申酉戌亥"[m(n,12)];
function jul(j){let c=j+32082,d=Math.floor((4*c+3)/1461),e=c-Math.floor(1461*d/4),z=Math.floor((5*e+2)/153);return [d-4800+Math.floor(z/10),z+3-12*Math.floor(z/10),e-Math.floor((153*z+2)/5)+1]}
const rows=[];for(let y=-247;y<=-190;y++){let A=1670+235*Math.floor((y+225)/19)+R[m(y+225,19)];if(y>=-201)A-=1496;const epoch=y>=-201?1633701:1589523;const N=A+10, j=epoch+1+Math.floor(N*27759/940);rows.push({y,bce:1-y,regnal:y>=-245&&y<=-209?y+246:null,j,solar:jul(j+3),d4:name(j+3+49),d5:name(j+4+49),rem:m(N*499,940)})}
const B=[1,3,5,7,10,12,14,17,19,21,24,26],A=[1,3,5,7,10,12,15,17,20,22,24,26],C=[1,3,5,8,10,12,15,17,19,22,24,26],P=[1,4,6,8,11,13,15,18,20,22,25,27];
const cand=[];for(let n=0;n<81;n++){let z=n,seq=[];for(let q=0;q<4;q++){let k=z%3;z=Math.floor(z/3);seq.push(...[0,1,2].map(j=>j===k?3:2))}let s=[1];for(let i=0;i<11;i++)s.push(s[i]+seq[i]);cand.push({seq,s,heart8:1+m(21-s[7],28),hitB:s.filter((v,i)=>B[i]===v).length,hitA:s.filter((v,i)=>A[i]===v).length,hitC:s.filter((v,i)=>C[i]===v).length,hitP:s.filter((v,i)=>P[i]===v).length})}
const xy=Array.from({length:420},(_,i)=>[i%60,i%28,i%7]);const union={stemBranchMansion:new Set(xy.map(r=>r.slice(0,2).join())).size,weekAdded:new Set(xy.map(r=>r.join())).size,byGanZhi: Array.from({length:60},(_,i)=>new Set(xy.filter(x=>x[0]===i).map(x=>x[1])).size),byMansion: Array.from({length:28},(_,i)=>new Set(xy.filter(x=>x[1]===i).map(x=>x[0])).size)};
const diffs=Object.fromEntries(Object.entries({A,B,C,P}).map(([k,s])=>[k,s.map((v,i)=>m(s[(i+1)%12]-v,28))]));
const bounds=Object.fromEntries(Object.entries({A,B,C,P}).map(([k,s])=>[k,[0,3,6,9].map(i=>s[i])]));
const siderows=Object.fromEntries(Object.entries({A,B,C,P}).map(([k,s])=>[k,[1,4,7,10].map(i=>({month:i+1,start:s[i],widths:[0,1,2].map(j=>diffs[k][(i+j)%12])}))]));
return {rows,cand,stats:{heart4:cand.filter(x=>x.heart8===4).length,heart5:cand.filter(x=>x.heart8===5).length,uniform:cand.filter(x=>[3,6,9].every(k=>x.seq.slice(k,k+3).join()===x.seq.slice(0,3).join())).map(x=>({seq:x.seq.slice(0,3),heart8:x.heart8,hitB:x.hitB})),bestB:Math.max(...cand.map(x=>x.hitB)),bestA:Math.max(...cand.map(x=>x.hitA)),bestC:Math.max(...cand.map(x=>x.hitC)),bestP:Math.max(...cand.map(x=>x.hitP))},union,diffs,bounds,siderows}}
console.log(JSON.stringify(run(),null,2));
