function run(){
const mod=(x,n)=>(x%n+n)%n,S="甲乙丙丁戊己庚辛壬癸",B="子丑寅卯辰巳午未申酉戌亥",gz=n=>S[mod(n,10)]+B[mod(n,12)],id=x=>Array.from({length:60},(_,i)=>i).find(i=>gz(i)===x);
const ring="子 癸 丑 艮 寅 甲 卯 乙 辰 巽 巳 丙 午 丁 未 坤 申 庚 酉 辛 戌 乾 亥 壬".split(" "),dist=(a,b)=>Math.min(mod(a-b,24),mod(b-a,24));
const outer=[...S].filter(s=>!["戊","己"].includes(s));
const near=b=>outer.filter(s=>S.indexOf(s)%2===b%2).map(s=>({s,d:dist(ring.indexOf(s),2*b)})).sort((a,b)=>a.d-b.d);
const full=b=>["壬癸","甲乙","丙丁","庚辛"][mod(Math.floor((b+1)/3),4)][b%2];
const adj=b=>near(b).filter(x=>x.d===1).map(x=>x.s);
const big=["甲戌","乙酉",null,null,"丙午","丁巳","庚辰","辛卯",null,null,"壬子","癸亥"];
const small=[null,"己酉","戊辰","己巳","戊午",null,null,"己卯","戊戌","己亥","戊子",null];
const smallCorrected=small.map((x,i)=>i===1?"己卯":i===7?"己酉":x);
const p=b=>mod(b+6,12),y=b=>mod(-b,12),g=(s,b)=>s+B[mod(b,12)];
const rows=Array.from({length:12},(_,i)=>{
 let b=mod(i+2,12),z=y(b),n=adj(b),r=mod(b,6);
 let bigPred=n.length===1?g(n[0],z):null;
 let active=r===0||r>=3;
 let sm=active?g(b%2?"己":"戊",r===3?z:b):null,smc=active?g(b%2?"己":"戊",b):null;
 let yy=r===0?null:g(full(b),b),yn=r===0?null:g(full(z),z),both=r===0?g(full(b),b):null;
 let behind=null,ahead=null,alone=[];
 if(r===4||r===5){let pp=near(b).filter(x=>x.d===3);let d1=pp.find(x=>mod(ring.indexOf(x.s)-2*b,24)===21)?.s,d2=pp.find(x=>mod(ring.indexOf(x.s)-2*b,24)===3)?.s;behind=g(d1,z);ahead=g(d2,z);alone=[...S].filter(s=>S.indexOf(s)%2===b%2&&s!==d1&&s!==d2).map(s=>g(s,z));}
 let special={};
 if(r===5){special["交破"]=g(full(p(z)),p(b));special["岁薄"]=[g(full(mod(b+1,12)),b+1),g("戊",b+1)]}
 if(r===0){special["击冲"]=g(full(p(b)),p(b));}
 if(r===1){special["阳破阴冲"]=g(full(p(z)),p(b));special["逐阵"]=[g(full(mod(b-1,12)),b-1),g("戊",b-1)]}
 if(r===3){special["阴道冲阳"]=g("己",b);special["月宿"]=B[b]}
 if(r===4){special["阴位"]=g(full(z),b);special["月宿"]=B[b]}
 if(r===2){let mid=mod(b+7,12);special["三阴"]=g(full(mid),mid);special["月宿"]=B[mid]}
 return {month:i+1,b:B[b],y:B[z],bigPred,big:big[i],small:small[i],smallPred:sm,smallCorrected:smallCorrected[i],smallCorrectedPred:smc,yy,yn,both,hostY:yy?B[p(b)]:null,hostN:yn?B[p(z)]:null,hostBoth:both?B[p(b)]:null,near:near(b).filter(x=>x.d===near(b)[0].d).map(x=>x.s),sector:full(b),behind,ahead,alone,special};
});
const smallRows=[["己酉","丙午 丁未 戊申"],["戊辰","癸亥 甲子 乙丑 丙寅 丁卯"],["己巳","戊辰"],["戊午","丁巳"],["己卯","甲戌 乙亥 丙子 丁丑 戊寅"],["戊戌","辛卯 壬辰 癸巳 甲午 乙未 丙申 丁酉"],["己亥","戊戌"],["戊子","乙酉 丙戌 丁亥"]].map(([a,d])=>({a,d:d.split(" ")}));
const all=[...big.filter(Boolean),...small.filter(Boolean)].map(id),only=small.filter(Boolean).map(id);
function pred(n,as,strict){return gz(as.slice().sort((a,b)=>mod(a-n-(strict?1:0),60)-mod(b-n-(strict?1:0),60))[0])}
const actual=smallRows.flatMap(r=>r.d.map(d=>({d,a:r.a})));
const controls=[["big+small strict",all,true],["big+small inclusive",all,false],["small only strict",only,true]].map(([name,as,strict])=>{const allPred=Array.from({length:60},(_,n)=>({d:gz(n),a:pred(n,as,strict)})).filter(r=>small.includes(r.a));return {name,n:actual.length,match:actual.filter(r=>pred(id(r.d),as,strict)===r.a).length,allPred,extra:allPred.filter(x=>!actual.some(y=>x.d===y.d&&x.a===y.a)).length,mismatch:actual.filter(r=>pred(id(r.d),as,strict)!==r.a).map(r=>({...r,pred:pred(id(r.d),as,strict)}))}});
const checks=[["交破",4,"癸亥"],["交破",10,"丁巳"],["击冲",5,"壬子"],["击冲",11,"丙午"],["阳破阴冲",6,"癸丑"],["阳破阴冲",12,"丁未"],["阴道冲阳",2,"己卯"],["阴道冲阳",8,"己酉"],["阴位",3,"庚辰"],["阴位",9,"甲戌"],["三阴",1,"辛酉"],["三阴",7,"乙卯"]].map(([k,m,o])=>({k,m,o,p:rows[m-1].special[k]}));
const obsH={3:["甲申","丙申","戊申 庚申 壬申"],4:["乙未","丁未","己未 辛未 癸未"],9:["庚寅","壬寅","甲寅 丙寅 戊寅"],10:["辛丑","癸丑","乙丑 己丑 丁丑"]};
const hchecks=Object.entries(obsH).map(([m,[a,b,c]])=>({m:+m,match:rows[m-1].behind===a&&rows[m-1].ahead===b&&rows[m-1].alone.slice().sort().join()===c.split(" ").sort().join()}));
const raw=["辛亥辛丑辛卯庚子庚寅己亥己丑己卯丁亥丁丑丁卯丙子丙寅","庚戌庚子庚寅己亥己丑丁亥丁丑丙戌丙子丙寅乙亥乙丑","己酉己亥己丑丁酉丁亥丁丑丙戌丙子乙酉乙亥乙丑甲戌甲子","丁酉丁亥丙申丙戌丙子乙酉乙亥甲申甲戌甲子戊申戊戌戊子","丙申丙戌乙未乙酉乙亥甲申甲戌戊申戊戌癸未癸酉癸亥","乙未乙酉甲午甲申甲戌戊午戊申戊戌癸未癸酉壬午壬申壬戌","乙巳乙未乙酉甲午甲申戊午戊申癸巳癸未癸酉壬午壬申","甲辰甲午甲申戊辰戊午戊申癸己癸未壬辰壬午壬申辛巳辛未","戊辰戊午癸卯癸巳癸未壬辰壬午辛卯辛巳辛未庚辰庚午","癸卯癸巳壬寅壬辰壬午辛卯辛巳庚寅庚辰庚午己卯己巳","壬寅壬辰辛丑辛卯辛巳庚寅庚辰己丑己卯己巳丁丑丁卯丁巳","辛丑辛卯庚子庚寅庚辰己丑己卯丁丑丁卯丙子丙寅丙辰"].map(x=>x.match(/../gu));
function noGeneral(ring,sign=-1,parity=true){return raw.map((obs,i)=>{let y=mod(-i-2,12)*2;let st=Array.from({length:11},(_,j)=>ring[mod(y+sign*(j+1),24)]).filter(s=>S.includes(s)),br=Array.from({length:11},(_,j)=>ring[mod(y-sign*(j+1),24)]).filter(b=>B.includes(b));let pred=st.flatMap(a=>br.filter(b=>!parity||S.indexOf(a)%2===B.indexOf(b)%2).map(b=>a+b));return {m:i+1,obs,pred,missing:obs.filter(x=>!pred.includes(x)),extra:pred.filter(x=>!obs.includes(x))}})}
const rg=ring.map(x=>x==="艮"?"戊":x==="坤"?"己":x);
const bujiang=[["fixed",rg,-1,true],["reverse",rg,1,true],["no-center",ring,-1,true],["center-swapped",rg.map(x=>x==="戊"?"己":x==="己"?"戊":x),-1,true],["no-parity",rg,-1,false]].map(([name,r,sign,parity])=>{let rows=noGeneral(r,sign,parity);return {name,rows,source:rows.reduce((s,r)=>s+r.obs.length,0),predicted:rows.reduce((s,r)=>s+r.pred.length,0),matches:rows.reduce((s,r)=>s+r.obs.length-r.missing.length,0),extra:rows.reduce((s,r)=>s+r.extra.length,0),full:rows.filter(r=>!r.missing.length&&!r.extra.length).length}});
return {ring,rows,smallRows,controls,checks,hchecks,bujiang,summary:{big:rows.filter(r=>r.bigPred===r.big).length,small:rows.filter(r=>r.smallPred===r.small).length,smallCorrected:rows.filter(r=>r.smallCorrectedPred===r.smallCorrected).length,nearestTie:rows.filter(r=>r.near.length>1).map(r=>r.b),checks:checks.filter(r=>r.o===r.p).length,hchecks:hchecks.filter(r=>r.match).length}}
}
console.log(JSON.stringify(run(),null,2));
