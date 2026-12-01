function run(){
 const mod=(x,n)=>(x%n+n)%n,N="室 壁 奎 娄 胃 昴 毕 觜 参 井 鬼 柳 星 张 翼 轸 角 亢 氐 房 心 尾 箕 斗 牛 女 虚 危".split(" "),B="子丑寅卯辰巳午未申酉戌亥",S="甲乙丙丁戊己庚辛壬癸",gz=n=>S[mod(n,10)]+B[mod(n,12)],id=x=>Array.from({length:60},(_,i)=>i).find(i=>gz(i)===x);
 const range=(a,b)=>Array.from({length:mod(id(b)-id(a),60)+1},(_,i)=>gz(id(a)+i));
 // GZ412 independent smallRows and Wu 2021 table 2 (p411) transcribed separately
 const oldSmall={3:"癸亥 甲子 乙丑 丙寅 丁卯".split(" "),4:["戊辰"],9:"辛卯 壬辰 癸巳 甲午 乙未 丙申 丁酉".split(" "),10:["戊戌"]};
 const tang={3:range("癸亥","丁卯"),4:["戊辰"],9:range("辛卯","丁酉"),10:["戊戌"]};
 const qing={3:[],4:oldSmall[3],9:[],10:oldSmall[9]};
 const cmp=Object.fromEntries(Object.entries({tangSameMonth:oldSmall,qingShiftLiteral:qing}).map(([k,rows])=>[k,{matches:Object.entries(tang).reduce((s,[m,v])=>s+v.filter(g=>rows[m].includes(g)).length,0),extras:Object.entries(rows).reduce((s,[m,v])=>s+v.filter(g=>!tang[m].includes(g)).length,0),rows}]));
 const obs="室 奎 胃 毕 井 柳 张 角 氐 心 斗 女".split(" "),w=[16,9,16,12,14,11,16,2,9,33,4,15,7,18,18,17,12,9,15,5,5,18,11,26,8,12,10,17],mid=[["室",14],["娄",4],["昴",8],["井",1],["井",31],["张",3],["翼",15],["角",10],["房",5],["箕",7],["牛",1],["危",1]];
 let c=[0];for(const n of w)c.push(c.at(-1)+n);
 const L=c.at(-1),pos=([n,d])=>c[N.indexOf(n)]+d-1,step=L/24;
 const phaseRows=obs.map((n,i)=>{const p=mod(pos(mid[i])-(i===0?0:step),L),j=N.indexOf(n),start=c[j],end=c[j+1],delta=mod(start-p+L/2,L)-L/2;return {m:i+1,target:n,p,pred:N[c.slice(1).findIndex(v=>p<v)],delta:[delta,delta+end-start]}});
 const fit=(rows)=>{const lo=Math.max(...rows.map(r=>r.delta[0])),hi=Math.min(...rows.map(r=>r.delta[1]));return {lo,hi,possible:lo<hi}};
 const half=phaseRows.filter(r=>r.m!==1),intervals={all:fit(phaseRows),other11:fit(half),even:fit(half.filter(r=>r.m%2===0)),m8m10:fit(half.filter(r=>[8,10].includes(r.m))),without8and10:fit(phaseRows.filter(r=>![8,10].includes(r.m))),quarter:[0,1,2,3].map(q=>fit(phaseRows.slice(3*q,3*q+3)))};
 const endpoints=[...new Set(phaseRows.flatMap(r=>r.delta))].sort((a,b)=>a-b),segments=endpoints.slice(0,-1).map((a,i)=>{let b=endpoints[i+1],p=(a+b)/2,miss=phaseRows.filter(r=>!(r.delta[0]<=p&&p<r.delta[1])).map(r=>r.m);return {a,b,match:12-miss.length,miss}});const best=Math.max(...segments.map(s=>s.match));
 const sideStarts=[2,9,16,23],sidePatterns=[[2,2,3],[2,3,2],[3,2,2]],actualGroups=sideStarts.map((start,i)=>({side:N[start],m:2+3*i,obs:Array.from({length:3},(_,j)=>obs[mod(1+3*i+j,12)]),candidates:sidePatterns.map(p=>({p,pred:[N[start],N[mod(start+p[0],28)],N[mod(start+p[0]+p[1],28)]]}))}));
 for(const x of actualGroups)for(const y of x.candidates)y.hit=y.pred.filter((v,i)=>x.obs[i]===v).length;
 const uniform=sidePatterns.map((p,i)=>({p,trainFirst3:actualGroups.slice(0,3).reduce((s,x)=>s+x.candidates[i].hit,0),heldNorth:actualGroups[3].candidates[i].hit,total:actualGroups.reduce((s,x)=>s+x.candidates[i].hit,0)}));
 return {oldSmall,tang,qing,cmp,phaseRows,intervals,best,bestSegments:segments.filter(s=>s.match===best),actualGroups,uniform};
}
console.log(JSON.stringify(run(),null,2));
