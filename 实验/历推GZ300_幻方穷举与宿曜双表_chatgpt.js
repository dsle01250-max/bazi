// GZ300: exhaustive finite-state test; node or V8.
const L=[4,9,2,3,5,7,8,1,6], lines=[[0,1,2],[3,4,5],[6,7,8],[0,3,6],[1,4,7],[2,5,8],[0,4,8],[2,4,6]],mod=(a,n)=>(a%n+n)%n;
const magic=a=>lines.every(l=>l.reduce((s,i)=>s+a[i],0)===15),semi=a=>lines.slice(0,6).every(l=>l.reduce((s,i)=>s+a[i],0)===15),opp=a=>a.every((x,i)=>x+a[8-i]===10),lat=a=>lines.slice(0,6).every(l=>new Set(l.map(i=>a[i])).size===3);
let counts={all:0,magic:0,semi:0,opp:0,center:0,dualLatin:0,dualLatinMagic:0,oppDualLatin:0,affineDual:0,affineDualMagic:0};
const aff=a=>a.every((x,i)=>x===mod(a[0]+Math.floor(i/3)*(a[3]-a[0])+i%3*(a[1]-a[0]),3));
const a=[1,2,3,4,5,6,7,8,9];
function rec(k){if(k===9){counts.all++;let m=magic(a),o=opp(a),q=a.map(x=>Math.floor((x-1)/3)),r=a.map(x=>(x-1)%3),d=lat(q)&&lat(r),f=aff(q)&&aff(r);if(m)counts.magic++;if(semi(a))counts.semi++;if(o)counts.opp++;if(a[4]===5)counts.center++;if(d)counts.dualLatin++;if(m&&d)counts.dualLatinMagic++;if(o&&d)counts.oppDualLatin++;if(f)counts.affineDual++;if(f&&m)counts.affineDualMagic++;return}for(let j=k;j<9;j++){[a[k],a[j]]=[a[j],a[k]];rec(k+1);[a[k],a[j]]=[a[j],a[k]]}}
rec(0);
const fly=Array.from({length:9},(_,t)=>{let a=L.map(p=>mod(p-5-t,9)+1);return {t,center:a[4],a,sums:lines.map(l=>l.reduce((s,i)=>s+a[i],0)),magic:magic(a)}});
const gcd=(a,b)=>b?gcd(b,a%b):a,lcm=(a,b)=>a*b/gcd(a,b);const joint=(m,n)=>{let a=Array.from({length:lcm(m,n)},(_,k)=>[k%m,k%n]);return {m,n,period:a.length,keys:new Set(a.map(x=>x.join())).size,perFirst:new Set(a.filter(x=>x[0]===0).map(x=>x[1])).size}};
let month=new Set(),hour=new Set(),same=0,linear=0;for(let y=0;y<10;y++)for(let m=0;m<12;m++){let M=[(2*y+2+m)%10,(m+2)%12],H=[(2*y+m)%10,m];month.add(M.join());hour.add(H.join());same+=M[0]===(H[0]+2)%10&&M[1]===(H[1]+2)%12;linear+=H[0]===(12*y+m)%10&&H[1]===(12*y+m)%12}
let stars="奎娄胃昴毕觜参井鬼柳星张翼轸角亢氐房心尾箕斗牛女虚危室壁";
let rows="虚室奎胃毕参鬼星翼角氐心|危壁娄昴觜井柳张轸亢房尾|室奎胃毕参鬼星翼角氐心箕|壁娄昴觜井柳张轸亢房尾斗|奎胃毕参鬼星翼角氐心箕牛|娄昴觜井柳张轸亢房尾斗女|胃毕参鬼星翼角氐心箕牛虚|昴觜井柳张轸亢房尾斗女危|毕参鬼星翼角氐心箕牛虚室|觜井柳张轸亢房尾斗女危壁|参鬼星翼角氐心箕牛虚室奎|井柳张轸亢房尾斗女危壁娄|鬼星翼角氐心箕牛虚室奎胃|柳张轸亢房尾斗女危壁娄昴|星翼角氐心箕牛虚室奎胃毕|张轸亢房尾斗女危壁娄昴觜|翼角氐心箕牛虚室奎胃毕参|轸亢房尾斗女危壁娄昴觜井|角氐心箕牛虚室奎胃毕参鬼|亢房尾斗女危壁娄昴觜井柳|氐心箕牛虚室奎胃毕参鬼星|房尾斗女危壁娄昴觜井柳张|心箕牛虚室奎胃毕参鬼星翼|尾斗女危壁娄昴觜井柳张轸|箕牛虚室奎胃毕参鬼星翼角|斗女危壁娄昴觜井柳张轸亢|牛虚室奎胃毕参鬼星翼角氐|女危壁娄昴觜井柳张轸亢房|虚室奎胃毕参鬼星翼角氐心|危壁娄昴觜井柳张轸亢房尾".split("|");
let errors=[];for(let i=0;i<30;i++)for(let j=0;j<12;j++){let p=stars[(stars.indexOf(rows[0][j])+i)%28];if(p!==rows[i][j])errors.push([i+1,j+1,p,rows[i][j]])}
let W="翼角氐心箕女室娄昴觜鬼星",s27=stars.replace("牛",""),shifts=[];for(let k=0;k<12;k++){let hit=0,den=0,mid=0,dist=[];for(let m=0;m<12;m++)for(let d=1;d<=30;d++){let v=rows[d-1][(m+k)%12],p=s27[mod(s27.indexOf(W[m])+d-15,27)];if(v!=="牛"){den++;let delta=mod(s27.indexOf(v)-s27.indexOf(p),27);dist.push(Math.min(delta,27-delta))}hit+=v===p;mid+=d===15&&v===p}shifts.push({shift:k,hit,den,mid,avgDist:dist.reduce((s,v)=>s+v,0)/den})}
const four=Array.from({length:16},(_,i)=>i+1);for(let i=0;i<16;i++){let r=Math.floor(i/4),c=i%4;if(r===c||r+c===3)four[i]=17-four[i]}
const output={counts,fly,cycles:[[60,9],[12,28],[60,28],[60,7],[180,7]].map(x=>joint(...x)),month:month.size,hour:hour.size,same,linear,tang:{errors,day15:rows[14],shifts},four};console.log(JSON.stringify(output,null,2));
