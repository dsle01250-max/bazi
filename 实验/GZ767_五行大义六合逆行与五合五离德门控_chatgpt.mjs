import {readFileSync} from 'node:fs';
function run(de,qi,trine){
 const checks=[],ok=(s,v)=>{if(!v)throw Error(s);checks.push(s)},mod=(n,k)=>(n%k+k)%k,st=[..."甲乙丙丁戊己庚辛壬癸"],br=[..."子丑寅卯辰巳午未申酉戌亥"],C=z=>mod(1-z,12),D=z=>br.indexOf(de.branchSource[z]),O=z=>mod(z+6,12),F=g=>mod(g+5,10);
 const src=[..."亥戌酉申未午巳辰卯寅丑子"],names=["諏訾","降婁","大梁","實沈","鶉首","鶉火","鶉尾","壽星","大火","折木","星紀","玄枵"];
 const months=src.map((z,i)=>({month:i+1,build:br[(i+2)%12],conjunction:z,name:names[i],computed:br[C((i+2)%12)]}));
 ok("all twelve chapter 8 month and conjunction labels exact",months.every(x=>x.conjunction===x.computed));
 const compare=qi.rows.map(x=>({i:x.i,qi:x.qi,B:x.B,G:x.G,H:C(x.B),old:x.general,match:x.G===C(x.B),phase:x.e}));
 ok("native monthly address matches all 12 odd qi and none of 12 even in frozen later general convention",compare.filter(x=>x.match).length===12&&compare.every(x=>x.match===(x.phase===1)));
 const byB=Object.fromEntries(trine.addresses.map(x=>[x.branch,x]));
 const rows=br.map((z,i)=>({z,C:br[C(i)],D:br[D(i)],DC:br[D(C(i))],CD:br[C(D(i))],O:br[O(i)],harmCandidate:br[O(C(i))],stage:byB[z].stage,partnerStage:byB[br[C(i)]].stage,trine:byB[z].trine,partnerTrine:byB[br[C(i)]].trine}));
 ok("C and D separately flip parity and their products preserve it",br.every((z,i)=>C(i)%2!==i%2&&D(i)%2!==i%2&&D(C(i))%2===i%2&&C(D(i))%2===i%2));
 ok("C D C equals D inverse",br.every((_,i)=>C(D(C(i)))===mod(i-5,12)));
 ok("noncommutation on all 12; product fixed addresses differ",rows.every(x=>x.DC!==x.CD)&&rows.filter(x=>x.z===x.DC).map(x=>x.z).join("")==="卯酉"&&rows.filter(x=>x.z===x.CD).map(x=>x.z).join("")==="辰戌");
 const monthGate=de.months.filter(x=>x.rank===x.pRank).map(x=>x.z);
 ok("DC fixed set equals frozen monthly de punishment meeting labels, not CD",monthGate.join("")==="卯酉");
 const trinePairs=[...new Set(rows.map(x=>[x.trine,x.partnerTrine].sort().join("")))].sort();
 ok("C preserves birth group and exchanges peak burial with no fixed trine",rows.every(x=>x.partnerStage===({"长生":"长生","旺":"墓","墓":"旺"})[x.stage]&&x.trine!==x.partnerTrine)&&trinePairs.length===2);
 const harmSrc=[..."未午巳辰卯寅丑子亥戌酉申"];
 ok("opposite of combination reproduces all twelve chapter 12 harm addresses",rows.every((x,i)=>x.harmCandidate===harmSrc[i]));
 const cat=["天地","日月","人民","金石","江河"],he=["甲寅","乙卯","丙寅","丁卯","戊寅","己卯","庚寅","辛卯","壬寅","癸卯"],li=["甲申","乙酉","丙申","丁酉","戊申","己酉","庚申","辛酉","壬申","癸酉"],scanLi=li.map((x,i)=>i===2?"甲申":x);
 const cycle=Array.from({length:60},(_,i)=>{const g=i%10,z=i%12;return{i,pillar:st[g]+br[z],g,z,cat:cat[Math.floor(g/2)],kind:[2,3].includes(z)?"合":[8,9].includes(z)?"離":"未指定",double:st[F(g)]+br[C(z)],opposite:st[g]+br[O(z)]}});
 const srcScore=arr=>arr.filter((x,i)=>cycle.some(y=>y.pillar===x&&y.cat===cat[Math.floor(i/2)])).length;
 ok("normalized he/li each ten labels and all categories",srcScore(he)===10&&srcScore(li)===10&&new Set(scanLi).size===9&&srcScore(scanLi)===9);
 ok("half sexagenary turn exchanges he and li with category preserved",cycle.filter(x=>x.kind!=="未指定").length===20&&cycle.filter(x=>x.kind!=="未指定").every(x=>{const t=cycle[(x.i+30)%60];return t.cat===x.cat&&t.pillar===x.opposite&&t.kind!==x.kind&&t.kind!=="未指定"}));
 ok("double stem/branch combination retains legal parity but moves all selected days outside source gates",cycle.filter(x=>x.kind!=="未指定").every(x=>cycle.find(t=>t.pillar===x.double)?.kind==="未指定"));
 const nCycle=cycle.filter(x=>x.kind!=="未指定").map(x=>({i:x.i,pillar:x.pillar,category:x.cat,kind:x.kind,opposite:x.opposite,double:x.double}));
 // D-to-H separate anchor conditional: advancing through 12 consecutive shichen from Jia/Ji midnight, no physical date claim.
 const hour=Array.from({length:10},(_,g)=>({stem:st[g],midnight:st[(2*g)%10]+"子",hourStems:Array.from({length:12},(_,j)=>st[(2*g+j)%10]).join("")}));
 ok("continuous sequential shichen from Jia-day or Ji-day has same anchor every five days",hour[0].midnight==="甲子"&&hour[5].midnight==="甲子"&&hour.every((x,g)=>x.midnight===hour[(g+5)%10].midnight));
 return{scope:"Chapter 8 monthly branch combinations, he/li day labels and chapter 12 explicit harm list, compared with frozen GZ766 de, GZ735 later zhongqi general, GZ749 stage. C,D,O are mathematical representations; no proof historical composition DC or identity with monthly de gate. Month conjunction label not actual computed lunar conjunction or solar longitude. Scan p38 日月離 first stem appears 甲, preserve tentative variant; Kyoto and Shidian give 丙; no critical-edition adjudication. D-to-H conditional on twelve continuous shichen, not attested daily historical practice.",checks,months,compare,rows,monthGate,trinePairs,he,li,scanLi,sourceScores:{he:srcScore(he),li:srcScore(li),scanLi:srcScore(scanLi)},cycle,nCycle,hour,sideAnchor:"立時之元、冬夏二至後、得甲己之日夜半、起甲子"};
}
const paths=["../原始证据/GZ766_五行大义中央移支空亡与四德双向门控实际输出_chatgpt.json","../原始证据/GZ735_京氏气址月将二倍速可逆与季土细分容量实际输出_chatgpt.json","../原始证据/GZ749_用户四生四墓土枢纽与跨文明三合四元素双坐标实际输出_chatgpt.json"];
console.log(JSON.stringify(run(...paths.map(x=>JSON.parse(readFileSync(new URL(x,import.meta.url),'utf8')))),null,2));
