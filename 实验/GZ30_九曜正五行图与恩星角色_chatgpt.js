// GZ30 actual V8 enumeration; original graph not silently corrected.
const A=["火","孛","木","金","土","月","水","炁","计","罗"], R=["禄","暗","福","耗","荫","贵","刑","印","囚","权"];
const b=[1,4,0,3,2,-1,4,0,2,1], P=[2,11,3,10,1,0,4,9,5,8];
const pairs=[[6,2],[6,7],[0,4],[0,8],[2,0],[2,9],[3,6],[3,1],[9,8],[9,4],[7,9],[7,0],[1,7],[1,2],[4,3],[8,3]];
const kills=[[6,0],[6,9],[2,4],[2,8],[3,2],[3,7],[4,6],[4,9],[8,1],[8,6],[7,8],[7,4],[1,9],[1,0],[0,3],[9,3]];
const codes=x=>x.map(([i,j])=>i*10+j), B=new Set(codes(pairs)), K=new Set(codes(kills));
function model(v,d){return new Set(v.flatMap((e,i)=>e<0?[]:v.flatMap((f,j)=>f>=0&&(f-e+5)%5===d?[i*10+j]:[])))}
function compare(v){const bs=model(v,1),ks=model(v,2);const mismatch=(x,y)=>[...x].filter(e=>!y.has(e)).map(e=>A[Math.floor(e/10)]+"→"+A[e%10]);return {birthMissing:mismatch(bs,B),birthExtra:mismatch(B,bs),killMissing:mismatch(ks,K),killExtra:mismatch(K,ks),birthMatch:[...B].filter(e=>bs.has(e)).length,killMatch:[...K].filter(e=>ks.has(e)).length}}
const v=[...b], ids=[0,1,2,4,6,7,8,9];let n=0,min=Infinity,best=[],dist={};
function rec(k,c){if(k===ids.length){n++;let z=compare(v);let err=z.birthMissing.length+z.birthExtra.length+z.killMissing.length+z.killExtra.length;dist[err]=(dist[err]||0)+1;if(err<min){min=err;best=[]}if(err===min)best.push([...v]);return}for(let i of [0,1,2,4])if(c[i]<2){c[i]++;v[ids[k]]=i;rec(k+1,c);c[i]--}}
rec(0,[0,0,0,1,0]);
const explicit=[[0,2],[0,7],[1,3],[2,6],[2,1],[4,0],[4,9],[7,1],[7,6],[8,0],[8,9],[9,2],[9,7]];
const role=[[0,2,"福"],[0,7,"印"],[2,0,"囚"],[7,0,"耗"],[3,1,"囚"],[6,2,"刑"],[1,2,"暗"],[0,4,"荫"],[9,4,"贵"],[5,0,"贵"],[5,9,"荫"],[5,3,"囚"],[1,7,"刑"],[6,7,"暗"],[8,0,"福"],[8,9,"暗"],[9,8,"权"],[0,8,"囚"],[2,9,"印"],[7,9,"福"]];
console.log(JSON.stringify({conventional:compare(b),n,min,best,dist,explicit:explicit.map(([i,j])=>({i,j,orthodox:B.has(j*10+i),transformed:(Math.floor(i/2)-Math.floor(j/2)+5)%5===1})),role:role.map(([i,j,r])=>[i,j,r,R[(j-i+10)%10],r===R[(j-i+10)%10]]),partners:[[0,9],[2,7],[4,8],[6,1]].map(([i,j])=>({pair:A[i]+A[j],d:(j-i+10)%10,role:R[(j-i+10)%10],distance:Math.min((P[j]-P[i]+12)%12,(P[i]-P[j]+12)%12),parity:i%2===j%2}))},null,2));
