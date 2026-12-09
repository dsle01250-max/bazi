function run(){
const r=Math.PI/180,mod=x=>(x%360+360)%360,wrap=x=>mod(x+180)-180,e=23+35/60,p=21;
const a=x=>mod(Math.atan2(Math.cos(e*r)*Math.sin(x*r),Math.cos(x*r))/r),f=x=>mod(a(x)-Math.asin(Math.tan(p*r)*Math.tan(Math.asin(Math.sin(e*r)*Math.sin(x*r))))/r);
const rows=[[2,290,213],[3,85,344],[4,79,337],["4图",79,343],[16,127+9/60,48]].map(([id,A,M])=>({id,A,M,OA:wrap(f(A)-90-a(M)),RA:wrap(a(A)-90-a(M)),uniform:wrap(A-90-M)}));
const roles=[[290,2],[213,272],[122,213],[152,213],[152,212]].map(([x,y])=>({x,y,OA:mod(f(y)-f(x)),RA:mod(a(y)-a(x)),longitude:mod(y-x)}));
const sourceTable={OA:360+1+32/60-(300+37/60),RA:360+2+11/60-(300+46/60)};
const checks=[rows.slice(0,3).every(x=>Math.abs(x.OA)<0.5),rows.slice(0,3).every(x=>Math.abs(x.RA)>9),rows.slice(0,3).every(x=>Math.abs(x.uniform)>=11),Math.abs(rows[3].OA)>5,Math.abs(rows[4].OA)>13,Math.abs(roles[0].OA-sourceTable.OA)<.02,Math.abs(roles[1].RA-sourceTable.RA)<.02,roles[2].longitude===91&&roles[3].longitude===61&&roles[4].longitude===60];if(!checks.every(Boolean))throw Error("assertion failed");return {parameters:{e,p},rows,roles,sourceTable,checks};}
console.log(JSON.stringify(run(),null,2));
