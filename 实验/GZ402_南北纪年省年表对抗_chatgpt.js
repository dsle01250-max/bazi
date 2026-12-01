// GZ402. c is current Saka year, k is expired Kali year. Solar-start label tests, not exact-date mean Jupiter position.
const m=x=>((x-1)%60+60)%60+1;
const J=c=>c+Math.floor((22*c+4291)/1875);
const B=c=>c+Math.floor((44*(c-1)+8589)/3750);
const S=c=>c+11;
const SS=c=>{let k=c+3178;return k+27+Math.floor(c>=1424?117*k/10000:211*k/18000)};
const rows=[[232,57],[317,23],[402,49],[487,15],[572,41],[658,8],[743,34],[828,60],[913,26],[999,53],[1084,19],[1169,34],[1254,11],[1340,38],[1425,4],[1510,39],[1595,56],[1680,22],[1766,49]];
const ssrows=[[234,59],[319,25],[404,51],[490,18],[575,44],[660,10],[746,37],[831,3],[916,29],[1002,56],[1087,22],[1172,48],[1258,15],[1343,41],[1437,16],[1522,42],[1608,9],[1693,35],[1779,2]];
const out={stats:{},rows:{}};
for(let [label,F,R] of [["J",J,rows],["B",B,rows],["SS",SS,ssrows]]){
out.stats[label]={prevJump:R.filter(([c])=>F(c)-F(c-1)===2).length,nextJump:R.filter(([c])=>F(c+1)-F(c)===2).length,arrive:R.filter(([c,k])=>m(F(c))===k).length,literalSkip:R.filter(([c,k])=>F(c+1)-F(c)===2&&m(F(c)+1)===k).length,prevSkip:R.filter(([c,k])=>F(c)-F(c-1)===2&&m(F(c)-1)===k).length};
out.rows[label]=R.map(([c,k])=>({c,k,current:m(F(c)),prev:m(F(c-1)),next:m(F(c+1)),prevDelta:F(c)-F(c-1),nextDelta:F(c+1)-F(c)}))
}
out.cases=[[727,17,"Govinda"],[731,21,"Radhanpur start only"],[1085,16,"Rudra expired sensitivity"],[1084,16,"Rudra literal"],[1114,45,"Gadag"],[1172,43,"Kanchi"],[1175,46,"Hoysala"],[1136,7,"Ramappa"],[1196,7,"Kotagiri"]].map(([c,k,name])=>({c,k,name,J:m(J(c)),B:m(B(c)),S:m(S(c)),SS:m(SS(c))}));
const jdn=(y,m,d)=>{let a=Math.floor((14-m)/12),Y=y+4800-a,M=m+12*a-3;return d+Math.floor((153*M+2)/5)+365*Y+Math.floor(Y/4)-32083};
out.dates=[[804,4,4],[1163,1,19],[1191,6,23],[1249,6,8],[1253,3,1],[1213,3,31],[1273,12,31]].map(d=>({d,jdn:jdn(...d),week:["Mon","Tue","Wed","Thu","Fri","Sat","Sun"][jdn(...d)%7]}));
out.diffs=[];for(let c=1;c<=1875;c++)if(J(c)!==B(c))out.diffs.push(c);
out.ssd=[];for(let c=831;c<=1823;c++)if(SS(c+1)-SS(c)===2)out.ssd.push(c);
out.epochs=[906,907,908,909,910,1162,1163,1900,2026].map(y=>({y,c:y-77,J:m(J(y-77)),S:m(S(y-77)),SS:m(SS(y-77))}));
out.example211vs214=[211*3412-108,214*3412-108];
console.log(JSON.stringify(out,null,2));