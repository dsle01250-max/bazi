// P481L8F2t. node this.js F2s-results.json
// Original tables are electronic transcriptions; alternative readings explicitly separated.
function run(S){
const tangQ=[[115,17],[114,46],[112,25],[108,55],[103,67],[97,80],[91,25],[84,55],[78,67],[73,80],[70,25],[68,4],[67,34]];
const tangL=[12.7312,12.3911,11.3830,9.9478,8.3781,6.8874,5.4470,4.1959,3.2069,2.4451,1.8989,1.5714,1.4780];
const korQ=tangQ.map(x=>x.slice());korQ[0]=[115,0];
const korL=tangL.slice();Object.assign(korL,{0:12.7032,1:12.3119,2:11.3030,9:2.5451,10:1.8919});
const korMirror=korL.slice();Object.assign(korMirror,{1:12.3912,2:11.3820,9:2.4851,10:1.8989});
const DQ=[115.20,114.35,111.90,108.05,103.20,97.30,91.30,85.30,79.40,74.55,70.70,68.25,67.40];
const DL=[12.715,12.2277,11.2182,9.7351,8.2106,6.7384,5.4319,4.3211,3.3047,2.5331,1.9576,1.603,1.4779];
function val(x){let i=Math.floor(Math.abs(x)),u=Math.abs(x)-i;if(i>81||i===81&&u>0)return null;return Math.sign(x)*(S[i]+u*(i===81?0:S[i+1]-S[i]))/1e4;}
function compare(Q,L,den,base){const rows=Q.map(([d,f],i)=>{let z=d+f/den-base,p=val(z);return {i,z,p,observed:L[i],res:p-L[i]};});return {mae:rows.reduce((a,r)=>a+Math.abs(r.res),0)/13,max:Math.max(...rows.map(r=>Math.abs(r.res))),rows};}
const cases={};for(const [name,Q,L] of [["TangAnnotated",tangQ,tangL],["KoreaLiteralCandidates",korQ,korL],["KoreaMirrorCandidates",korQ,korMirror]])for(const [den,base] of [[84,56.825],[84,56+82.5/84],[100,56.825]])cases[name+"/"+den+"/"+base]=compare(Q,L,den,base);
const A=[0,10,25,45,70,100,135,175,220,270,325,385,450];const z0=DQ.map(x=>x-56.825);
function inv(z){for(let i=0;i<12;i++)if(z<=z0[i]&&z>=z0[i+1])return A[i]+(A[i+1]-A[i])*(z0[i]-z)/(z0[i]-z0[i+1]);return null;}
const regional=[];for(let d=-25;d<=15;d+=0.25){const p=[0,6,12].map(i=>{let z=z0[i]+d;return {z,shadow:val(z),signed:inv(z),unsigned:inv(Math.abs(z))};});regional.push({d,p,completeSigned:p.every(x=>x.signed!==null),completeUnsigned:p.every(x=>x.unsigned!==null)});}
const sums=Array.from({length:13},(_,i)=>({i,dayan:DQ[i]+DQ[12-i],xuanming:(tangQ[i][0]+tangQ[12-i][0])+(tangQ[i][1]+tangQ[12-i][1])/84}));
const delta=tangQ.map(([a,b],i)=>({i,angle:a+b/84-DQ[i],shadow:tangL[i]-DL[i]}));
return {cases,regional,summary:{n:regional.length,signed:regional.filter(r=>r.completeSigned).map(r=>r.d),unsigned:regional.filter(r=>r.completeUnsigned).map(r=>r.d)},sums,delta,identities:{xuanmingSolarDef:2640/176,xuanmingLunarDef:6060/404,baseHundredSum:56.825+34.475,base84Sum:56+82.5/84+34+47.5/84}};
}
const S=JSON.parse(require('fs').readFileSync(process.argv[2],'utf8')).table.S;
console.log(JSON.stringify(run(S),null,2));
