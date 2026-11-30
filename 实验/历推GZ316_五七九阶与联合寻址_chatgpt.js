// Actual V8 experiment; independent Node CLI not run.
function experiment(){
const R=n=>Array.from({length:n},(_,i)=>i),sum=a=>a.reduce((s,v)=>s+v,0);
const five=[[1,23,16,4,21],[15,14,7,18,11],[24,17,13,9,2],[20,8,19,12,6],[5,3,10,22,25]];
const sevenA=[[46,8,16,20,29,7,49],[3,40,12,14,18,41,47],[44,37,33,23,19,13,6],[28,15,11,25,39,35,22],[5,24,31,27,17,26,45],[48,9,38,36,32,10,2],[1,42,34,30,21,43,4]];
const sevenB=[[46,8,16,20,29,7,49],[3,40,35,36,18,41,2],[44,12,33,23,19,38,6],[28,26,11,25,39,24,22],[5,37,31,27,17,13,45],[48,9,15,14,32,10,47],[1,43,34,30,21,42,4]];
const nine=[[31,76,13,36,81,18,29,74,11],[22,40,58,27,45,63,20,38,56],[67,4,49,72,9,54,65,2,47],[30,75,12,32,77,14,34,79,16],[21,39,57,23,41,59,25,43,61],[66,3,48,68,5,50,70,7,52],[35,80,17,28,73,10,33,78,15],[26,44,62,19,37,55,24,42,60],[71,8,53,64,1,46,69,6,51]];
const L=[[4,9,2],[3,5,7],[8,1,6]];
const trim=a=>a.slice(1,-1).map(r=>r.slice(1,-1));
function d4(a){let n=a.length,out=[];for(let k=0;k<4;k++){out.push(a,a.map(r=>[...r].reverse()));a=R(n).map(i=>R(n).map(j=>a[n-1-j][i]))}return out}
function stats(a){let n=a.length,rows=a.map(sum),cols=R(n).map(j=>sum(a.map(r=>r[j]))),diags=[sum(R(n).map(i=>a[i][i])),sum(R(n).map(i=>a[i][n-1-i]))],target=sum(a.flat())/n;return {n,rows,cols,diags,target,hits:[...rows,...cols,...diags].filter(x=>x===target).length,lineCount:2*n+2,unique:new Set(a.flat()).size,values:[...a.flat()].sort((x,y)=>x-y),opposite:sum(R(n).map(i=>R(n).filter(j=>a[i][j]+a[n-1-i][n-1-j]===2*target/n).length))}}
function nest(a){let out=[];while(a.length>=3){out.push(stats(a));a=trim(a)}return out}
function coreTypes(a){let n=a.length,cs=trim(a).flat().sort((x,y)=>x-y),center=(n*n+1)/2;return {central:cs,continuous:cs.every((x,i)=>x===center-(cs.length-1)/2+i),sameNaturalCenter:cs.every((x,i)=>x===trim(R(n).map(r=>R(n).map(c=>r*n+c+1))).flat().sort((a,b)=>a-b)[i])}}
let variants=d4(L);
let nineFormula=R(9).map(r=>R(9).map(c=>9*(L[r%3][c%3]-1)+L[Math.floor(r/3)][Math.floor(c/3)]));
let blockSums=R(3).map(i=>R(3).map(j=>sum(nine.slice(i*3,i*3+3).flatMap(r=>r.slice(j*3,j*3+3)))));
const p=(outer,inner)=>R(9).map(r=>R(9).map(c=>9*(inner[Math.floor(r/3)*3+Math.floor(c/3)][r%3][c%3]-1)+outer[Math.floor(r/3)][Math.floor(c/3)]));
let tests=0,valid=0;
for(let q=0;q<8;q++)for(let a=0;a<8;a++)for(let b=0;b<8;b++){let m=p(variants[q],R(9).map(i=>variants[i===0?a:i===8?b:0]));tests++;if(stats(m).hits===20&&new Set(m.flat()).size===81)valid++}
let phase=R(1620).map(t=>({s:t%60,n:t%81,p:t%9+1,q:Math.floor(t%81/9)+1}));
function joint(keys){let m={};for(let r of phase){let k=keys.map(x=>r[x]).join("|");m[k]=(m[k]||0)+1}return {keys,states:Object.keys(m).length,multiplicities:[...new Set(Object.values(m))]}}
return {five,sevenA,sevenB,nine,stats:{five:nest(five),sevenA:nest(sevenA),sevenB:nest(sevenB),nine:stats(nine)},coreTypes:{five:coreTypes(five),sevenA:coreTypes(sevenA),sevenB:coreTypes(sevenB)},sevenSameCells:sevenA.flat().filter((x,i)=>x===sevenB.flat()[i]).length,nineFormula,nineFormulaMatch:nine.flat().filter((x,i)=>x===nineFormula.flat()[i]).length,blockSums,blockSumsFormula: L.map(r=>r.map(v=>324+9*v)),blockSumsDiv9:blockSums.map(r=>r.map(v=>v/9)),variants:{tests,valid,constructiveCount:8**10},phase:[joint(["s"]),joint(["s","p"]),joint(["s","q"]),joint(["s","n"]),joint(["s","p","q"])],note:"Five original image. Seven A Joseph, B conference transcription; no original seven image. Nine original two crops and conference diagram. Phase assumes common epoch, not historical evidence. Variant count is constructive proof (all block row/col/diag sums fixed), only 512 tested."}
}
console.log(JSON.stringify(experiment(),null,2));
