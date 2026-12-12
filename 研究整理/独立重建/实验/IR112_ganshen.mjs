// IR112: electronic source data, conditional Shoushi coordinate transplant.
// Old degree, decimal subdivisions. 太 = .75 of stated unit;
// 虚九分空太 read as 9.0075; retain raw sum, do not close by renormalization.
const H='角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸';
const w=[12.87,9.56,16.40,5.48,6.27,17.95,9.59,23.47,6.90,11.12,9.0075,15.95,18.32,9.34,17.87,12.36,15.81,11.08,16.50,.05,10.28,31.03,2.11,13,6.31,17.79,20.09,18.75];
const C=w.reduce((a,b)=>a+b,0), mod=(x,m)=>(x%m+m)%m, fix=x=>+x.toFixed(6);
const pos=(h,d)=>w.slice(0,H.indexOf(h)).reduce((a,b)=>a+b,0)+d;
const B='子丑寅卯辰巳午未申酉戌亥', G='癸艮甲乙巽丙丁坤庚辛乾壬';
const exact=[['女',2.0638],['斗',3.7685],['尾',3.0115],['氐',1.1452],['轸',10.0797],['张',15.2606],['柳',3.868],['井',8.3494],['毕',6.8805],['胃',3.7456],['奎',1.7363],['危',12.6491]];
const approx=[1,3,3,1,9,14,3,8,6,3,1,12];
const stated=[31.5,27.75,28.5,29.5,30.75,30,30,27.5,28,27.5,32,32.5];
// Increasing branch order traverses decreasing lodge longitude.
// Explicit two terminal segments are treated as endpoints, not proven Ming coordinates.
const half=[['危',6,'女',8],['牛',2,'斗',10],['箕',6,'尾',9],['心',0,'氐',7],['亢',3,'轸',16],['轸',1,'翼',4],['张',1,'柳',11],['鬼',1,'井',15],['井',2,'毕',13],['毕',0,'胃',11],['娄',7,'奎',9],['壁',2,'室',4]];
function build(edges){
 return exact.map(([h,d],i)=>{const hi=edges[(i+11)%12],lo=edges[i],width=mod(hi-lo,C);const [a,b,c,e]=half[i];const left=mod(hi-pos(a,b),C),right=mod(pos(c,e)-lo,C),center=width-left-right;
 return {branch:B[i],endBoundary:h+d,statedWidth:stated[i],width:fix(width),difference:fix(stated[i]-width),leftRole:G[(i+11)%12],rightRole:G[i],leftLength:fix(left),rightLength:fix(right),branchCore:fix(center),quarterResidual:[fix(left-width/4),fix(right-width/4)],valid:left+right<width,approxBoundaryResidual:fix(approx[i]-d)};});
}
const rows=build(exact.map(x=>pos(...x))), rounded=build(exact.map(([h],i)=>pos(h,approx[i])));
function merge(r){return r.map((x,i)=>({role:x.rightRole,length:fix(x.rightLength+r[(i+1)%12].leftLength)}));}
const merged=merge(rows), mergedRounded=merge(rounded), q=rows.flatMap(r=>r.quarterResidual);
const s=stated.reduce((a,b)=>a+b,0);
const summary={circumference:fix(C),statedSum:s,missing:fix(C-s),equalVol1Declared:365.205,equalVol1Computed:fix(2*30.438+10*30.4379),widthMAE:fix(rows.reduce((t,r)=>t+Math.abs(r.difference),0)/12),quarterMAE:fix(q.reduce((t,r)=>t+Math.abs(r),0)/24),quarterMax:fix(Math.max(...q.map(Math.abs))),validRows:rows.filter(r=>r.valid).length,roundedValidRows:rounded.filter(r=>r.valid).length,unchangedCores:rows.filter((r,i)=>r.branchCore===rounded[i].branchCore).length,unchangedMergedRoles:merged.filter((r,i)=>r.length===mergedRounded[i].length).length,spanSum:fix(rows.reduce((t,r)=>t+r.branchCore,0)+merged.reduce((t,r)=>t+r.length,0)),boundaryRoles:merged,ideal24Width:fix(C/24)};
if(summary.validRows!==12||summary.roundedValidRows!==12||summary.unchangedCores!==12||summary.unchangedMergedRoles!==12||Math.abs(summary.spanSum-C)>1e-5)throw Error('regression');
console.log(JSON.stringify({scope:'conditional Shoushi 54 lodge widths and two boundary schemes with Ming vol2 terminal marks; no historical Ming epoch or chart reconstructed',inputs:{H,w,exact,approx,stated,half},rows,rounded,summary},null,2));
