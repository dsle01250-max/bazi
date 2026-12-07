// GZ891 independent research, frozen GZ888 slice, no formal engine mutation.
const frozen=[
  {
    "term": "冬至",
    "c": 0,
    "d": 0,
    "day": 39.99999999999999
  },
  {
    "term": "小寒",
    "c": 14.708717488403991,
    "d": 17.93081090966196,
    "day": 40.338636655517696
  },
  {
    "term": "大寒",
    "c": 58.834869953615964,
    "d": 70.6184962165865,
    "day": 41.333682648094175
  },
  {
    "term": "立春",
    "c": 132.37845739563588,
    "d": 154.7488136545895,
    "day": 42.92254605579961
  },
  {
    "term": "雨水",
    "c": 235.33947981446386,
    "d": 264.79802611336436,
    "day": 45.00090700875097
  },
  {
    "term": "惊蛰",
    "c": 367.7179372100998,
    "d": 393.0329016384815,
    "day": 47.42271768911202
  },
  {
    "term": "春分",
    "c": 529.5138295825435,
    "d": 529.5107134313886,
    "day": 49.99979766890674
  },
  {
    "term": "清明",
    "c": 367.69585130690484,
    "d": 393.0127509659247,
    "day": 52.57766287127622
  },
  {
    "term": "谷雨",
    "c": 235.32181115823616,
    "d": 264.7799150737653,
    "day": 54.99943503165692
  },
  {
    "term": "立夏",
    "c": 132.36520598637537,
    "d": 154.73406931146906,
    "day": 57.077732402049676
  },
  {
    "term": "小满",
    "c": 58.826035791322745,
    "d": 70.60811386135823,
    "day": 58.66651343038039
  },
  {
    "term": "芒种",
    "c": 14.704300573078042,
    "d": 17.92545406163183,
    "day": 59.6614645125282
  },
  {
    "term": "夏至",
    "c": 0,
    "d": 0,
    "day": 60
  },
  {
    "term": "小暑",
    "c": 14.708717488403991,
    "d": 17.93081090966196,
    "day": 59.66136334448231
  },
  {
    "term": "大暑",
    "c": 58.834869953615964,
    "d": 70.6184962165865,
    "day": 58.66631735190582
  },
  {
    "term": "立秋",
    "c": 132.37845739563588,
    "d": 154.7488136545895,
    "day": 57.077453944200386
  },
  {
    "term": "处暑",
    "c": 235.33947981446386,
    "d": 264.79802611336436,
    "day": 54.999092991249015
  },
  {
    "term": "白露",
    "c": 367.7179372100998,
    "d": 393.0329016384815,
    "day": 52.57728231088798
  },
  {
    "term": "秋分",
    "c": 529.5138295825435,
    "d": 529.5107134313886,
    "day": 50.00020233109326
  },
  {
    "term": "寒露",
    "c": 367.69585130690484,
    "d": 393.0127509659247,
    "day": 47.4223371287238
  },
  {
    "term": "霜降",
    "c": 235.32181115823616,
    "d": 264.7799150737653,
    "day": 45.00056496834306
  },
  {
    "term": "立冬",
    "c": 132.36520598637537,
    "d": 154.73406931146906,
    "day": 42.92226759795032
  },
  {
    "term": "小雪",
    "c": 58.826035791322745,
    "d": 70.60811386135823,
    "day": 41.33348656961961
  },
  {
    "term": "大雪",
    "c": 14.704300573078042,
    "d": 17.92545406163183,
    "day": 40.3385354874718
  }
];
function experiment(frozen){
 const q=91.3109, rows=frozen.map((r,i)=>{const a=i%12,x=q*Math.min(a,12-a)/6,summer=i>6&&i<18,k=summer?400:517,u=x+x*(q-x)/k,t=q-u,delta=t*(2*q-t)*1000/348856,sign=summer?1:-1,mid=sign*delta/23.9,ch=(r.day-50)/10,cc=sign*(24-16*r.c/353)/23.9,cd=sign*(24-16*r.d/353)/23.9;return {term:r.term,x,k,u,t,delta,mid,ch,cc,cd,diff:mid-ch}});
 const stat=key=>({rms:Math.sqrt(rows.reduce((s,r)=>s+(r[key]-r.ch)**2,0)/rows.length),max:Math.max(...rows.map(r=>Math.abs(r[key]-r.ch)))});
 const stats={native:stat("mid"),constant:stat("cc"),fixed:stat("cd")}, central=200*363/7290, centralMismatch=10-central;
 const asym={winter:63,summer:41,mean:52,oneWinterAtSummer:37,oneSummerAtWinter:59,atEquinox:50};
 const exactAffine=Array.from({length:5},(_,i)=>[-1,-.5,0,.5,1][i]).map(g=>({g,dual:50+10*g,single:50+10*g}));
 const tests={length:rows.length===24,solstice:Math.abs(rows[0].delta-23.9)<.0001&&Math.abs(rows[12].delta-23.9)<.0001,equinox:rows[6].delta===0&&rows[18].delta===0,seasonalAsym:Math.abs(rows[3].delta-rows[9].delta)>.1,distinctCurves:stats.native.max>.01,correctedBetter:stats.fixed.rms<stats.constant.rms,centralNotIdentical:centralMismatch>0,asymRefutation:asym.mean!==asym.atEquinox&&asym.oneWinterAtSummer!==asym.summer,conditionalAffine:exactAffine.every(r=>r.dual===r.single)};
 if(!Object.values(tests).every(Boolean))throw Error(JSON.stringify(tests));
 return {scope:"continuous nominal equal-term phase proxy, no dated solar correction or integer rounding",sourceBlob:"55371980394e8f8ced3f3865801c7848221c104a",q,rows,stats,central,centralMismatch,centralMismatchMinutes:centralMismatch*14.4,atA10:{rmsMinutes:stats.native.rms*144,maxMinutes:stats.native.max*144},asym,exactAffine,tests};
}
console.log(JSON.stringify(experiment(frozen),null,2));
