import {readFileSync} from 'node:fs';
function run(m,y){
const checks=[],ok=(s,v)=>{if(!v)throw Error(s);checks.push(s)},mod=(n,k)=>(n%k+k)%k,st=[..."甲乙丙丁戊己庚辛壬癸"],br=[..."子丑寅卯辰巳午未申酉戌亥"];
const stemSource=[..."甲庚丙壬戊甲庚丙壬戊"],branchSource=[..."巳午未申酉戌亥子丑寅卯辰"],combinedSource=[..."甲辛丙丁庚己戊辛壬癸庚乙"];
const sd=i=>i%2===0?i:(i+5)%10,bd=i=>(i+5)%12,cd=i=>st.indexOf(combinedSource[i]);
ok("ten stem-de, twelve branch-de exact",st.every((s,i)=>st[sd(i)]===stemSource[i])&&br.every((s,i)=>br[bd(i)]===branchSource[i]));
ok("stem-de agrees with frozen mixed stem partner",m.mixedStem.every(x=>st[sd(st.indexOf(x.stem))]===x.partner));
const dirs=[..."木火土金水"],main=[..."水土木木土火火土金金土水"],phase=s=>dirs[Math.floor(st.indexOf(s)/2)];
ok("branch/stem combined de uses child phase and parity",br.every((s,i)=>phase(combinedSource[i])===dirs[(dirs.indexOf(main[i])+1)%5]&&cd(i)%2===i%2));
const deRows=br.map((s,i)=>({branch:s,phase:main[i],branchDe:branchSource[i],combinedDe:combinedSource[i],combinedPhase:phase(combinedSource[i]),combinedPair:[combinedSource[i],s].join("")}));
const pillars=Array.from({length:60},(_,i)=>({i,s:i%10,z:i%12,sd:sd(i%10),bd:bd(i%12)})).map(x=>({...x,legal:x.sd%2===x.bd%2,key:st[x.sd]+br[x.bd]}));
ok("independent de coordinates are not automatically legal pairs",pillars.filter(x=>x.legal).length===30&&new Set(pillars.map(x=>x.key)).size===60);
const srcVoid=["戌亥","申酉","午未","辰巳","寅卯","子丑"],xun=Array.from({length:6},(_,j)=>{const start=mod(-2*j,12),used=Array.from({length:10},(_,i)=>mod(start+i,12)),lonely=[mod(start+10,12),mod(start+11,12)],center=used.slice(4,6),opposite=lonely.map(i=>mod(i+6,12)),as=x=>x.map(i=>br[i]).join("");return{j,start:as([start]),used:as(used),lonely:as(lonely),void:as(opposite),center:as(center),branchDeLonely:as(lonely.map(bd)),branchDeVoid:as(opposite.map(bd)),centerSet:center,lonelySet:lonely,elementSet:[...new Set(lonely.map(i=>main[i]))]}});
ok("all six lonely pairs match source, center relocation equals opposite",xun.every((x,i)=>x.lonely===srcVoid[i]&&x.void===x.center));
ok("six center pairs cover all branches once",new Set(xun.flatMap(x=>x.centerSet)).size===12&&new Set(xun.flatMap(x=>x.lonelySet)).size===12);
ok("branch-de commutes with opposite but changes even-start pair partition",xun.every(x=>x.branchDeVoid===x.centerSet.map(i=>br[mod(bd(i),12)]).join("")&&!srcVoid.includes(x.branchDeLonely)));
const places=["室","堂","庭","門","巷","街","野"],dsrc=[0,1,2,3,4,5,6,5,4,3,2,1],psrc=[6,5,4,3,2,1,0,1,2,3,4,5],names=["復","臨","泰","大壯","夬","乾","姤","遯","否","觀","剥","坤"];
const months=br.map((z,i)=>{const mask=i<6?(1<<(i+1))-1:63^((1<<(i-5))-1),yang=mask.toString(2).split("1").length-1,dist=Math.min(i,12-i);return{z,i,hex:names[i],mask,yang,changedLine:i%6+1,dir:i<6?"增陽":"減陽",de:places[dsrc[i]],punishment:places[psrc[i]],rank:dist,pRank:6-dist}});
ok("month de and punishment distance sum six and two shared gates",months.every(x=>x.de===places[x.rank]&&x.punishment===places[x.pRank])&&months.filter(x=>x.rank===x.pRank).map(x=>x.z).join("")==="卯酉");
ok("half-year swap of de and punishment and complementary six-line masks",months.every((x,i)=>x.de===months[(i+6)%12].punishment&&(x.mask^months[(i+6)%12].mask)===63));
const collisions=Array.from({length:7},(_,n)=>({yang:n,months:months.filter(x=>x.yang===n).map(x=>({z:x.z,de:x.de,punishment:x.punishment}))}));
ok("equal yang counts do not identify de location",collisions.filter(x=>x.months.length===2).length===5&&collisions.filter(x=>x.months.length===2).every(x=>x.months[0].de!==x.months[1].de));
ok("prior four line states retain motion independently",y.lineTypes.length===4&&new Set(y.lineTypes.map(x=>x.pol)).size===2);
return{scope:"Wuxing Dayi Kyoto v2 L22–25/43–49 and checked NLC 1939 catalog print pp29,34–36. Generalizing explicitly exemplified Jiazi relocation to all six xun is conditional reconstruction, not six historical boards. Mathematical address rules, not predictive validity. GZ763/GZ765 read-only. Earlier D-to-H textual anchor separate, no historical implementation or exact date proved.",checks,stemSource,branchSource,combinedSource,deRows,pillars,xun,months,collisions,sideAnchor:"立時之元、冬夏二至後、得甲己之日夜半、起甲子。"};
}
const m=JSON.parse(readFileSync(new URL("../原始证据/GZ763_五行大义体杂支干杂方位杂多层读出反证实际输出_chatgpt.json",import.meta.url),'utf8'));
const y=JSON.parse(readFileSync(new URL("../原始证据/GZ765_五行大义大衍多源计数与四十九四十五揲策反证实际输出_chatgpt.json",import.meta.url),'utf8'));
console.log(JSON.stringify(run(m,y),null,2));
