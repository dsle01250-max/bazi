function run(){
const mod=(x,n)=>(x%n+n)%n,st="甲乙丙丁戊己庚辛壬癸",br="子丑寅卯辰巳午未申酉戌亥",name=n=>st[mod(n,10)]+br[mod(n,12)],idx=x=>Array.from({length:60},(_,i)=>i).find(i=>name(i)===x);
const near={2:"甲",3:"乙",6:"丙",7:"丁",8:"庚",9:"辛",0:"壬",1:"癸"};
const obs="甲戌 乙酉 申 未 丙午 丁巳 庚辰 辛卯 寅 丑 壬子 癸亥".split(" ");
const months=obs.map((v,i)=>{const b=mod(i+2,12),e=mod(-b,12),g=mod(1-b,12),a=near[b];return {month:i+1,build:br[b],yin:br[e],general:br[g],priorGeneral:br[mod(g+1,12)],pred:(a??"")+br[e],obs:v,legal:a?idx(a+br[e])!==undefined:null}});
const source=[["甲戌","癸亥 甲子 乙丑 丙寅 丁卯 戊辰 己巳 庚午 辛未 壬申 癸酉"],["庚辰","甲戌 乙亥 丙子 丁丑 戊寅 己卯"],["乙酉","庚辰 辛巳 壬午 癸未 甲申"],["辛卯","乙酉 丙戌 丁亥 戊子 己丑 庚寅"],["丙午","辛卯 壬辰 癸巳 甲午 乙未 丙申 丁酉 戊戌 己亥 庚子 辛丑 壬寅 癸卯 甲辰 乙巳"],["壬子","丙午 丁未 戊申 己酉 庚戌 辛亥"],["丁巳","壬子 癸丑 甲寅 乙卯 丙辰"],["癸亥","丁巳 戊午 己未 庚申 辛酉 壬戌 癸亥"]].map(([a,d])=>({a,d:d.split(" ")}));
const anchors=source.map(x=>idx(x.a)), next=(n,strict=true)=>anchors.slice().sort((a,b)=>mod(a-n-(strict?1:0),60)-mod(b-n-(strict?1:0),60))[0];
const pred=Array.from({length:60},(_,n)=>({day:name(n),literal:source.filter(r=>r.d.includes(name(n))).map(r=>r.a),strict:name(next(n)),inclusive:name(next(n,false))}));
const cases=[["辛卯","丙午"],["戊寅","庚辰"],["甲辰","丙午"],["壬寅","丙午"],["辛丑","丙午"],["丙午","壬子"],["壬子","丁巳"]];
const tests=cases.map(([d,a])=>({d,a,strict:name(next(idx(d))),inclusive:name(next(idx(d),false))}));
const cycle=[source[0].a];for(let i=0;i<8;i++)cycle.push(name(next(idx(cycle.at(-1)))));
const count=Object.fromEntries(source.map(r=>[r.a,pred.filter(x=>x.strict===r.a).length]));
const literal=pred.flatMap(x=>x.literal.map(a=>({d:x.day,a})));
const small="己酉 戊辰 己巳 戊午 己卯 戊戌 己亥 戊子".split(" ");
const newOld=[["甲申","缭戾","行狠"],["丁未","缭戾","了戾"],["庚寅","缭戾","行狠"],["癸丑","缭戾","了戾"],["壬寅","亢狠","了戾"],["辛丑","亢狠","行狠"],["乙未","亢狠","行狠"],["丙申","亢狠","了戾"]];
const C="室 奎 胃 觜 井 柳 翼 角 氐 尾 斗 女".split(" ");
const card=[{m:2,y:"酉",diagram:"房"},{m:5,y:"午",diagram:"星"},{m:8,y:"卯",diagram:"昴"},{m:11,y:"子",diagram:"虚"}].map(r=>({...r,shuo:C[r.m-1]}));
return {months,source,pred,tests,cycle,count,literalCount:literal.length,strictMatch:literal.filter(x=>pred.find(p=>p.day===x.d).strict===x.a).length,inclusiveMatch:literal.filter(x=>pred.find(p=>p.day===x.d).inclusive===x.a).length,duplicate:pred.filter(x=>x.literal.length!==1),small,newOld,card};
}
console.log(JSON.stringify(run(),null,2));
