import fs from 'node:fs';
const paths=[
  "原始证据/GZ830_崇天历原生日躔复算与庆历甲申过宫逆推实际输出_chatgpt.json",
  "原始证据/GZ887_崇天昏晓中星与六千分昼夜门控双表对照实际输出_chatgpt.json"
];
function run(old,table){
const F=Number(old.constants.F),P=old.constants.P,Y=old.constants.Y,mod=(x,n)=>(x%n+n)%n,wrap=x=>mod(x+P/2,P)-P/2,checks=[],ok=(b,s)=>{if(!b)throw Error(s);checks.push(s)};
const hw=[25,7,11,10,16,17,9,16,12,15,11,18,1,10,34,2,14,7,18,18,17,12,9,16,5,4,19,10],H=hw.reduce((a,b)=>a+b,0);
const at=(s,width)=>width.slice(0,old.ns.indexOf(s[0])).reduce((a,b)=>a+b,0)+Number(s.slice(1));
const alt={0:"壁0",9:"翼2",13:"氐12",18:"斗6"};
const native=table.rows.map((x,i)=>{
const phase=i*Y/24,h=(i%12)*Y/24,z=h<=91.32?h:182.62-h,c=500*z*z/7873,d=c+c*(529.5-c)/2350,m=i>=6&&i<18?1853.25+d:2912.25-d;
const k=300/8698,distZ=m*k,distM=P/2-distZ,day=100*(1-2*m/F)-5;
const mTable=(6000-x.songDay-300)*F/12000,zTable=mTable*k,meanZ=mTable*P/F;
const a=at(x.dawnStar,old.rw),b=at(x.duskStar,old.rw),bs=at(alt[i]??x.duskStar,old.rw);
const err=(aa,bb,zz,p)=>mod(bb-aa,p)-(p-2*zz);
const ha=at(x.dawnStar,hw),hb=at(alt[i]??x.duskStar,hw);
return {term:x.term,phase,z,c,d,m,distZ,distM,day,dayTable:x.songDay/60,dayError:day-x.songDay/60,distZTable:zTable,meanZ,coeffEffect:2*(zTable-meanZ),nativeRes:err(a,b,distZ,P),tableRes:err(a,b,zTable,P),songVariantRes:err(a,bs,zTable,P),songWidthNonclosedDiagnostic:err(ha,hb,zTable,H),dusk:x.duskStar,songDusk:alt[i]??x.duskStar,dawn:x.dawnStar,solarFromDusk:mod(b-distM,P),solarFromDawn:mod(a-P/2-distZ,P),solarFromSongDusk:mod(bs-distM,P)};
});
const rms=a=>Math.sqrt(a.reduce((s,x)=>s+x*x,0)/a.length),stat=k=>({rms:rms(native.map(x=>x[k])),max:Math.max(...native.map(x=>Math.abs(x[k])))});
const sum={P,F,H,coeff:300/8698,meanCoeff:P/F,relative:(300/8698)/(P/F)-1,coeffMax:Math.max(...native.map(x=>Math.abs(x.coeffEffect))),day:stat("dayError"),native:stat("nativeRes"),sameTable:stat("tableRes"),songVariant:stat("songVariantRes"),songWidthNonclosedDiagnostic:stat("songWidthNonclosedDiagnostic"),winter:native[0]};
ok(native.length===24,"24 frozen term rows");ok(Math.abs(native[0].day-40)<1e-9&&Math.abs(native[12].day-60)<1e-9,"solstice day length");
ok(native.every(x=>Math.abs(wrap(x.solarFromDusk-x.solarFromDawn-x.nativeRes))<1e-8),"two inverse solar anchors difference equals closure residual modulo P");
ok(Math.abs(native[0].tableRes-native[0].songVariantRes-4)<1e-10,"wall variant exactly four degrees");ok(sum.coeffMax<0.01,"native coefficient effect < .01 ancient degree");
ok(Object.keys(alt).length===4,"four independently read Huangyou variants");ok(H===363&&H<P,"Huangyou integer widths nonclosed");ok(Math.abs(native[0].distZ+native[0].distM-P/2)<1e-9,"distance complement");
return {scope:"conditional source formula at nominal equal term phases; no dated historical ephemeris; Huangyou variants not used to modify Jingyou; 363 ring diagnostic is not physical",hw,alt,native,sum,checks};}
console.log(JSON.stringify(run(...paths.map(p=>JSON.parse(fs.readFileSync(p,'utf8')))),null,2));
