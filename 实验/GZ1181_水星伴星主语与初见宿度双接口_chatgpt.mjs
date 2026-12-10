import {readFileSync} from 'node:fs';
function examine(x){
const names=["水","金","火","木","土"],scale=365.25/360;
const rows=names.map((n,i)=>({n,lon:Math.abs(x.geocentricLongitudeRelativeToSunAtMinus12[i]),elong:x.elongations[i]}));
const gates=[36,40,46].map(upper=>({upper,modernLon:rows.filter(r=>r.n!=="水"&&r.lon>18&&r.lon<upper).map(r=>r.n),scaledLon:rows.filter(r=>r.n!=="水"&&r.lon*scale>18&&r.lon*scale<upper).map(r=>r.n),scaledElong:rows.filter(r=>r.n!=="水"&&r.elong*scale>18&&r.elong*scale<upper).map(r=>r.n),oldTangNoFire:rows.filter(r=>["金","木","土"].includes(r.n)&&r.lon*scale>18&&r.lon*scale<upper).map(r=>r.n)}));
const fireOnly={allFour:["火"].some(n=>["木","火","土","金"].includes(n)),oldTangQichun:["火"].some(n=>["木","土","金"].includes(n))};
const tests=[...gates.flatMap(g=>[g.modernLon.join()==="金,火",g.scaledLon.join()==="金,火",g.scaledElong.join()==="金,火",g.oldTangNoFire.join()==="金"]),fireOnly.allFour,!fireOnly.oldTangQichun,17<18,x.geocentricLongitudeRelativeToSunAtMinus12.every(a=>a<0)];
if(!tests.every(Boolean))throw Error("assertion failed");
return {rows,scale,gates,fireOnly,initialMercuryNative:17,lowerNative:18,initialModernProxy:17/scale,lowerModernProxy:18/scale,testsPassed:tests.length,testsTotal:tests.length,phaseApplicability:"NOT_ESTABLISHED; winter observation date outside exception bands; native mean event date not recovered",interpretation:"conditional numeric masks only; native coordinate, epoch, companion visibility, and endpoints not recovered"};
}
const x=JSON.parse(readFileSync(process.argv[2]||"原始证据/GZ1180_庆历三年五星晨方与地平东方独立判别实际输出_chatgpt.json",'utf8'));console.log(JSON.stringify(examine(x),null,2));
