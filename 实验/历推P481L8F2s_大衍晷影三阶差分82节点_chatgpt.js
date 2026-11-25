// P481L8F2s: actual V8 execution of forward differences. CLI not independently run.
function run(){
const ref=[0,1379,2759,4141,5526,6915,8309,9709,11116,12531,13955,15389,16834,18291,19761,21245,22744,24259,25791,27341,28910,30499,32109,33741,35396,37075,38779,40509,42267,44055,45875,47729,49619,51547,53515,55525,57579,59679,61827,64025,66275,68579,70939,73361,75851,78415,81059,83851,86793,89887,93135,96539,100101,103828,107727,111805,116069,120526,125195,130095,135245,140664,146371,152526,159162,166312,174009,182286,191179,200724,210957,221914,233631,246147,259501,273953,289943,308531,331577,361921,403563,461843];
const c=i=>i<25?1:i<40?2:i<44?6:i===44?68:i<50?2:i<55?7:i<60?19:i===60?160:i<65?33:i<70?36:i<72?39:i===72?260:[440,1060,1860,2840,4000,5340][i-73];
function gen(old=false){let S=[0],a=1379,b=1,rows=[];for(let i=0;i<81;i++){let g=c(i);if(old&&i>=50&&i<55)g=2;rows.push({i,S:S[i],a,b,c:g??null});S.push(S[i]+a);a+=b;b+=g??0;}return {S,rows};}
const m=gen(),old=gen(true);
const z=[58.375,57.525,55.075,51.225,46.375,40.475,34.475,28.475,22.575,17.725,13.875,11.425,10.575],L=[12.715,12.2277,11.2182,9.7351,8.2106,6.7384,5.4319,4.3211,3.3047,2.5331,1.9576,1.603,1.4779];
function value(S,x){let i=Math.floor(x);if(x<0||x>81)return null;if(i===81)return S[i]/1e4;return (S[i]+(S[i+1]-S[i])*(x-i))/1e4;}
function compare(S){let r=z.map((x,i)=>({z:x,observed:L[i],pred:value(S,x),error:value(S,x)-L[i]}));return {rows:r,mae:r.reduce((s,x)=>s+Math.abs(x.error),0)/13,max:Math.max(...r.map(x=>Math.abs(x.error)))};}
function invert(S,l){let v=Math.abs(l)*1e4,i=0;if(v>S[81])return null;while(i<80&&S[i+1]<v)i++;return Math.sign(l)*(i+(v-S[i])/(S[i+1]-S[i]));}
let north=[-25,-15,-10,-5,0,5,10,15].map(d=>({d,shadow:[z[0],z[6],z[12]].map(x=>Math.sign(x+d)*value(m.S,Math.abs(x+d)))}));
let prior=m.S.map((x,i)=>x-ref[i]);const oldRes=compare(old.S),newRes=compare(m.S);if(prior.some(x=>x))throw Error("published table replay");return {n:m.S.length,match:prior.filter(x=>x===0).length,errors:prior,table:m,oldTable:old,old:oldRes,new:newRes,regional:north,reverse:z.map((x,i)=>invert(m.S,L[i])-x),koryoDiscrepancies:[{i:40,printed:54,reconstructed:56},{i:73,printed:198,reconstructed:1098},{i:78,printed:14398,reconstructed:11298}],checkpoints:[25,40,44,45,50,55,60,61,65,70,72,73,74,75,76,77,78,79].map(i=>m.rows[i])};}
console.log(JSON.stringify(run(),null,2));
