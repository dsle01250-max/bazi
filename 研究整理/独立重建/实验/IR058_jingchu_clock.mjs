// IR058: frozen IR057 result 993a264f4eb1d0639b5c6fd90cc5d1ba8ad20e26; decimal small remainders rounded to 6 places upstream.
// 原术 宋书12 / 晋书18; carry normalization explicit.
const input=[{"year":434,"month":7,"gate":true,"day":16,"small":1121.271493,"integerSmall":1121,"reported":"卯","seasonal":[["白露",-2,962,16],["處暑",13,935,16]]},{"year":436,"month":12,"gate":true,"day":16,"small":3289.136564,"integerSmall":3289,"reported":"酉","seasonal":[["小寒",1,1235,16],["大寒",-14,1192,16]]},{"year":437,"month":12,"gate":false,"day":16,"small":2489.852679,"integerSmall":2489,"reported":"戌半","seasonal":[["大寒",5,1192,16],["大寒",5,1192,16]]},{"year":437,"month":11,"gate":true,"day":16,"small":4045.591743,"integerSmall":4045,"reported":"戌半","seasonal":[["冬至",5,1245,16],["冬至",5,1245,16]]},{"year":438,"month":5,"gate":true,"day":15,"small":3792.578544,"integerSmall":3793,"reported":"戌","seasonal":[["夏至",0,798,15],["夏至",0,798,15]]},{"year":440,"month":9,"gate":true,"day":16,"small":95.917647,"integerSmall":96,"reported":"子少","seasonal":[["霜降",4,1133,15],["霜降",4,1133,15]]}];
const D=4559,B='子丑寅卯辰巳午未申酉戌亥',suffix=['','強','少弱','少','少強','半弱','半','半強','太弱','太','太強','一辰弱'];
const mod=(x,n)=>((x%n)+n)%n;
function native(s){
 const a=12*s, q=Math.floor(a/D),r=a-q*D;
 const b=4*r,k=Math.floor(b/D),u=b-k*D;
 const v=3*u/D,strong=Math.floor(v+0.5);
 const tick=12*q+3*k+strong, j=mod(tick,144);
 const branch=B[Math.floor(j/12)],part=j%12;
 return {q,k,strong,tick,j,carry:Math.floor(tick/12)!==q,exact:branch+suffix[part],centeredWeak:part===11?B[mod(Math.floor(j/12)+1,12)]+'弱':branch+suffix[part],coarseNearest:B[mod(Math.floor(j/12+0.5),12)],hour:s*24/D,quantizedHour:j/6,errorMinutes:(tick/6-s*24/D)*60};
}
const rows=input.map(x=>{
 const n=native(x.small),tr=native(x.integerSmall),targetBranch=B.indexOf(x.reported[0]),targetPart=x.reported.endsWith('半')?6:x.reported.endsWith('少')?3:null;
 const targetHour=2*targetBranch+(targetPart??0)/6;
 const shift=targetPart===null?null:targetHour-n.hour;
 return {...x,native:n,integer:tr,targetHour,targetPart,strictMatch:n.exact===x.reported,coarseMatch:targetPart===null?n.coarseNearest===x.reported:n.exact===x.reported,shiftMinutes:shift===null?null:shift*60,shiftIntervalMinutes:shift===null?null:[(shift-1/12)*60,(shift+1/12)*60]};
});
const elig=rows.filter(x=>x.gate),fine=elig.filter(x=>x.targetPart!==null);
const interval=[Math.max(...fine.map(x=>x.shiftIntervalMinutes[0])),Math.min(...fine.map(x=>x.shiftIntervalMinutes[1]))];
const minMaxResidual=Math.abs(fine[0].shiftMinutes-fine[1].shiftMinutes)/2;
// exhaustive integer-small-remainder audit: literal staged quantization equals nearest 1/144 day.
let disagreement=0,maxAbsError=0,counts=Array(144).fill(0);
for(let s=0;s<D;s++){const n=native(s);if(n.tick!==Math.floor(s*144/D+0.5))disagreement++;maxAbsError=Math.max(maxAbsError,Math.abs(n.errorMinutes));counts[n.j]++}
const checks={all_integer_quantizers_equal:disagreement===0,integer_error_under_five_minutes:maxAbsError<5,all_labels_reachable:counts.every(x=>x>0),integer_truncation_same_tick:rows.every(x=>x.native.tick===x.integer.tick),explicit_fine_pair_common_shift:interval[0]<=interval[1],all_exact:elig.every(x=>x.strictMatch),all_coarse_plus_explicit:elig.every(x=>x.coarseMatch)};
console.log(JSON.stringify({scope:'native radix 12*4*3 with nearest final digit; 144 nominal bins/day; coarse plain labels only a candidate; no upstream fitting',inputBlob:'993a264f4eb1d0639b5c6fd90cc5d1ba8ad20e26',rows,eligible:{strict:elig.filter(x=>x.strictMatch).length,coarsePlusExplicit:elig.filter(x=>x.coarseMatch).length,total:elig.length},fineShift:{interval,emptyGapMinutes:interval[0]-interval[1],minMaxResidualMinutes:minMaxResidual},integerAudit:{states:D,disagreement,maxAbsError,minCount:Math.min(...counts),maxCount:Math.max(...counts)},checks},null,2));
