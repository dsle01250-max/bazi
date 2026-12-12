// IR122: transcriptions of 選擇要略中 and 筮篋理數日抄卷15.
// Conditional source reconstruction, not actual historical calendar dating.
const S='甲乙丙丁戊己庚辛壬癸',B='子丑寅卯辰巳午未申酉戌亥';
const mod=(x,m)=>(x%m+m)%m,wrap=x=>mod(x-1,9)+1;
const gz=i=>S[mod(i,10)]+B[mod(i,12)];
const q=x=>Array.from({length:60},(_,i)=>i).find(i=>gz(i)===x);
const tiger=y=>q(S[mod(2+2*(q(y)%5),10)]+'寅');
const anchors={冬至:[1,1],立春:[8,1],春分:[3,1],立夏:[4,1],夏至:[9,-1],立秋:[2,-1],秋分:[7,-1],立冬:[6,-1]};
const samples=[
 {id:'冬至庚午',season:'冬至',year:'庚午',first:[1,2,3,4,5,6,7],second:[7,8,9,1,2,3,4,5,6,7,8,9],source:'選擇要略中 L716'},
 {id:'夏至辛未',season:'夏至',year:'辛未',first:[9,8,7,6,5,4,3,2],second:[2,1,9,8,7,6,5,4,3,2,1,9],source:'選擇要略中 L718'},
 {id:'立春庚午',season:'立春',year:'庚午',first:[8,9,1,2,3,null,5],second:[5,6,7,8,9,1,2,3,4,5,6,7],source:'筮篋理數日抄卷15 L794'},
 {id:'立秋庚午',season:'立秋',year:'庚午',first:[2,1,9,8,7,6,5],second:[5,4,3,2,1,9,8,7,6,5,4,3],source:'筮篋理數日抄卷15 L797; year inherited from preceding example'}
];
const models={
 reversePalace:{direction:(s)=>s,delta:(a,t)=>mod(t-a,60),reset:true},
 reverseLabels:{direction:()=>1,delta:(a,t,s)=>mod(s*(t-a),60),reset:true},
 reverseBoth:{direction:s=>s,delta:(a,t,s)=>mod(s*(t-a),60),reset:true},
 alwaysForward:{direction:()=>1,delta:(a,t)=>mod(t-a,60),reset:true},
 noReseed:{direction:s=>s,delta:(a,t)=>mod(t-a,60),reset:false}
};
function predict(c,m){
 const [a,d]=anchors[c.season],step=m.direction(d),y=q(c.year),t=tiger(c.year);
 const pos=(p,x,z)=>wrap(p+step*m.delta(x,z,d));
 const yp=pos(a,0,y);
 const first=c.first.map((_,i)=>pos(a,0,i));
 const second=c.second.map((_,i)=>m.reset?pos(yp,t,mod(t+i,60)):pos(a,0,mod(t+i,60)));
 const scores=(obs,pred)=>({n:obs.filter(x=>x!==null).length,match:obs.filter((x,i)=>x!==null&&x===pred[i]).length});
 return {yearPalace:yp,tigerStart:gz(t),first,second,firstScore:scores(c.first,first),secondScore:scores(c.second,second)};
}
const rows=samples.map(c=>({...c,models:Object.fromEntries(Object.entries(models).map(([k,m])=>[k,predict(c,m)]))}));
const sum=(rr,k)=>rr.reduce((z,r)=>{const m=r.models[k];return {n:z.n+m.firstScore.n+m.secondScore.n,match:z.match+m.firstScore.match+m.secondScore.match}}, {n:0,match:0});
const scores=Object.fromEntries(Object.keys(models).map(k=>[k,{all:sum(rows,k),development:sum(rows.slice(0,2),k),additional:sum(rows.slice(2),k),summer:sum([rows[1],rows[3]],k)}]));
const pairs=[['冬至','夏至'],['立春','立秋'],['春分','秋分'],['立夏','立冬']];
let reflection={year:0,month:0,yearTotal:0,monthTotal:0};
for(let y=0;y<60;y++)for(const [a,b] of pairs){
 const pa=wrap(anchors[a][0]+y),pb=wrap(anchors[b][0]-y);reflection.yearTotal++;reflection.year+=+(pa+pb===10);
 for(let j=0;j<12;j++){reflection.monthTotal++;reflection.month+=+(wrap(pa+j)+wrap(pb-j)===10)}
}
const out={scope:'source rule comparison, not independent historical observations; source ambiguities retained',anchors,rows,scores,reflection};
if(scores.reversePalace.all.match!==76||scores.reversePalace.all.n!==76||reflection.year!==240||reflection.month!==2880)throw Error('regression');
console.log(JSON.stringify(out,null,2));