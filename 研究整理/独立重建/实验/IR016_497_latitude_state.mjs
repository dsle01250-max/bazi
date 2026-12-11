function run(input){
function encode(b,bnext,max,mode="trend"){
  if(!b||!bnext||Math.sign(b)!==Math.sign(bnext)||b===bnext||Math.abs(b)>max)throw Error("ambiguous interval or boundary");
  let away=Math.abs(bnext)>Math.abs(b), q=6*Math.abs(b)/max;
  let reverse=mode==="trend"?!away:mode==="alwaysReverse"?true:mode==="literalP28"?b<0&&away:false;
  let u=reverse?6-q:q;
  return {wind:(b>0?"北":"南")+(bnext>b?"升":"降"),away,q,u,step:Math.min(6,Math.floor(u)+1),fraction:u-Math.min(5,Math.floor(u))};
}
const rows=input.map(r=>{
  let t=encode(r.text,r.next,r.max),h=encode(r.ht,r.next,r.max);
  return {id:r.id,text:t,ht:h,observedStep:r.step,observedFraction:r.frac,textFractionError:t.fraction-r.frac,htFractionError:h.fraction-r.frac,htLatitudeError:r.ht-r.text,almLatitudeError:r.alm-r.text,forward:encode(r.text,r.next,r.max,"alwaysForward").step,reverse:encode(r.text,r.next,r.max,"alwaysReverse").step,literalP28:encode(r.text,r.next,r.max,"literalP28").step}
});
const score=k=>rows.filter(r=>(typeof r[k]==="object"?r[k].step:r[k])===r.observedStep).length;
const scores=Object.fromEntries(["text","ht","forward","reverse","literalP28"].map(k=>[k,score(k)]));
const mae=k=>rows.reduce((s,r)=>s+Math.abs(r[k]),0)/rows.length;
const checks={historicalStep:scores.text===5,htStep:scores.ht===5,forwardNegative:scores.forward===4,reverseNegative:scores.reverse===1,literalP28Negative:scores.literalP28===2,htLatitudeBetter:mae("htLatitudeError")===2&&mae("almLatitudeError")===17,textFractionNear:rows.every(r=>Math.abs(r.textFractionError)<0.04),saturnDiscrepancy:Math.abs(rows[0].htFractionError)>0.3,signTrend:rows.map(r=>r.ht.wind).join(",")==="南升,北升,北升,南降,南降"};
if(!Object.values(checks).every(Boolean))throw Error(JSON.stringify({checks,rows,scores}));
return {scope:"conditional state encoder, not independent A16 latitude generation; table 4 maximum and printed latitude, table 3 ten-day comparison",input,rows,scores,maeHT:mae("htLatitudeError"),maeAlm:mae("almLatitudeError"),checks};
}
const input=[
  {
    "id": "土",
    "text": -185,
    "ht": -176,
    "alm": -171,
    "next": -174,
    "max": 186,
    "step": 1,
    "frac": 0.02
  },
  {
    "id": "木",
    "text": 55,
    "ht": 55,
    "alm": 61,
    "next": 58,
    "max": 123,
    "step": 3,
    "frac": 0.7
  },
  {
    "id": "火",
    "text": 65,
    "ht": 65,
    "alm": 79,
    "next": 78,
    "max": 263,
    "step": 2,
    "frac": 0.5
  },
  {
    "id": "金",
    "text": -39,
    "ht": -38,
    "alm": -22,
    "next": -66,
    "max": 536,
    "step": 1,
    "frac": 0.39999999999999997
  },
  {
    "id": "水",
    "text": -98,
    "ht": -98,
    "alm": -132,
    "next": -118,
    "max": 258,
    "step": 3,
    "frac": 0.30000000000000004
  }
];
console.log(JSON.stringify(run(input),null,2));
