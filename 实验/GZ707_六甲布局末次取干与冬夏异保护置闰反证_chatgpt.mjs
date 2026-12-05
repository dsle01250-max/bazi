import {readFileSync} from 'node:fs';
function run(day,leap){
const mod=(a,b)=>(a%b+b)%b,w=x=>1+mod(x-1,9),S="甲乙丙丁戊己庚辛壬癸",B="子丑寅卯辰巳午未申酉戌亥",P="坎坤震巽中乾兑艮离";let checks=0;const check=x=>{if(!x)throw Error("check "+checks);checks++};
const rawPlus=["乾兑艮离坎坤震巽中","离坎坤震巽中乾兑艮","震巽中乾兑艮离坎坤","中乾兑艮离坎坤震巽","艮离坎坤震巽中乾兑","坤震巽中乾兑艮离坎","巽中乾兑艮离坎坤震"];
const rawMinus=["离艮兑乾中巽震坤坎","震坤坎离艮兑乾中巽","乾中巽震坤坎离艮兑","艮兑乾中巽震坤坎离","坤坎离艮兑乾中巽震","中巽震坤坎离艮兑乾","兑乾中巽震坤坎离艮","坎离艮兑乾中巽震坤","巽震坤坎离艮兑乾中"];
let table=[];for(let [s,raw] of [[1,rawPlus],[-1,rawMinus]])for(let row of raw){let n=P.indexOf(row[0])+1;let pred=Array.from({length:9},(_,i)=>P[w(n+s*i)-1]).join("");check(row===pred);for(let i=0;i<9;i++)check(row[i]===pred[i]);table.push({s,n,row,pred})}
let rows=[];for(let s of [1,-1])for(let n=1;n<=9;n++){
let visits=Array.from({length:9},(_,j)=>Array.from({length:60},(_,i)=>i).filter(i=>w(n+s*i)===j+1));
let v=visits.map((a,j)=>({pal:j+1,count:a.length,first:a[0],last:a[a.length-1],firstP:S[a[0]%10]+B[a[0]%12],lastP:S[a[a.length-1]%10]+B[a[a.length-1]%12],lastStem:S[a[a.length-1]%10],head:a.find(i=>i%10===0)??null}));
let expected="戊己庚辛壬癸乙丙丁",alt="戊己庚辛壬癸丁丙乙";
for(let j=0;j<9;j++){let x=v[w(n+s*j)-1];check(x.lastStem===expected[j]);check(x.count===(j<6?7:6));check((x.head!==null)===(j<6));}
let qi=v.filter(x=>x.head===null),yi=v.filter(x=>x.head!==null);check(qi.reduce((a,x)=>a+x.count,0)===18);check(yi.reduce((a,x)=>a+x.count,0)===42);
let comparison=v.filter(x=>x.lastStem===alt[mod(s*(x.pal-n),9)]).length;check(comparison===7);
let center=v[4];rows.push({s,n,v,comparison,centerCount:center.count,centerLast:center.lastStem});
}
let nominal=day.rows.map(z=>({d:z.d,p:z.pillar,center:z.center,tracked:z.pos,n:z.n,s:z.s,continuous:w([1,7,4,9,3,6][z.g]+z.s*(z.d%60))}));
check(nominal.every(z=>z.center===w(z.n+5-z.tracked)));
let central=nominal.filter(z=>z.center===5),track=nominal.filter(z=>z.tracked===5),cont=nominal.filter(z=>z.continuous===5);
const overlap=(x,y)=>{let a=new Set(y.map(z=>z.d));return x.filter(z=>a.has(z.d)).length};
let polarity=Array.from({length:2},(_,i)=>{let s=i===0?1:-1,z=nominal.filter(x=>x.s===s);return {s,center5:z.filter(x=>x.center===5).length,trackedCenter:z.filter(x=>x.tracked===5).length,stemAtTracked:Array.from({length:10},(_,i)=>z.filter(x=>x.tracked===5&&x.d%10===i).length),wuJiCenter:z.filter(x=>x.center===5&&[4,5].includes(x.d%10)).length}});
const D=x=>Date.parse(x+"T00:00:00Z")/86400000+2440588,date=x=>new Date((x-2440588)*86400000).toISOString().slice(0,10);
let gates=[];for(let [idx,ref] of [[0,leap.sims[0]],[2,leap.sims[2]],[4,leap.sims[4]],[5,leap.sims[5]]])for(let winterGuard of [0,1])for(let summerGuard of [0,1]){
let cur=leap.anchor,events=[],all=[];for(let x of ref.rows){let early=cur+180,late=early+60,small=D(x.small),big=D(x.big),guard=x.winter?winterGuard:summerGuard,need=early<small-guard,allow=late<big,insert=need&&allow;cur=insert?late:early;let z={y:x.y,winter:x.winter,guard,early:date(early),small:x.small,late:date(late),big:x.big,insert,need,allow,margin:early-small,lateMargin:late-big,start:date(cur)};all.push(z);if(insert)events.push(z);check(mod(cur-leap.anchor,60)===0)}
gates.push({idx,model:ref.model,zone:ref.zone,winterGuard,summerGuard,count:events.length,winter:events.filter(x=>x.winter).length,summer:events.filter(x=>!x.winter).length,first:events[0],events,all})}
return {scope:"Volume 2 text table 7 positive and 9 negative rows transcribed from L72,76–88; nine positions only, tenth return supported prose L44/46. Volume 3 L11–19 last-visit reconstruction, 18 start/direction pairs; native last-stem order not assumed standard Qimen. GZ705 day-white center translation remains conditional. GZ706 stored civil solar-term proxies reused, no new ephemeris. Asymmetric guard modeled as explicit winter-only wording; historical calendar original page not read.",checks,table,rows,nominal,polarity,overlap:{center:central.length,tracked:track.length,continuous:cont.length,centerTracked:overlap(central,track),centerContinuous:overlap(central,cont),trackedContinuous:overlap(track,cont)},gates};
}
console.log(JSON.stringify(run(...process.argv.slice(2,4).map(x=>JSON.parse(readFileSync(x,'utf8'))))));
