// GZ854 exact V8 function; Node replay from repository root
import fs from 'node:fs';
function experiment(old,exceptions){
 const E="木火土金水",B="子丑寅卯辰巳午未申酉戌亥",mod=(x,n=12)=>(x%n+n)%n,A=[8,11,5,2,5],stages=["dbugs-len","mngal-gnas","lus-rdzogs","btsas-pa","khrus-byed","gos-gyon","las-byed","dar-ba","gud-pa","na-ba","shi-ba","dur-zhugs"],cn=["受气","胎","养","长生","沐浴","冠带","临官","帝旺","衰","病","死","墓"];
 const table=[[4,5,6,7,8,9,10,11,0,1,2,3],[1,2,3,4,5,6,7,8,9,10,11,0],[7,8,9,10,11,0,1,2,3,4,5,6],[10,11,0,1,2,3,4,5,6,7,8,9],[7,8,9,10,11,0,1,2,3,4,5,6]];
 const stage=(e,b)=>mod(b-A[e]),good=k=>k>=2&&k<=7,weights=["OX","OX","O","OO","O","OOO","OO","OOO","XX","X","XX","X"];
 const rows=Array.from({length:5},(_,e)=>Array.from({length:12},(_,b)=>({element:E[e],branch:B[b],k:stage(e,b),tib:stages[stage(e,b)],cn:cn[stage(e,b)],good:good(stage(e,b)),peb:weights[stage(e,b)]}))).flat();
 const comp=(birth,sign=1)=>rows.filter(x=>x.k===mod(sign*(B.indexOf(x.branch)-birth[E.indexOf(x.element)])+3)).length;
 const cnSoil=[[1],[2],[],[3],[4,11],[5],[6],[7],[8,9],[10],[11],[0]]; // Wuxing Dayi main itinerary: corrected below, burial relocation separately.
 const soilMain=[[1],[2],[],[3],[4],[5],[6],[7],[8,9],[10],[11],[0]];
 const models={ancientFour:rows.filter(x=>x.element!=="土"&&x.k===table[E.indexOf(x.element)][B.indexOf(x.branch)]).length,waterEarth:comp([11,2,8,5,8]),fireEarth:comp([11,2,2,5,8]),soilSi:comp([11,2,5,5,8]),yinReverse:comp([6,9,9,0,3],-1),soilMainMatch:rows.filter(x=>x.element==="土"&&soilMain[B.indexOf(x.branch)].includes(x.k)).length,soilBurialRelocation:rows.filter(x=>x.element==="土"&&cnSoil[B.indexOf(x.branch)].includes(x.k)).length};
 const fixtures=[["木","巳",9],["土","寅",9],["土","申",3],["火","午",7],["土","寅",9],["金","戌",8],["水","戌",5],["金","寅",0]].map(([e,b,k])=>({e,b,k,got:stage(E.indexOf(e),B.indexOf(b)),match:stage(E.indexOf(e),B.indexOf(b))===k}));
 const ex=exceptions.cases.map(([mode,e,b,p])=>({mode,e,b,p,k:stage(E.indexOf(e),B.indexOf(b)),match:stage(E.indexOf(e),B.indexOf(b))===(mode==="生"?3:10)}));
 const modeExample={roles:["木","土","土","火"],carriers:["巳","寅","申","午"]}; const evalMode=bs=>modeExample.roles.map((e,i)=>{const k=stage(E.indexOf(e),B.indexOf(bs[i]));return {e,b:bs[i],k,good:good(k),peb:weights[k]}});
 const modes={separate:evalMode(modeExample.carriers),allYear:evalMode(Array(4).fill(modeExample.carriers[0]))};
 const changed=rows.filter(x=>old.stage[x.k]!==weights[x.k]);const checks={table60:rows.every(x=>x.k===table[E.indexOf(x.element)][B.indexOf(x.branch)]),birth:models.waterEarth===60,fireEarth:models.fireEarth===48,siEarth:models.soilSi===48,reverse:models.yinReverse===0,soil:models.soilMainMatch===0&&models.soilBurialRelocation===1,fixtures:fixtures.every(x=>x.match),exceptionAnchors:ex.length===10&&ex.every(x=>x.match),sixEach:E.split("").every(e=>rows.filter(x=>x.element===e&&x.good).length===6),correction:changed.length===10&&old.alt.every((v,i)=>v===weights[i]),modeDifference:modes.separate.filter((x,i)=>x.k!==modes.allYear[i].k).length===3};
 if(!Object.values(checks).every(Boolean))throw Error(JSON.stringify({checks,models,fixtures,ex,changed,modes}));
 return {scope:"Symbolic animal labels only. Tibetan anchor rules from Tsheng Pa.8r and Table19. Chinese water-earth forward ring is a reconstructed candidate consistent with Wuxing Jingji anchors, not claim every Chinese text uses same ring. Four-role example used for mode stress test, not actual natal chart. No real calendar or personal prognoses.",stages,cn,A,table,weights,rows,models,fixtures,ex,modes,changed,oldWeightSensitivity:old.totals.variantChanged,checks};
}
const old=JSON.parse(fs.readFileSync('原始证据/GZ853_藏汉十二生衰语义与筹子复合触发链实际输出_chatgpt.json','utf8'));
const ex=JSON.parse(fs.readFileSync('原始证据/GZ616_生死覆写与纳音主客实际输出_chatgpt.json','utf8'));
console.log(JSON.stringify(experiment(old,ex),null,2));
