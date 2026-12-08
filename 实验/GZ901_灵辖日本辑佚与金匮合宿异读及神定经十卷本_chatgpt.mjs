function run(){
const m=x=>(x%12+12)%12;
const rows=[{month:4,B:5,H:8,name:"傳送",nameAddr:8},{month:10,B:11,H:2,name:"功曹",nameAddr:2},{month:11,B:0,H:1,name:"大吉",nameAddr:1},{month:12,B:1,H:1,name:"神后",nameAddr:0}];
let fit=[1,-1].flatMap(s=>Array.from({length:12},(_,k)=>({s,k,match:rows.filter(r=>m(s*r.B+k)===r.H).length}))).sort((a,b)=>b.match-a.match);
let best=fit.filter(r=>r.match===fit[0].match),names=rows.filter(r=>m(1-r.B)===r.nameAddr).length,duplicate=rows[2].H===rows[3].H;
let tests=[best.length===1,best[0].s===-1&&best[0].k===1,best[0].match===3,names===4,duplicate,rows[3].H!==rows[3].nameAddr,rows.filter(r=>m(1-r.B)===r.H).length===3];
if(!tests.every(Boolean))throw Error(JSON.stringify(tests));return {scope:"Kyoto electronic excerpt, four explicit month rows only; conditional conventional name addresses, no historical ephemeris",rows:rows.map(r=>({...r,canonical:m(1-r.B),hVsName:m(r.H-r.nameAddr)})),fit,best,nameMatch:names,duplicate,tests};
}
console.log(JSON.stringify(run(),null,2));
