// pass GZ683 JSON
import fs from 'node:fs';
function experiment(old){
 const raw=[
 "195 62A 951 519","2A6 73B A62 62A","3B7 84C B73 73B","4C8 951 C84 84C",
 "519 A62 195 951","62A B73 2A6 A62","73B C84 3B7 B73","84C 195 4C8 C84",
 "951 2A6 519 195","A62 3B7 62A 216","B73 4C8 73B 327","C84 519 84C 438",
 "195 62A 951 549","2A6 73B A62 65A","3B7 84C B73 76B","4C8 951 C84 87C",
 "519 A62 195 981","62A B73 2A6 A92","73B C84 3B7 BA3","84C 195 4C8 CB4"
 ]; // digits 1..9, A/B/C = 绛明玉; each row repeated 3 times verbatim in electronic table
 const addr="123456789ABC",names=["四神","天乙","地乙","直符"],offset=[0,5,8,4],mod=(x,m)=>(x%m+m)%m;
 let checks=0;const ok=x=>{if(!x)throw Error("check "+(checks+1));checks++};
 ok(raw.length===20&&raw.every(x=>x.replaceAll(" ","").length===12));
 const rows=[];for(let y=0;y<60;y++){let g=Math.floor(y/3),str=raw[g].replaceAll(" ","");for(let k=0;k<4;k++)for(let u=0;u<3;u++){
 let n=y+60*u,base=old.rows[n].p,actual=str[3*k+u],pred=addr[mod(base+offset[k],12)];
 rows.push({year:y,sexagenary:"甲乙丙丁戊己庚辛壬癸"[y%10]+"子丑寅卯辰巳午未申酉戌亥"[y%12],yuan:u,ji:Math.floor(n/36),n,actor:names[k],line:152+2*y+(k===3?1:0),actual,pred,match:actual===pred});
 }}
 const bad=rows.filter(x=>!x.match);ok(rows.length===720);ok(bad.length===33);ok(bad.every(x=>x.actor==="直符"&&x.yuan===1&&x.year>=27));ok(rows.filter(x=>x.actor!=="直符").every(x=>x.match));
 const candidates=names.map(actor=>Array.from({length:12},(_,o)=>({o,n:rows.filter(x=>x.actor===actor&&x.actual===addr[mod(Math.floor(x.n/3)+o,12)]).length})).sort((a,b)=>b.n-a.n));
 ok(candidates.every((c,i)=>c[0].o===offset[i]));ok(candidates[3][0].n===147);
 const directMid=rows.filter(x=>x.actor==="直符"&&x.yuan===1);const residual=Array.from({length:12},(_,d)=>directMid.filter(x=>mod(addr.indexOf(x.actual)-addr.indexOf(x.pred),12)===d).length);
 ok(residual[0]===27);ok(residual.reduce((a,b)=>a+b,0)===60);
 const matrix=Array.from({length:3},(_,u)=>Array.from({length:5},(_,j)=>Array.from({length:180},(_,n)=>n).filter(n=>Math.floor(n/60)===u&&Math.floor(n/36)===j).length));ok(matrix.flat().filter(x=>x>0).length===7);
 const support=Array.from({length:180},(_,n)=>({n,yuan:Math.floor(n/60),ji:Math.floor(n/36),slot:Math.floor(n%36/3),phase:n%3,addresses:offset.map(o=>addr[mod(Math.floor(n%36/3)+o,12)])}));ok(new Set(support.map(x=>x.addresses.join(""))).size===12);ok(support.every(x=>new Set(x.addresses).size===4));const counts={};for(let s of support){let center=s.addresses.filter(x=>x==="5").length;counts[center]=(counts[center]||0)+1;}ok(counts[1]===60&&counts[0]===120);
 const labels=names.map(actor=>{let a=rows.filter(x=>x.actor===actor);return {actor,rawCenter:a.filter(x=>x.actual==="5").length,predCenter:a.filter(x=>x.pred==="5").length,rawDistinct:new Set(a.map(x=>x.actual)).size}});ok(labels.every(x=>x.predCenter===15));return {scope:"Received Siku electronic table, all 60 rows transcribed as identical three-row groups; A/B/C stand for 绛明玉. No original facsimile verified. Phase of 地乙 inferred from table, not recovered independent prose. Year units only. No prediction validity.",checks,raw,offset,rows,bad,candidates,residual,matrix,support,counts,labels};
}
console.log(JSON.stringify(experiment(JSON.parse(fs.readFileSync(process.argv[2],'utf8')))));
