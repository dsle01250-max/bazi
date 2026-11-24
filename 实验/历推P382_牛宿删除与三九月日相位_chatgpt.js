const mod=(x,m)=>((x%m)+m)%m;
const n28=[..."角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸"];
const n27=n28.filter(x=>x!=="牛"),p=n=>n28.indexOf(n),q=n=>n27.indexOf(n);
const role=d=>d%9===0?["命","业","胎"][Math.floor(d/9)]:["","荣","衰","安","危","成","坏","友","亲"][d%9];
let pair={n:0,mod9same:0,fullsame:0,restored:0,changes:{},cross:0,examples:[]};
const compress=i=>i<8?i:i===8?null:i-1;
for(let a of n27)for(let b of n27){let d=mod(q(b)-q(a),27),e=mod(p(b)-p(a),28);
pair.n++;pair.mod9same+=d%9===e%9;pair.fullsame+=role(d)===((e===27)?"未定义":role(e));pair.restored+=d===mod(compress(p(b))-compress(p(a)),27);pair.cross+=e===d+1;pair.changes[e-d]=(pair.changes[e-d]||0)+1;if((a==="毕"&&["斗","女","虚"].includes(b))||(a==="斗"&&b==="女"))pair.examples.push({a,b,d,e,role:role(d),naive:e===27?"未定义":role(e)});}
const same=n27.filter(n=>q(n)%9===p(n)%9);
const anchors=[..."翼角氐心箕女室娄昴觜鬼星"];
const S=(m,d)=>n27[mod(q(anchors[m-1])+d-15,27)];
const ex={feb17:S(2,17),feb5:S(2,5),second:mod(q("轸")-q("毕"),27),third:mod(q("女")-q("毕"),27)};
const monthStarts=[[2025,1,29,1],[2025,2,28,2],[2025,3,29,3],[2025,4,28,4],[2025,5,27,5],[2025,6,25,6],[2025,7,25,6],[2025,8,23,7],[2025,9,22,8],[2025,10,21,9],[2025,11,20,10],[2025,12,20,11],[2026,1,19,12],[2026,2,17,1]];
const timestamp=([y,m,d])=>Date.UTC(y,m-1,d);
let reset={};for(let policy of ["same","next","half"]){let prev=null,counts={},examples=[],days=0;for(let i=0;i<13;i++){let m=monthStarts[i][3],len=(timestamp(monthStarts[i+1])-timestamp(monthStarts[i]))/86400000;
for(let d=1;d<=len;d++){let x=S(m+(i===6&&(policy==="next"||policy==="half"&&d>=16)?1:0),d);days++;if(prev!==null){let step=mod(q(x)-q(prev),27);counts[step]=(counts[step]||0)+1;if(step!==1)examples.push({month:i+1,d,step,prev,x});}prev=x;}}reset[policy]={days,counts,examples}}
const gcd=(a,b)=>b?gcd(b,a%b):a,lcm=(a,b)=>a*b/gcd(a,b);
const cycles=[27,28].map(n=>({n,periods:[7,9,11].map(k=>({k,shift:n%k,repeat:lcm(n,k),circuits:k/gcd(n,k)}))}));
const dur=[15,10,11,15,8,7,11,4.5,4.5,4.5,5,5];
const sum=a=>a.reduce((x,y)=>x+y,0);
if(sum(dur)!==100.5||sum(dur.slice(0,6))!==66||sum(dur.slice(6))!==34.5||sum([dur[0],dur[3],dur[6],dur[9]])!==45.5)throw Error("limit");
if(pair.restored!==729||Object.values(reset).some(x=>x.days!==384||sum(Object.values(x.counts))!==383))throw Error("invariant");
console.log(JSON.stringify({pair,same,after:n27.filter(n=>!same.includes(n)),anchors,ex,reset,cycles,limit:sum(dur)},null,2));