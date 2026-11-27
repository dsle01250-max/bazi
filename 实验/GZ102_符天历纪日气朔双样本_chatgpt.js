// GZ102: Julian-date and near-epoch arithmetic; no ephemeris.
const mod=(a,m)=>(a%m+m)%m;
function j(y,m,d){let a=Math.floor((14-m)/12),Y=y+4800-a,M=m+12*a-3;return d+Math.floor((153*M+2)/5)+365*Y+Math.floor(Y/4)-32083}
const st="甲乙丙丁戊己庚辛壬癸",br="子丑寅卯辰巳午未申酉戌亥",gan=i=>st[mod(i,10)]+br[mod(i,12)];
const epochs=[14,15,16,17,18].map(d=>{let J=j(660,2,d);return{d,J,gan:gan(J+49),week:mod(J+1,7)}});
const cases=[[1113,1,14,165428],[1113,1,15,165428],[1268,8,6,222245]].map(([y,m,d,A])=>{let J=j(y,m,d);return{y,m,d,A,J,gan:gan(J+49),week:mod(J+1,7),epoch:J-A}});
const compare=epochs.flatMap(({d,J})=>[0,1].map(include=>({d,include,errors:cases.map(x=>x.J-J+include-x.A)})));
const rows=[1164,1240].map(y=>{let C=(y-660)*3652450,W=mod(C+398535,600000),R=mod(C,295306),P=C-R,corrected=mod(C+8257,295306),newmoon=mod(W-R-8257,600000),turn=mod(P+32568,275544);return{y,C,W,R,P,corrected,newmoon,turn,moonGan:gan(Math.floor(newmoon/10000)),withoutQi:mod(C-corrected,600000),wrongPlus:mod(W-R+8257,600000),month11:mod(newmoon+11*295306,600000)}});
const stars=["贪狼","巨门","禄存","文曲","廉贞","武曲","破军"];
if(cases[0].gan!=="戊申"||cases[2].gan!=="丙午"||cases[1].epoch!==cases[2].epoch||rows[0].newmoon!==232576||rows[0].turn!==40946||rows[0].month11!==480942||rows[1].newmoon!==20216||rows[1].turn!==155778)throw Error("GZ102 regression");
console.log(JSON.stringify({epochs,cases,compare,rows,correctedNewMoon1164:rows[0].newmoon+1309-3250,threshold1039:[6143/8400,7764/10000],stars:[...br].map((b,i)=>[b,stars[Math.min(i,12-i)]])},null,2));
