function run(){
const B="子丑寅卯辰巳午未申酉戌亥",G="甲乙丙丁戊己庚辛壬癸",J="建除满平定执破危成收开闭",mod=(x,n=12)=>(x%n+n)%n,idx=g=>Array.from({length:60},(_,i)=>G[i%10]+B[i%12]).indexOf(g);
const data=[
[450,1,30,"壬戌","收",9,2],[450,2,29,"壬辰","满",10,3],[450,3,30,"辛酉","破",11,4],[450,4,29,"辛卯","闭",12,5,"用/开"],[450,5,30,"庚申","平",13,6],[450,6,29,"庚寅","成",14,7],[450,7,30,"己未","建",15,8],[450,7.5,29,"己丑","执",15,9],[450,8,30,"戊午","收",17,10],[450,9,29,"戊子","满",17,11],[450,10,30,"丁巳","破",19,0],[450,11,29,"丁亥","闭",19,1,"用/开"],[450,12,30,"丙辰","平",21,2],
[451,1,29,"丙戌","成",21,3],[451,2,30,"乙卯","建",22,4,"黑/建"],[451,3,30,"乙酉","执",23,5],[451,4,29,"乙卯","开",23,6],[451,5,30,"甲申","满",25,7],[451,6,29,"甲寅","危",25,8],[451,7,30,"癸未","闭",27,9,"用/开"],[451,8,29,"癸丑","定",27,10],[451,9,30,"壬午","成",29,11],[451,10,29,"壬子","除",29,0],[451,11,30,"辛巳","执",30,1],[451,12,29,"辛亥","开",null,null,"总结闭；原释开"]];
let pos=0;const rows=data.map(([y,m,len,g,j,day,b,variant])=>{const r={y,m,len,g,j,day,b,variant:variant??null,pos};pos+=len;return r});
const d0=idx(rows[0].g),events=rows.filter(r=>r.day!==null).map(r=>({d:r.pos+r.day-1,b:r.b})),delayed=events.map(e=>({...e,d:e.d+mod(e.b-mod(d0+e.d))}));
const last=(a,d)=>a.filter(x=>x.d<=d).at(-1)?.b??1;
const models=["solar","delayed","lunar","continuous","chu"];
const result=rows.map(r=>{let D=B.indexOf(r.g[1]),pred={solar:J[mod(D-last(events,r.pos))],delayed:J[mod(D-last(delayed,r.pos))],lunar:J[mod(D-(Math.floor(r.m)+1))],continuous:J[mod(J.indexOf(rows[0].j)+r.pos)],chu:J[mod(D-last(events,r.pos)-2)]};return {...r,gzHit:idx(r.g)===mod(d0+r.pos,60),pred,unambiguous:!r.variant,rawReading:!r.variant||r.variant==="总结闭；原释开"}});
const stats=Object.fromEntries(models.map(k=>[k,{all:result.filter(r=>r.pred[k]===r.j).length,unambiguous:result.filter(r=>r.unambiguous&&r.pred[k]===r.j).length,rawReading:result.filter(r=>r.rawReading&&r.pred[k]===r.j).length}]));
const han=[[1,20,"甲寅"],[2,16,"己卯"],[2,28,"辛卯"],[3,11,"甲辰"],[3,23,"丙辰"],[6,10,"辛未"],[6,22,"癸未"],[7,5,"丙申"],[8,1,"辛酉"],[8,13,"癸酉"],[9,20,"庚戌"],[10,16,"乙亥"],[10,28,"丁亥"],[11,11,"庚子"],[11,23,"壬子"],[12,6,"乙丑"]];
const hb=[[0,20,2,"甲申"],[1,21,3,"乙卯"],[2,22,4,"乙酉"],[3,23,5,"丙辰"],[4,24,6,"丙戌"],[5,25,7,"丁巳"],[6,26,8,"丁亥"],[7,26,9,"丁巳"],[8,28,10,"戊子"],[9,28,11,"戊午"],[10,30,0,"己丑"],[11,30,1,"己未"]];
const hrows=han.map(([m,d,g])=>{let [mm,dd,newB,gg]=hb.filter(([mm,dd])=>mm*32+dd<=m*32+d).at(-1),D=B.indexOf(g[1]),elapsed=mod(idx(g)-idx(gg),60),delay=mod(newB-B.indexOf(gg[1]));return {m,d,g,elapsed,delay,immediate:J[mod(D-newB)],lunar:J[mod(D-m-1)],delayed:J[mod(D-newB+Number(elapsed<delay))]};});
const groups=["建满平收","除定执危","成开","破闭"],qi=groups.map(x=>[...x].sort().join("")),ch=["建满平收","除危定执","成开","闭破"].map(x=>[...x].sort().join(""));
const favorable=new Set([1,4,5,7,8,10]),yellow=new Set([0,1,4,5,7,10]),phase=Array.from({length:12},(_,b)=>{let match=0,good=0;for(let d=0;d<12;d++){let j=mod(d-b),h=mod(d-2*b+4);match+=Number(favorable.has(j)===yellow.has(h));good+=Number(favorable.has(j)&&yellow.has(h))}return {b:B[b],match,bothGood:good}});
const dun=new Set("除平定成收开闭"),binary=[...J].map((j,i)=>({j,qitai:favorable.has(i),dun:dun.has(j)}));
return {data,events,delayed,result,stats,n:result.length,unambiguous:result.filter(x=>x.unambiguous).length,rawReading:result.filter(x=>x.rawReading).length,han:hrows,hb,hanStats:Object.fromEntries(["immediate","lunar","delayed"].map(k=>[k,hrows.filter(r=>r[k]==="建").length])),groups,groupMatch:qi.filter((v,i)=>v===ch[i]).length,phase,classificationMatch:phase.reduce((s,x)=>s+x.match,0),bothGood:phase.reduce((s,x)=>s+x.bothGood,0),dunhuang:binary,binaryMatch:binary.filter(x=>x.qitai===x.dun).length};
}
console.log(JSON.stringify(run(),null,2));
