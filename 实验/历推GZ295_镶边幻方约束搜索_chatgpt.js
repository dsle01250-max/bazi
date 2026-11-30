// GZ295: constrained border construction, NOT the exact historical zigzag placement.
function build(center,levels){let A=[[center]];
for(const lev of levels){const k=A.length+2,m=k-2,mags=lev.mags,corner=lev.corner;let first=null;
for(const other of mags.filter(x=>x!==corner))for(const sign of [-1,1]){
const tl=sign*other,tr=corner,bl=-corner,br=-tl,remain=mags.filter(x=>x!==corner&&x!==other);
function choose(i,top,left,ts,ls){if(first)return;if(i===remain.length){if(top.length===m&&left.length===m&&ts===-tl-tr&&ls===-tl-bl){let M=Array.from({length:k},()=>Array(k).fill(center));for(let r=0;r<m;r++)for(let c=0;c<m;c++)M[r+1][c+1]=A[r][c];M[0][0]=center+tl;M[0][k-1]=center+tr;M[k-1][0]=center+bl;M[k-1][k-1]=center+br;for(let j=0;j<m;j++){M[0][j+1]=center+top[j];M[k-1][j+1]=center-top[j];M[j+1][0]=center+left[j];M[j+1][k-1]=center-left[j]}first=M;}return}
for(const s of [-1,1]){let x=s*remain[i];if(top.length<m)choose(i+1,[...top,x],left,ts+x,ls);if(left.length<m)choose(i+1,top,[...left,x],ts,ls+x)}
}choose(0,[],[],0,0);if(first)break;
}if(!first)throw Error("no solution");A=first;}return A}
const normal=n=>build((n*n+1)/2,Array.from({length:(n-1)/2},(_,i)=>{let k=2*i+3,lo=((k-2)**2-1)/2+1,hi=(k*k-1)/2;return {mags:Array.from({length:hi-lo+1},(_,j)=>lo+j),corner:lo}}));
const zig=n=>{let levels=[],next=(n-1)/2+1;for(let k=n;k>=3;k-=2){let m=2*k-3;levels.unshift({corner:(k-1)/2,mags:[(k-1)/2,...Array.from({length:m},(_,i)=>next+i)]});next+=m}return build((n*n+1)/2,levels)};
function verify(M,C){let n=M.length,a=M.flat(),sum=x=>x.reduce((a,b)=>a+b,0),lines=[...M.map(sum),...M.map((_,j)=>sum(M.map(r=>r[j]))),sum(M.map((r,i)=>r[i])),sum(M.map((r,i)=>r[n-1-i]))],pairs=[[M[0][0],M[n-1][n-1]],[M[0][n-1],M[n-1][0]]];for(let j=1;j<n-1;j++)pairs.push([M[0][j],M[n-1][j]],[M[j][0],M[j][n-1]]);return {n,unique:new Set(a).size,range:[Math.min(...a),Math.max(...a)],lines,allMagic:lines.every(x=>x===n*C/2),diag:M.map((r,i)=>r[n-1-i]),rookPairs:pairs.length,rookComplement:pairs.filter(([x,y])=>x+y===C).length,centralOpp:a.filter((v,i)=>v+a[a.length-1-i]===C).length,inner:n>3?verify(M.slice(1,-1).map(r=>r.slice(1,-1)),C):null}}
const result={squares:[]};for(let n of [5,7])for(let [name,f] of [["normal",normal],["zigConstraints",zig]]){let M=f(n);result.squares.push({name,M,check:verify(M,n*n+1)})}
const planets=["月","水","金","日","火","木","土"];result.planetReverse=planets.map((p,i)=>({planet:p,ascending:i+3,descending:9-i,sum:12}));
result.foundations=Array.from({length:8},(_,i)=>{let n=i+3,S=n*(n*n+1)/2,T=n*S;return {n,min:1,max:n*n,equality:n*n+1,root:S-n,magicSum:S,total:T,rule:T+S,goal:2*(T+S)}});

console.log(JSON.stringify(result,null,2));
