function run(){
const rows=[{year:1113,body:"Moon",x:24508,z:8},{year:1113,body:"Venus",x:30733,z:10,face:0},{year:1268,body:"Mercury",x:13640,z:4,claim:"Mercury"},{year:1268,body:"Venus",x:17520,z:5,claim:"Jupiter"}];
const mod=(x,m)=>(x%m+m)%m,z=x=>Math.floor(mod(x,36000)/3000),f=x=>Math.floor(mod(x,3000)/1000);
const scan=pred=>{const a=[];for(let d=-3000;d<=3000;d++)if(pred(d))a.push(d);return {min:a[0]??null,max:a.at(-1)??null,count:a.length}};
const keep=(rs,d)=>rs.every(r=>z(r.x+d)===r.z);
const intervals={y1113:scan(d=>keep(rows.slice(0,2),d)),y1268:scan(d=>keep(rows.slice(2),d)),joint:scan(d=>keep(rows,d)),jointFace:scan(d=>keep(rows,d)&&f(rows[1].x+d)===0)};
const order=["Mars","Sun","Venus","Mercury","Moon","Saturn","Jupiter"];
const faces=Array.from({length:12},(_,i)=>Array.from({length:3},(_,j)=>order[(i*3+j)%7]));
const equal={4:faces[4].map(r=>[r,10]),5:faces[5].map(r=>[r,10])};
const egypt={4:[["Jupiter",6],["Venus",5],["Saturn",7],["Mercury",6],["Mars",6]],5:[["Mercury",7],["Venus",10],["Jupiter",4],["Mars",7],["Saturn",2]]};
const ptolemy={4:[["Jupiter",6],["Mercury",7],["Saturn",6],["Venus",6],["Mars",5]],5:[["Mercury",7],["Venus",6],["Jupiter",5],["Saturn",6],["Mars",6]]};
const chaldean=(night)=>{const s=night?["Mercury","Saturn"]:["Saturn","Mercury"];return {4:["Jupiter","Venus",...s,"Mars"].map((r,i)=>[r,8-i]),5:["Venus",...s,"Mars","Jupiter"].map((r,i)=>[r,8-i])}};
const models={equal,egypt,ptolemy,chaldeanDay:chaldean(false),chaldeanNight:chaldean(true)};
function lord(table,x){let q=mod(x,3000);for(const [r,w] of table[z(x)]??[]){if(q<w*100)return r;q-=w*100;}return null}
const rr=rows.slice(2);const result=Object.fromEntries(Object.entries(models).map(([name,t])=>[name,{table:t,each:rr.map(r=>scan(d=>keep([r],d)&&lord(t,r.x+d)===r.claim)),joint:scan(d=>keep(rr,d)&&rr.every(r=>lord(t,r.x+d)===r.claim)),zero:rr.map(r=>lord(t,r.x))}]));
let checks=0;function a(x){if(!x)throw Error("check "+checks);checks++}
a(intervals.joint.count===988);a(intervals.jointFace.count===775);a(result.equal.joint.count===0);a(result.egypt.joint.count===0);a(result.ptolemy.joint.min===-1040&&result.ptolemy.joint.max===-721);a(result.chaldeanDay.joint.min===460&&result.chaldeanDay.joint.max===479);a(result.chaldeanNight.joint.min===80&&result.chaldeanNight.joint.max===459);a(Object.values(models).every(t=>Object.values(t).every(r=>r.reduce((s,x)=>s+x[1],0)===30)));a(faces[10][0]==="Venus");a(result.chaldeanNight.zero[0]==="Mercury"&&result.chaldeanNight.zero[1]==="Mars");
return {units:"centidegrees; half-open intervals; 1268 recorded night; approximate longitudes from Yano Table 3 column I; conditional not independent ephemeris",rows,intervals,result,checks};
}
console.log(JSON.stringify(run(),null,2));
