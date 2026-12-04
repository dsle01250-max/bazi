// GZ593 source-conditioned direct research; run at repository root.
import {readFileSync} from 'node:fs';
function research(p312,g203){
if(!p312.includes("5040")||!g203.includes('NY=[..."金火木土金火水土金木水土火木水金火木土金火水土金木水土火木水"]'))throw Error("source mismatch");
const S=[..."甲乙丙丁戊己庚辛壬癸"],B=[..."子丑寅卯辰巳午未申酉戌亥"],NY=[..."金火木土金火水土金木水土火木水金火木土金火水土金木水土火木水"],mod=(x,n)=>(x%n+n)%n,H=(d,h)=>mod(2*d+h,10),F=(d,h)=>mod(2*d+2+mod(h-2,12),10);
const make=(src,ds,time,role)=>[...ds].map(d=>({src,role,d:S.indexOf(d),h:B.indexOf(time[1]),s:S.indexOf(time[0]),text:d+"日"+time}));
// Wu Jing anchors from 20/21, Jingyou six jia and additional named time; duplicated passages counted separately only for textual fit.
const midnight=[["甲己","甲子"],["乙庚","丙子"],["丙辛","戊子"],["丁壬","庚子"],["戊癸","壬子"]].flatMap(([d,t])=>make("WJ20/21",d,t,"midnight"));
const six=[["甲己","甲子"],["丙辛","甲午"],["戊癸","甲寅"],["乙庚","甲申"],["丁壬","甲辰"],["甲己","甲戌"]].flatMap(([d,t])=>make("JY upper L110",d,t,"six jia"));
const extra=[["甲己","乙丑"],["甲己","丙寅"],["乙庚","丁亥"],["丙辛","壬辰"],["丁壬","丙午"],["丙辛","己亥"],["戊癸","戊午"],["戊癸","己未"]].flatMap(([d,t])=>make("JY upper L87/113/118",d,t,"worked examples"));
const candidates=Array.from({length:1000},(_,i)=>({a:Math.floor(i/100),b:Math.floor(i/10)%10,c:i%10}));
const fit=(m,r)=>mod(m.a*r.d+m.b*r.h+m.c,10)===r.s;
const stages=[["all",[]],["midnight",midnight],["plus six jia",midnight.concat(six)],["plus worked",midnight.concat(six,extra)]].map(([name,r])=>{const survivors=candidates.filter(m=>r.every(x=>fit(m,x)));return {name,rows:r.length,number:survivors.length,survivors:survivors.length<=10?survivors:null}});
const counts=[midnight,six,extra].map(r=>({source:r[0].role,n:r.length,H:r.filter(x=>H(x.d,x.h)===x.s).length,F:r.filter(x=>F(x.d,x.h)===x.s).length,reverse:r.filter(x=>mod(2*x.d-x.h,10)===x.s).length}));
const fieldRows=midnight.concat(six,extra).map(x=>({...x,H:S[H(x.d,x.h)]+B[x.h],F:S[F(x.d,x.h)]+B[x.h]}));
// Yan text does NOT specify full day/year pillars: invert only hour/month output plus stated natal element.
const groups=[{role:"本火",element:"火",times:["丙寅","戊午","甲辰","乙巳","甲戌"]},{role:"本金",element:"金",times:["辛巳","癸酉","庚申","壬申","乙丑"]}];
const inverse=groups.flatMap(g=>g.times.map(t=>{const h=B.indexOf(t[1]),s=S.indexOf(t[0]),possible=Array.from({length:60},(_,i)=>i).filter(i=>H(i%10,h)===s),n=possible.filter(i=>NY[Math.floor(i/2)]===g.element);return{role:g.role,time:t,dayStems:[...new Set(possible.map(i=>S[i%10]))],fullDayCandidates:n.map(i=>S[i%10]+B[i%12]),count:n.length}}));
if(stages.map(x=>x.number).join()!=="1000,10,2,1"||counts.some(x=>x.H!==x.n)||inverse.some(x=>x.count===0))throw Error("unexpected");
return {scope:"E1 affine family and E2 received textual instances; no dated pre1059 physical witness; do not treat expanded day-stem pairs as independent records",counts,stages,fieldRows,inverse,distinctPairs:new Set(fieldRows.map(x=>x.d+","+x.h+","+x.s)).size};
}
const paths=["备忘/增量备忘_20261124_P312_七曜24时与宿曜16时闭合_319日界及日干推时干_chatgpt.md","实验/GZ203_禄位遁干与五星捷论安命接口_chatgpt.js"];
console.log(JSON.stringify(research(...paths.map(p=>readFileSync(p,'utf8'))),null,2));
