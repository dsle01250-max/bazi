function run(){
const mod=(x,n)=>((x%n)+n)%n, stem="甲乙丙丁戊己庚辛壬癸", branch="子丑寅卯辰巳午未申酉戌亥",gz=Array.from({length:60},(_,i)=>stem[i%10]+branch[i%12]);
const rows=[[1,11,"甲午","庭",30,null],[2,11,"甲子","門",30,29],[3,12,"甲午","巷",31,6],[4,13,"乙丑","術",30,null],[5,14,"乙未","郭門",1,21],[5,15,"丙申","野",30,null],[6,15,"丙寅","術",31,25],[7,17,"丁酉","巷",30,null],[8,17,"丁卯","門",30,null],[9,18,"丁酉","庭",30,16],[10,18,"丁卯","堂",31,32],[11,20,"戊戌","戶",1,35],[11,21,"己亥","室",30,28],[12,21,"己巳","堂",30,null]];
let day=0;const records=rows.map(([month,date,sexagenary,state,duration,slip])=>{let r={month,date,sexagenary,state,duration,slip,offset:day,expected:gz[(30+day)%60]};day+=duration;return r});
const lengths=[];for(let i=0;i<rows.length-1;i++){let [m,d,,,n]=rows[i],[m2,d2]=rows[i+1];if(m2===m+1)lengths.push(n+d-d2)}lengths.push(rows.at(-1)[4]+21-21);
const qi=[0,30,61,91,121,152,182,213,243,274,304,334],ordinary=records.filter(r=>r.duration!==1),shifts=ordinary.map((r,i)=>r.offset-qi[i]);
const interval=year=>{let lower=Math.max(0,...qi.map((v,k)=>v-k*year/12)),upper=Math.min(1,...qi.map((v,k)=>v+1-k*year/12));return {year,lower,upper,feasible:lower<upper-1e-9}};
const fits=[360,364,365,365.25,366].map(interval);
const hist=Object.fromEntries([...new Set(rows.map(r=>r[3]))].map(s=>[s,rows.filter(r=>r[3]===s).reduce((a,r)=>a+r[4],0)]));
const taiping=[["德",0,0],["德",1,1],["德",2,2],["德",3,3],["德",4,4],["德",5,6],["刑",6,0],["刑",7,1],["刑",8,2],["刑",10,4],["刑",11,6],["刑",0,6],["刑",5,0],["德",9,3]];
const tp=taiping.map(([role,b,read])=>({role,b,read,expected:role==="德"?Math.min(b,12-b):6-Math.min(b,12-b)}));
const checks=[day===365,records.every(r=>r.sexagenary===r.expected),lengths.join()==="30,29,30,29,30,29,30,29,30,29,30,30",lengths.reduce((a,b)=>a+b,0)===355,ordinary.length===12,Object.keys(hist).length===9,ordinary.reduce((a,r)=>a+r.duration,0)===363,shifts.every(v=>Math.abs(v)<=1),shifts.filter(v=>v===0).length===6,fits.filter(x=>x.feasible).map(x=>x.year).join()==="365,365.25",tp.filter(r=>r.read!==r.expected).length===3];
if(!checks.every(Boolean))throw Error(JSON.stringify({checks,lengths,shifts,fits,tp}));return {scope:"Cheng table 6 reconstructed data; no independent absolute ephemeris, missing slips retained; Taiping explicit named roles only",records,day,lengths,lunarYear:lengths.reduce((a,b)=>a+b,0),hist,qi,shifts,fits,tp,checks};
}
console.log(JSON.stringify(run(),null,2));
