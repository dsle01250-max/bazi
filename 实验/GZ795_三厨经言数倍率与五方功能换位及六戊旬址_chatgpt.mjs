import fs from "node:fs";
function experiment(old){
 const checks=[],check=(n,b)=>{if(!b)throw Error(n);checks.push(n)};
 const data=[["木","东",9,90,900000,"长生","长生"],["火","南",3,30,300000,"不饥","不热"],["土","中",1,120,120000,"不热","不饥"],["金","西",7,70,700000,"不寒","不寒"],["水","北",5,50,500000,"不渴","不渴"]].map(([element,dir,n,verse,gods,dao,buddhist])=>({element,dir,n,verse,gods,dao,buddhist,verseScale:verse/n,godsScale:gods/n,godsPerVerse:gods/verse,count60:old.filter(r=>r.n===n).length}));
 const sum=k=>data.reduce((s,r)=>s+r[k],0);
 check("frozen sixty each odd value twelve",old.length===60&&data.every(r=>r.count60===12));
 check("common cardinal ratio; central ratio tenfold different",data.every(r=>r.godsPerVerse===(r.element==="土"?1000:10000)));
 check("verse total360, ordinary scale250, center extra110",sum("verse")===360&&sum("n")*10===250&&data[2].verse-10===110);
 check("gods total2520000, equal scaling gives252 verses not360",sum("gods")===2520000&&sum("gods")/10000===252);
 const uniform=Array.from({length:360},(_,i)=>old[i%60].n);
 const direct=data.map(r=>({element:r.element,uniform:uniform.filter(x=>x===r.n).length,verse:r.verse,delta:r.verse-72}));
 check("360 repeated sexagenary labels uniform not recitation allocation",direct.every(r=>r.uniform===72)&&direct.reduce((s,r)=>s+r.delta,0)===0);
 const overlap=direct.reduce((s,r)=>s+Math.min(r.uniform,r.verse),0);
 check("minimal reallocations to verse distribution",360-overlap===66);
 check("same fixed direction count but south center exchange headings",data.filter(r=>r.dao===r.buddhist).length===3&&data[1].dao===data[2].buddhist&&data[2].dao===data[1].buddhist);
 const variants=[120,121].map(center=>({center,total:240+center,mod60:(240+center)%60,centralShare:center/(240+center)}));
 check("Koyasan variant destroys divisibility by60",variants[0].mod60===0&&variants[1].mod60===1);
 const wu=Array.from({length:6},(_,x)=>({x,start:x*10,day:x*10+4,branch:(x*10+4)%12,opposite:((x*10+4)%12+6)%12}));
 check("six Wu selector is 4 after each Jia and direction branch matches text",wu.map(x=>x.branch).join()==="4,2,0,10,8,6");
 check("five directional counts not equal 72 and neither four directions equal 60",data.filter(r=>r.element!=="土").every(r=>r.verse!==60));
 return {scope:"Symbolic counts, not health protocol. Frozen GZ790 reused. Conditional count comparison not historical schedule. Titles not efficacy. Six-Wu independent, not D-to-H proof.",data,totals:{n:sum("n"),verse:sum("verse"),gods:sum("gods"),uniformScale:250,extraCenter:110,cardinal:240,overlap,reallocation:360-overlap},direct,variants,wu,checks};
}
const old=JSON.parse(fs.readFileSync(process.argv[2]||"原始证据/GZ790_六子三钥匙中间计数互逆与藏汉月日时生成反证实际输出_chatgpt.json","utf8")).rows;
console.log(JSON.stringify(experiment(old),null,2));
